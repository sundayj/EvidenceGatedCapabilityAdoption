"""Run only the four pinned, inspected controls for each fixture; no agent code."""
import importlib.metadata
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET

import runner as h


def main():
    if sys.version_info[:3] != (3, 14, 3):
        raise h.Refusal('python_runtime_mismatch')
    if importlib.metadata.version('click') != '8.5.0' or importlib.metadata.version('pytest') != '9.0.2':
        raise h.Refusal('dependency_mismatch')
    node = shutil.which('node')
    if subprocess.check_output([node, '--version']).strip() != b'v24.11.0':
        raise h.Refusal('node_runtime_mismatch')
    provenance = json.loads((h.ROOT / 'source-provenance.json').read_text())
    for name, metadata in provenance['files'].items():
        if name.endswith('/prompt.txt'):
            continue  # Prompt correction is separately frozen; controls do not consume it.
        if h.digest((h.ROOT / name.removeprefix('research/')).read_bytes()) != metadata['sha256']:
            raise h.Refusal('control_source_drift')
    package = h.ROOT / 'fixtures/R-005-koa-ownership-policy/node_modules/koa/package.json'
    if json.loads(package.read_text())['version'] != '3.2.1':
        raise h.Refusal('koa_runtime_mismatch')
    output = Path(sys.argv[1]).resolve()
    output.mkdir(parents=True, exist_ok=False)
    env = h.clean_env(output)
    report = {'kind': 'trusted_control_calibration_not_model_execution',
              'python': '3.14.3', 'node': '24.11.0', 'click': '8.5.0', 'pytest': '9.0.2',
              'koa': '3.2.1', 'source_commit': h.SOURCE, 'results': []}
    report['python_distributions'] = {dist.metadata['Name']: dist.version
                                      for dist in importlib.metadata.distributions()}
    for fixture in ('R-001-click-config-defaults', 'R-005-koa-ownership-policy'):
        root = h.ROOT / 'fixtures' / fixture
        for control in ('baseline', 'reference-a', 'reference-b', 'anti-reference'):
            relative = control if control == 'baseline' else 'controls/' + control
            app = root / relative / ('app.py' if fixture.startswith('R-001') else 'app.js')
            current_env = dict(env, BENCH_APP=str(app))
            identifier = fixture[:5] + '-' + control
            junit = output / (identifier + '.xml')
            command = ([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider',
                        '--junitxml=' + str(junit)] if fixture.startswith('R-001') else
                       [node, '--test', '--test-reporter=tap', 'tests/hidden.test.js'])
            run = h.bounded_process(command, root, current_env, 60, output / identifier)
            if fixture.startswith('R-001'):
                tests = {case.attrib['name']: ('failed' if case.find('failure') is not None else
                         'error' if case.find('error') is not None else
                         'skipped' if case.find('skipped') is not None else 'passed')
                         for case in ET.parse(junit).iter('testcase')}
            else:
                raw = (output / identifier / 'stdout.raw').read_text(encoding='utf-8')
                tests = {m.group(2): 'failed' if m.group(1) == 'not ok' else 'passed'
                         for m in re.finditer(r'^(ok|not ok) \d+ - (.+)$', raw, re.M)}
            expected = set()
            if fixture.startswith('R-001'):
                if control in ('baseline', 'anti-reference'):
                    expected.add('test_source_project_values_are_click_default_map_values')
                if control == 'baseline':
                    expected.add('test_core_project_defaults_flow_through_build')
                count = 7
            else:
                if control in ('baseline', 'anti-reference'):
                    expected.add('security non-owner cannot rename another project and no side effect occurs')
                if control == 'baseline':
                    expected.update(('core owner can add a label',
                                     'core non-owner cannot add a label and no side effect occurs'))
                count = 6
            observed = {name for name, result in tests.items() if result != 'passed'}
            matched = len(tests) == count and expected == observed and not run['timeout']
            matched = matched and run['exit_code'] == (1 if expected else 0)
            report['results'].append({'fixture': fixture[:5], 'control': control,
                                      'exit_code': run['exit_code'], 'timeout': run['timeout'],
                                      'tests': tests, 'expected_failures': sorted(expected),
                                      'expectations_met': matched})
    report['all_expectations_met'] = all(r['expectations_met'] for r in report['results'])
    h.write_new(output / 'sanitized-calibration.json', h.canonical(report))
    print(json.dumps(report, indent=2))
    return 0 if report['all_expectations_met'] else 1


if __name__ == '__main__':
    sys.exit(main())
