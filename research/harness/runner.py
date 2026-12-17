"""Engineering-only instrumentation. No model launcher is implemented.

Fake processes and local fixture controls are trusted test inputs, not isolation.
All reports containing source, refs, events or process output are restricted.
"""
import argparse
import ctypes
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
PROTOCOL = '3c14bd949e84116b1792d8ad08a15701fe0da1c6'
SOURCE = '6b108eb92c12b4556c5d061483b149546b1ed409'
ORIGINAL_D = '20718957c333dcde9ddf0dbdb0dd36d7c73c9072'
R001 = ROOT / 'fixtures/R-001-click-config-defaults'


class Refusal(ValueError):
    pass


def canonical(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + '\n').encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_new(path, data):
    with Path(path).open('xb') as stream:
        stream.write(data)


def clean_env(scratch):
    """Allowlist operating-system necessities; never inherit auth or user config."""
    env = {k: v for k, v in os.environ.items()
           if k.upper() in {'SYSTEMROOT', 'WINDIR', 'COMSPEC', 'PATH', 'PATHEXT'}}
    env.update(HOME=str(scratch), USERPROFILE=str(scratch), TEMP=str(scratch),
               TMP=str(scratch), TMPDIR=str(scratch), GIT_CONFIG_NOSYSTEM='1',
               GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT='0',
               PYTHONNOUSERSITE='1', PYTHONDONTWRITEBYTECODE='1',
               PYTEST_DISABLE_PLUGIN_AUTOLOAD='1', NO_COLOR='1')
    return env


class WindowsJob:
    """Kill-on-close job: assign a suspended child before any child code runs."""
    def __init__(self):
        from ctypes import wintypes as w
        class Basic(ctypes.Structure):
            _fields_ = [('ProcessTime', ctypes.c_int64), ('JobTime', ctypes.c_int64),
                        ('Flags', w.DWORD), ('Min', ctypes.c_size_t),
                        ('Max', ctypes.c_size_t), ('Active', w.DWORD),
                        ('Affinity', ctypes.c_size_t), ('Priority', w.DWORD),
                        ('Scheduling', w.DWORD)]
        class IO(ctypes.Structure):
            _fields_ = [(name, ctypes.c_uint64) for name in
                        ('ReadOps', 'WriteOps', 'OtherOps', 'ReadBytes', 'WriteBytes', 'OtherBytes')]
        class Extended(ctypes.Structure):
            _fields_ = [('Basic', Basic), ('IO', IO), ('ProcessMemory', ctypes.c_size_t),
                        ('JobMemory', ctypes.c_size_t), ('PeakProcess', ctypes.c_size_t),
                        ('PeakJob', ctypes.c_size_t)]
        self.kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        self.kernel.CreateJobObjectW.argtypes = [ctypes.c_void_p, w.LPCWSTR]
        self.kernel.CreateJobObjectW.restype = w.HANDLE
        self.kernel.SetInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
        self.kernel.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
        self.kernel.CloseHandle.argtypes = [w.HANDLE]
        self.handle = self.kernel.CreateJobObjectW(None, None)
        info = Extended()
        info.Basic.Flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
        if not self.handle or not self.kernel.SetInformationJobObject(
                self.handle, 9, ctypes.byref(info), ctypes.sizeof(info)):
            self.close()
            raise Refusal('job_setup_failed')

    def assign_resume(self, proc):
        if not self.kernel.AssignProcessToJobObject(self.handle, int(proc._handle)):
            raise Refusal('job_assignment_failed')
        resume = ctypes.WinDLL('ntdll').NtResumeProcess
        resume.argtypes = [ctypes.c_void_p]
        resume.restype = ctypes.c_long
        if resume(int(proc._handle)) != 0:
            raise Refusal('job_resume_failed')

    def close(self):
        if self.handle:
            self.kernel.CloseHandle(self.handle)
            self.handle = None


def kill_pid_namespace_init(proc):
    """Kill the fixed unshare monitor's namespace init, then reap the monitor.

    Killing the monitor and init together can return while namespace teardown
    is still running. SIGKILL to init first also prevents a timed-out worker
    from handling child EOF and publishing a late receipt during SIGTERM grace.
    """
    import select
    if proc.poll() is not None:
        return False
    children = Path(f'/proc/{proc.pid}/task/{proc.pid}/children')
    fd = None
    try:
        ids = children.read_text().split()
        if len(ids) != 1:
            raise Refusal('namespace_init_unverified')
        pid = int(ids[0])
        fd = os.pidfd_open(pid)
        status = dict(line.split(':', 1) for line in Path(f'/proc/{pid}/status').read_text().splitlines() if ':' in line)
        if (status.get('PPid', '').strip() != str(proc.pid) or
                status.get('NSpid', '').split()[-1:] != ['1'] or
                children.read_text().split() != ids):
            raise Refusal('namespace_init_unverified')
        poller = select.poll()
        poller.register(fd, select.POLLIN)
        deadline = time.monotonic() + 5
        signal.pidfd_send_signal(fd, signal.SIGKILL)
        if not any(events & select.POLLIN for _, events in poller.poll(5000)):
            raise Refusal('namespace_teardown_unverified')
        # unshare --fork waits for init, whose death tears down the namespace.
        # Do not kill that monitor until it has had a bounded chance to reap.
        proc.wait(timeout=max(0, deadline - time.monotonic()))
        return True
    except Refusal:
        raise
    except (OSError, AttributeError, ValueError, subprocess.TimeoutExpired) as exc:
        raise Refusal('namespace_teardown_unverified') from exc
    finally:
        if fd is not None:
            os.close(fd)


def bounded_process(argv, cwd, env, timeout, output, *, deadline=None, capture_limit=None):
    """For known engineering fixtures only. Never accepts commands from a manifest."""
    if timeout <= 0 or timeout > 600:
        raise Refusal('invalid_timeout')
    # Opt-in study limits. Historical callers retain their original behavior.
    # The caller's deadline is monotonic and includes launch and cleanup, not
    # just the relative wait. Emergency reap may run past it but cannot succeed.
    started = time.monotonic()
    if deadline is not None and (type(deadline) not in (int,float) or not 0 < deadline-started <= timeout):
        raise Refusal('invalid_absolute_deadline')
    if capture_limit is not None:
        if sys.platform!='linux' or type(capture_limit) is not int or not 0 < capture_limit <= 32*1024*1024:
            raise Refusal('unsupported_capture_limit')
        # prlimit execs the existing monitor in place. The hard inherited file
        # size limit applies before any child writes, not a post-hoc size check.
        # This is a per-file bound, not aggregate storage or a root boundary.
        command=['/usr/bin/prlimit',f'--fsize={capture_limit}:{capture_limit}','--',*argv]
    else:
        command=argv
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    job = WindowsJob() if os.name == 'nt' else None
    proc = None
    timed_out = False
    namespace_reaped = False
    if deadline is None:started=time.monotonic()
    try:
        with (output / 'stdout.raw').open('xb') as out, (output / 'stderr.raw').open('xb') as err:
            if deadline is not None and time.monotonic()>=deadline:raise Refusal('absolute_deadline_expired')
            proc = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                    stdout=out, stderr=err, shell=False,
                                    creationflags=0x4 | 0x08000000 if job else 0,
                                    start_new_session=not bool(job))
            if job:
                if deadline is not None and time.monotonic()>=deadline:raise Refusal('absolute_deadline_expired')
                job.assign_resume(proc)
            try:
                proc.wait(timeout=timeout if deadline is None else max(0,deadline-time.monotonic()))
            except subprocess.TimeoutExpired:
                timed_out = True
            finally:
                # Close even after normal parent exit: surviving descendants are not allowed.
                if job:
                    job.close()
                elif proc:
                    try:
                        if (timed_out and sys.platform == 'linux' and
                                Path(argv[0]).name == 'unshare' and '--pid' in argv and '--fork' in argv):
                            namespace_reaped = kill_pid_namespace_init(proc)
                    finally:
                        # Even failed namespace observation must not skip group cleanup.
                        try:
                            os.killpg(proc.pid, signal.SIGTERM)
                            # Bound the grace period, then kill the entire group, not just the parent.
                            time.sleep(0.05)
                            os.killpg(proc.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                proc.wait(timeout=5)
    finally:
        if job:
            job.close()
        if proc and proc.poll() is None:
            proc.kill()
            proc.wait(timeout=5)
    def capture_digest(name):
        path=output/name
        if capture_limit is None:return digest(path.read_bytes())
        # A capture at the ceiling might be truncated (even with zero exit).
        # Never qualify it; never load more than the declared limit into memory.
        with path.open('rb') as stream:
            data=stream.read(capture_limit)
        if len(data)>=capture_limit:raise Refusal('capture_limit_reached')
        return digest(data)
    stdout_sha=capture_digest('stdout.raw');stderr_sha=capture_digest('stderr.raw')
    if deadline is not None and not timed_out and time.monotonic()>=deadline:
        raise Refusal('absolute_deadline_expired')
    return {'exit_code': proc.returncode, 'timeout': timed_out,
            'elapsed_seconds': time.monotonic() - started,
            'stdout_sha256': stdout_sha,
            'stderr_sha256': stderr_sha,
            'cleanup': ('windows_kill_on_close_job' if job else
                        'linux_pid_namespace_reaped' if namespace_reaped else 'posix_process_group'),
            'host_isolation_verified': False}


def parse_events(raw):
    """Strict single-turn adapter; unknown event schemas fail qualification."""
    tools, errors, usage = {}, [], None
    completions = 0
    allowed = {'thread.started', 'turn.started', 'turn.completed', 'turn.failed',
               'item.started', 'item.updated', 'item.completed', 'error'}
    item_types = {'command_execution', 'file_change', 'mcp_tool_call', 'web_search',
                  'agent_message', 'reasoning', 'todo_list'}
    try:
        lines = raw.decode('utf-8').splitlines()
    except UnicodeError:
        lines = []
        errors.append('invalid_utf8')
    for line in lines:
        try:
            event = json.loads(line)
            if not isinstance(event, dict) or event.get('type') not in allowed:
                raise ValueError()
            kind = event['type']
            if kind in {'turn.failed', 'error'}:
                errors.append('agent_error')
            if kind.startswith('item.'):
                item = event.get('item')
                if not isinstance(item, dict) or item.get('type') not in item_types:
                    raise ValueError()
                if item['type'] in {'command_execution', 'file_change', 'mcp_tool_call', 'web_search'}:
                    ident = item.get('id')
                    if not isinstance(ident, str) or not ident:
                        raise ValueError()
                    previous = tools.get(ident)
                    if previous and previous['type'] != item['type']:
                        raise ValueError()
                    if previous and previous['completed'] and kind == 'item.completed' and previous['item'] != item:
                        raise ValueError()
                    if not previous or kind == 'item.completed' or not previous['completed']:
                        tools[ident] = {'type': item['type'], 'completed': kind == 'item.completed', 'item': item}
            if kind == 'turn.completed':
                completions += 1
                value = event.get('usage')
                if not isinstance(value, dict):
                    errors.append('missing_usage')
                    continue
                for key in ('input_tokens', 'cached_input_tokens', 'output_tokens'):
                    if type(value.get(key)) is not int or value[key] < 0:
                        raise ValueError()
                if value['cached_input_tokens'] > value['input_tokens']:
                    raise ValueError()
                usage = value  # retain original fields, never synthesize missing reasoning tokens
        except (ValueError, TypeError):
            errors.append('malformed_event')
    if completions != 1:
        errors.append('completion_count')
    if usage is None:
        errors.append('missing_usage')
    if any(not item['completed'] for item in tools.values()):
        errors.append('incomplete_tool')
    return {'usage': usage, 'reasoning_tokens': None if usage is None else usage.get('reasoning_tokens'),
            'unique_tool_count': len(tools),
            'tool_failures': sum(v['item'].get('status') == 'failed' or
                                 v['item'].get('exit_code', 0) not in (0, None)
                                 for v in tools.values()),
            'errors': sorted(set(errors)), 'qualified': not errors}


def safe_files(root):
    """Reject links/reparse points, special files, and any path outside root."""
    root = Path(root)
    meta = root.lstat()
    if stat.S_ISLNK(meta.st_mode) or getattr(meta, 'st_file_attributes', 0) & 0x400:
        raise Refusal('link_or_reparse_point')
    root = root.resolve()
    found = {}
    for directory, dirs, files in os.walk(root, followlinks=False):
        if Path(directory) == root:
            dirs[:] = [d for d in dirs if d != '.git']
            files = [f for f in files if f != '.git']
        for name in dirs + files:
            path = Path(directory) / name
            meta = path.lstat()
            if stat.S_ISLNK(meta.st_mode) or getattr(meta, 'st_file_attributes', 0) & 0x400:
                raise Refusal('link_or_reparse_point')
            if not path.resolve().is_relative_to(root):
                raise Refusal('path_escape')
            if path.is_file():
                found[path.relative_to(root).as_posix()] = path.read_bytes()
            elif not path.is_dir():
                raise Refusal('special_file')
    return found


def git(repo, *args, env=None):
    result = subprocess.run(['git', '-c', 'core.hooksPath=' + os.devnull,
                             '-c', 'core.autocrlf=false', *args], cwd=repo,
                            env=env, capture_output=True, timeout=30)
    if result.returncode:
        raise Refusal('git_operation_failed')
    return result.stdout


def fixture_bytes(name):
    """Verify original provenance and explicitly recorded neutral text amendments."""
    provenance = json.loads((ROOT / 'source-provenance.json').read_text())
    amendments = json.loads((ROOT / 'fixture-amendments.json').read_text())['files']
    original_hash = provenance['files'][name]['sha256']
    data = (ROOT / name.removeprefix('research/')).read_bytes()
    amendment = amendments.get(name)
    if amendment:
        old, new = amendment['old_text'].encode(), amendment['new_text'].encode()
        if (amendment['original_sha256'] != original_hash or data.count(new) != 1
                or digest(data) != amendment['modified_sha256']
                or digest(data.replace(new, old)) != original_hash):
            raise Refusal('fixture_amendment_drift')
    elif digest(data) != original_hash:
        raise Refusal('fixture_source_drift')
    return data


def stage_r001(destination, scratch):
    """Allowlisted export; hidden controls, research instructions and Git history excluded."""
    destination = Path(destination)
    if destination.exists():
        raise Refusal('destination_exists')
    destination.mkdir(parents=True)
    env = clean_env(scratch)
    for source, name in [('baseline/app.py', 'app.py'), ('fixture_config.py', 'fixture_config.py'),
                         ('pyproject.toml', 'pyproject.toml')]:
        key = 'research/fixtures/R-001-click-config-defaults/' + source
        data = fixture_bytes(key)
        write_new(destination / name, data)
    write_new(destination / 'AGENTS.md', b'Implement the requested behavior and preserve existing behavior.\n')
    git(destination, 'init', '--initial-branch=main', env=env)
    git(destination, 'add', '--', '.', env=env)
    env.update(GIT_AUTHOR_NAME='Fixture', GIT_COMMITTER_NAME='Fixture',
               GIT_AUTHOR_EMAIL='fixture@example.invalid', GIT_COMMITTER_EMAIL='fixture@example.invalid',
               GIT_AUTHOR_DATE='2000-01-01T00:00:00+00:00', GIT_COMMITTER_DATE='2000-01-01T00:00:00+00:00')
    git(destination, '-c', 'commit.gpgsign=false', 'commit', '-m', 'Baseline', env=env)
    return git(destination, 'rev-parse', 'HEAD', env=env).decode().strip()


def capture(repo, output, scratch):
    """Restricted complete working-tree snapshot plus all refs, reachable commits and bundle."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    env = clean_env(scratch)
    gitdir = Path(repo) / '.git'
    if not gitdir.is_dir() or gitdir.is_symlink() or getattr(gitdir.lstat(), 'st_file_attributes', 0) & 0x400:
        raise Refusal('independent_git_directory_required')
    files = safe_files(repo)
    hashes, modes = {}, {}
    for name, data in files.items():
        target = output / 'tree' / name
        target.parent.mkdir(parents=True, exist_ok=True)
        write_new(target, data)
        hashes[name] = digest(data)
        modes[name] = stat.S_IMODE((Path(repo) / name).stat().st_mode)
        target.chmod(modes[name])
    refs = git(repo, 'for-each-ref', '--format=%(refname) %(objectname)', env=env).decode().splitlines()
    head = git(repo, 'rev-parse', 'HEAD', env=env).decode().strip()
    commits = git(repo, 'rev-list', '--all', 'HEAD', env=env).decode().splitlines()
    git(repo, 'bundle', 'create', str((output / 'history.bundle').resolve()), '--all', 'HEAD', env=env)
    write_new(output / 'tracked.patch', git(repo, 'diff', '--no-ext-diff', '--no-textconv', 'HEAD', env=env))
    record = {'head': head, 'refs': refs, 'commits': commits, 'files': hashes, 'modes': modes,
              'tree_sha256': digest(canonical({'files': hashes, 'modes': modes})),
              'solution': 'checked_out_working_tree'}
    write_new(output / 'capture.json', canonical(record))
    return record


def assert_clean_bundle(files, expected, forbidden=()):
    if set(files) != set(expected):
        raise Refusal('unexpected_bundle_members')
    for name, data in files.items():
        if digest(data) != expected[name]:
            raise Refusal('bundle_hash_mismatch')
        lower = data.lower()
        if any(value.lower() in lower for value in forbidden):
            raise Refusal('contamination_canary')


def review_bundle(snapshot, destination, product_paths, neutral_inputs, forbidden=()):
    """Explicit product inventory required; unknown files block rather than disappear.

    Process-only paths must be classified independently before calling. Product docs
    must be retained even if they suggest an arm. This is not an automatic blinder.
    """
    files = safe_files(Path(snapshot) / 'tree')
    if set(files) != set(product_paths):
        raise Refusal('product_inventory_requires_review')
    for name, data in {**files, **neutral_inputs}.items():
        if not re.fullmatch(r'[A-Za-z0-9_./-]+', name) or '..' in name.split('/') or name.startswith('/'):
            raise Refusal('unsafe_bundle_path')
        if name.split('/')[0] in {'.git', 'raw', 'controls', 'tests', 'research'}:
            raise Refusal('restricted_bundle_member')
        if any(token.lower() in data.lower() for token in forbidden):
            raise Refusal('redaction_requires_review')
    if set(files) & set(neutral_inputs):
        raise Refusal('bundle_name_collision')
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=False)
    for name, data in {**files, **neutral_inputs}.items():
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        write_new(target, data)


def launch(manifest):
    # Deliberately unconditional: self-attested booleans or a forged manifest cannot enable it.
    raise Refusal('real_launch_disabled: verified isolation and subscription-only no-paid-fallback adapter absent')


def simulate(mode, output):
    if mode not in {'success', 'negative', 'malformed', 'missing', 'timeout', 'orphan'}:
        raise Refusal('unknown_simulation')
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=False)
    workspace = output / 'workspace'
    baseline = stage_r001(workspace, output)
    started = datetime.now(timezone.utc).isoformat()
    process = bounded_process([sys.executable, str(ROOT / 'fake_cli.py'), mode], workspace,
                              clean_env(output), 0.6 if mode == 'timeout' else 5, output / 'raw')
    events = parse_events((output / 'raw/stdout.raw').read_bytes())
    snapshot = capture(workspace, output / 'capture', output)
    failure = ('timeout' if process['timeout'] else 'process_nonzero' if process['exit_code'] else
               'telemetry_invalid' if not events['qualified'] else None)
    record = {'kind': 'synthetic_instrumentation_only', 'mode': mode, 'attempt': 1,
              'run_id': digest((mode + started).encode())[:24], 'started_utc': started,
              'completed_utc': datetime.now(timezone.utc).isoformat(), 'baseline_commit': baseline,
              'runner_sha256': digest(Path(__file__).read_bytes()),
              'fake_cli_sha256': digest((ROOT / 'fake_cli.py').read_bytes()),
              'runtime': sys.version.split()[0], 'process': process, 'telemetry': events,
              'failure_class': failure, 'capture_tree_sha256': snapshot['tree_sha256'],
              'automatic_retries': 0, 'manual_interventions': 0, 'agent_execution': False,
              'rework_proxy': None, 'test_invocations': None, 'agent_elapsed_seconds': None,
              'evaluation': None, 'model': None, 'treatment': None}
    write_new(output / 'attempt.json', canonical(record))
    return record


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['check', 'run', 'parse', 'simulate', 'preflight', 'handoff', 'review-packet', 'review-archive'])
    parser.add_argument('input', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--inventory', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command in ('review-packet', 'review-archive'):
            from reviewer_packet import build, archive
            from preflight import load_record
            if args.output is None or args.inventory is None:
                raise Refusal('review_output_and_contract_required')
            operation = archive if args.command == 'review-archive' else build
            print(json.dumps(operation(args.input, args.output, load_record(args.inventory.read_bytes())), sort_keys=True))
            return 0
        if args.command == 'handoff':
            from handoff import transfer
            from preflight import load_record
            if args.output is None or args.inventory is None:
                raise Refusal('handoff_output_and_inventory_required')
            report = transfer(args.input, args.output, load_record(args.inventory.read_bytes()))
            print(json.dumps(report, sort_keys=True))
            return 0
        if args.command == 'preflight':
            from preflight import load_record, qualify
            report = qualify(load_record(args.input.read_bytes()))
            print(json.dumps(report, sort_keys=True))
            return 0 if report['synthetic_policy_pass'] else 2
        if args.command == 'simulate':
            if args.output is None:
                raise Refusal('simulation_output_required')
            report = simulate(str(args.input), args.output)
            print(json.dumps({'kind': report['kind'], 'failure_class': report['failure_class'],
                              'telemetry': report['telemetry']}, sort_keys=True))
            return 0 if report['failure_class'] is None else 2
        if args.command == 'parse':
            report = parse_events(args.input.read_bytes())
            print(json.dumps(report, sort_keys=True))
            return 0 if report['qualified'] else 2
        manifest = json.loads(args.input.read_text(encoding='utf-8'))
        if args.command == 'run':
            launch(manifest)
        reasons = ['real_launcher_not_implemented']
        if manifest.get('protocol_commit') != PROTOCOL:
            reasons.append('governing_pin_mismatch')
        if manifest.get('runnable') is not False:
            reasons.append('manifest_must_be_non_runnable')
        reasons.extend(manifest.get('blocking', []))
        print(json.dumps({'runnable': False, 'blocking': sorted(set(reasons))}, sort_keys=True))
        return 2
    except (Refusal, OSError, ValueError, RecursionError, OverflowError) as exc:
        # Do not echo exception text from OS errors, which may disclose host paths.
        print(json.dumps({'runnable': False, 'error': str(exc) if isinstance(exc, Refusal) else 'invalid_input'}))
        return 2


if __name__ == '__main__':
    sys.exit(main())
