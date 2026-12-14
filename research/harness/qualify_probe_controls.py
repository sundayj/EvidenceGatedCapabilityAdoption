"""Offline checks for the dedicated disposable Linux worker; never starts a turn.

Run as its unprivileged worker identity, within a network namespace with no route.
Only the dedicated CODEX_HOME's skill configuration is changed. No auth is read.
"""
import argparse
import json
import os
from pathlib import Path
import selectors
import subprocess
import tempfile
import time


class Metadata:
    def __init__(self, binary):
        self.process = subprocess.Popen([binary, 'app-server', '--stdio', '--strict-config'],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True)
        self.serial = 0
        self.call('initialize', {'clientInfo': {'name': 'offline-controls', 'version': '1'}})
        self.process.stdin.write('{"method":"initialized"}\n')
        self.process.stdin.flush()

    def call(self, method, params):
        assert method in {'initialize', 'skills/list', 'skills/config/write'}
        self.serial += 1
        self.process.stdin.write(json.dumps({'id': self.serial, 'method': method, 'params': params})+'\n')
        self.process.stdin.flush()
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ)
            deadline = time.monotonic()+10
            while time.monotonic() < deadline:
                if not selector.select(0.5):
                    continue
                line = self.process.stdout.readline()
                if not line:
                    raise RuntimeError('metadata_process_exited')
                value = json.loads(line)
                if value.get('id') == self.serial:
                    if 'error' in value:
                        raise RuntimeError('metadata_request_refused:'+method)
                    return value['result']
        raise RuntimeError('metadata_timeout')

    def skills(self, cwd):
        data = self.call('skills/list', {'cwds': [cwd], 'forceReload': True})['data']
        assert len(data) == 1 and not data[0]['errors']
        return data[0]['skills']

    def close(self):
        self.process.terminate()
        try:
            self.process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait(timeout=3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--binary', required=True)
    parser.add_argument('--workspace', required=True)
    args = parser.parse_args()
    metadata = Metadata(args.binary)
    try:
        skills = metadata.skills(args.workspace)
        assert skills, 'positive_discovery_control_missing'
        first = skills[0]
        metadata.call('skills/config/write', {'path': first['path'], 'enabled': True})
        assert any(s['path'] == first['path'] and s['enabled'] for s in metadata.skills(args.workspace))
        for skill in skills:
            metadata.call('skills/config/write', {'path': skill['path'], 'enabled': False})
        assert not any(s['enabled'] for s in metadata.skills(args.workspace))
    finally:
        metadata.close()
    metadata = Metadata(args.binary)
    try:
        final = metadata.skills(args.workspace)
        assert not any(s['enabled'] for s in final)
        print(json.dumps({'skill_positive_control': True, 'restart_enabled_skills': 0,
                          'disabled_catalog_entries': len(final), 'model_context_verified': False}))
    finally:
        metadata.close()
    with tempfile.TemporaryDirectory(dir=Path(os.environ['CODEX_HOME'])) as temporary:
        rules = Path(temporary)/'probe.rules'
        rules.write_text('prefix_rule(pattern=["printf", "TELEMETRY_OK"], decision="allow")\n')
        for label, command in [('marker', ['printf','TELEMETRY_OK']),
                               ('suffix', ['printf','TELEMETRY_OK','EXTRA']),
                               ('unmatched', ['printf','OTHER'])]:
            result = subprocess.run([args.binary,'execpolicy','check','--rules',str(rules),'--',*command],
                                    capture_output=True,text=True,timeout=5)
            assert result.returncode == 0
            verdict = json.loads(result.stdout)
            assert verdict.get('decision') == ('allow' if label != 'unmatched' else None)
            print(json.dumps({'policy_case':label, 'result':verdict}))
        rules.write_text('prefix_rule(pattern=[], decision="forbidden")\n')
        result = subprocess.run([args.binary,'execpolicy','check','--rules',str(rules),'--','printf','TELEMETRY_OK'],
                                capture_output=True,text=True,timeout=5)
        assert result.returncode != 0
        print(json.dumps({'empty_prefix_rejected':result.returncode != 0,
                          'marker_only_boundary_qualified':False, 'inference_attempted':False}))


if __name__ == '__main__':
    main()
