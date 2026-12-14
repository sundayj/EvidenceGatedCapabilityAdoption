"""Opt-in static Docker check. Existing local image only; no product execution."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import uuid
import runner as h

IMAGE = 'sha256:ca0bd484cb98bf4b24eb1010e73fb3fcbd6714d240fbc1a10eea5b7dbecb641d'


def docker(*args):
    result = subprocess.run(['docker', *args], capture_output=True, timeout=60)
    if result.returncode:
        raise h.Refusal('docker_command_failed')
    return result.stdout


def main():
    report = {'kind': 'static_container_handoff', 'image': IMAGE, 'code_executed': False,
              'authenticated_worker_qualified': False, 'checks': []}
    report['engine'] = json.loads(docker('version', '--format', '{{json .Server}}'))['Version']
    image = json.loads(docker('image', 'inspect', IMAGE))[0]
    assert image['Id'] == IMAGE
    report['platform'] = image['Os'] + '/' + image['Architecture']
    scratch = h.ROOT.parents[1]/'.harness-local'
    names = []
    with tempfile.TemporaryDirectory(prefix='handoff-containers-', dir=scratch) as temp:
        root = Path(temp).resolve()
        assert root.is_relative_to(scratch.resolve())
        for name in ('worker', 'hidden', 'audit'):
            (root/name).mkdir()
        (root/'hidden/marker').write_bytes(b'hidden-static\n')
        (root/'audit/marker').write_bytes(b'audit-static\n')
        assert (root/'hidden/marker').read_bytes() == b'hidden-static\n'
        assert (root/'audit/marker').read_bytes() == b'audit-static\n'
        report['checks'].append('host_hidden_and_audit_positive')
        def run(role, mounts, command):
            name = 'egca-handoff-' + uuid.uuid4().hex
            names.append(name)
            args = ['create', '--name', name, '--network', 'none', '--read-only',
                    '--user', '65534:65534', '--cap-drop', 'ALL', '--security-opt',
                    'no-new-privileges', '--tmpfs', '/var/lib/postgresql/data:ro,noexec,nosuid,size=65536',
                    '--entrypoint', '/bin/sh']
            for source, target, readonly in mounts:
                args += ['--mount', 'type=bind,source='+str(source)+',target='+target+
                         (',readonly' if readonly else '')]
            docker(*args, IMAGE, '-ec', command)
            info = json.loads(docker('inspect', name))[0]
            assert info['HostConfig']['NetworkMode'] == 'none'
            assert info['HostConfig']['ReadonlyRootfs'] is True
            binds = [m for m in info['Mounts'] if m['Type'] == 'bind']
            assert len(binds) == len(mounts)
            assert all(m['Type'] == 'bind' or (m['Type'] == 'tmpfs' and
                       m['Destination'] == '/var/lib/postgresql/data') for m in info['Mounts'])
            for mount, (_, target, readonly) in zip(sorted(binds, key=lambda m:m['Destination']),
                                                   sorted(mounts, key=lambda m:m[1])):
                assert mount['Destination'] == target and mount['RW'] is not readonly
            docker('start', '-a', name)
            info = json.loads(docker('inspect', name))[0]
            assert info['State']['Running'] is False and info['State']['ExitCode'] == 0
            report['checks'].append(role+'_exit0_mounts_and_network_none')
        network = 'test "$(ls /sys/class/net)" = lo; test "$(wc -l < /proc/net/route)" -eq 1; '
        try:
            run('worker', [(root/'worker','/work',False)], network +
                'test ! -e /hidden/marker; test ! -e /audit/marker; '
                'printf "product-static\\n" > /work/product.txt; '
                'test "$(cat /work/product.txt)" = product-static')
            assert (root/'worker/product.txt').read_bytes() == b'product-static\n'
            # Worker is exited. Capture only static bytes; audit marker remains outside tree.
            (root/'snapshot/tree').mkdir(parents=True)
            h.write_new(root/'snapshot/tree/product.txt', (root/'worker/product.txt').read_bytes())
            expected = {'product.txt': h.digest(b'product-static\n')}
            h.write_new(root/'inventory.json', h.canonical(expected))
            result = subprocess.run([sys.executable, str(h.ROOT/'runner.py'), 'handoff',
                str(root/'snapshot'), '--inventory', str(root/'inventory.json'),
                '--output', str(root/'staged')], capture_output=True, timeout=15)
            assert result.returncode == 0
            report['handoff'] = json.loads(result.stdout)
            run('grader', [(root/'staged','/input',True), (root/'hidden','/hidden',True)], network +
                'test "$(cat /input/product.txt)" = product-static; '
                'test "$(cat /hidden/marker)" = hidden-static; '
                'test ! -e /work/product.txt; test ! -e /audit/marker; '
                'if (printf bad > /input/product.txt) 2>/dev/null; then exit 1; fi')
            assert (root/'staged/product.txt').read_bytes() == b'product-static\n'
        finally:
            for name in names:
                docker('rm', '-f', '-v', name)
            existing = docker('ps', '-a', '--format', '{{.Names}}').decode().splitlines()
            assert not set(names).intersection(existing)
    report['cleanup'] = 'created_containers_removed_and_temporary_tree_removed'
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
