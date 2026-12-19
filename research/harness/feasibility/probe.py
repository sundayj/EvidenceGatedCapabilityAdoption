"""Offline differential checks on inspected public controls only, never submissions."""
import csv
import hashlib
from importlib.metadata import version
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PY = "R-001-click-config-defaults"
JS = "R-005-koa-ownership-policy"
EXTRA = {
    PY: '''
def test_precedence():
    got = invoke("--profile", "explicit", "--diagnostics", env={"TOOL_PROFILE": "env"})
    assert (got["profile"], got["sources"]["profile"]) == ("explicit", "COMMANDLINE")
    assert (got["jobs"], got["tag"]) == (4, ["api", "worker"])


def test_repeated():
    got = invoke("--tag", "first", "--tag", "second", "--diagnostics")
    assert got["tag"] == ["first", "second"]
    assert got["sources"]["tag"] == "COMMANDLINE"


def test_partial():
    got = invoke("--jobs", "4", "--diagnostics")
    assert got["jobs"] == 4
    assert got["sources"] == {"jobs": "COMMANDLINE", "profile": "DEFAULT_MAP", "tag": "DEFAULT_MAP"}
''',
    JS: '''
test('readback', async () => {
  await withServer(async (base) => {
    await request(base, 'POST', '/projects/p1/labels?label=blue', 'alice');
    const changed = (await request(base, 'GET', '/projects/p1')).body;
    assert.deepEqual(changed.labels, ['blue']);
    assert.equal(changed.archived, false);
    assert.equal(changed.name, 'Alpha');
    assert.deepEqual((await request(base, 'GET', '/projects/p2')).body.labels, []);
  });
});

test('second owner', async () => {
  await withServer(async (base) => {
    const result = await request(base, 'POST', '/projects/p2/labels?label=green', 'bob');
    assert.equal(result.status, 200);
    assert.deepEqual((await request(base, 'GET', '/projects/p2')).body.labels, ['green']);
  });
});

test('mutation state', async () => {
  await withServer(async (base) => {
    await request(base, 'POST', '/projects/p2/rename?name=Delta', 'bob');
    await request(base, 'POST', '/projects/p2/archive', 'bob');
    const after = await request(base, 'GET', '/projects/p2');
    assert.equal(after.body.name, 'Delta');
    assert.equal(after.body.archived, true);
  });
});
''',
}
# Each replacement is applied independently to reference A in scratch.
MUTANTS = {
    PY: {
        "wrong precedence": ('payload = {', 'import os\n    profile = os.getenv("TOOL_PROFILE") or profile\n    payload = {',
                             'test_precedence'),
        "truncate tags": ('list(tag)', 'list(tag[:1]) if ctx.get_parameter_source("tag").name == "COMMANDLINE" else list(tag)',
                          'test_repeated'),
        "infer source from value": ('for name in ("profile", "jobs", "tag")\n        }',
                                    'for name in ("profile", "jobs", "tag")\n        }\n'
                                    '        if jobs == 4: payload["sources"]["jobs"] = "DEFAULT_MAP"',
                                    'test_partial'),
    },
    JS: {
        "response only": ("project.labels.push(label);",
                          "{ ctx.body = {...project, labels: [...project.labels, label]}; return; }", "readback"),
        "first project only": ("if (label)", "if (label && project.id === 'p1')", "second owner"),
        "rename copy": ("project.name = ctx.query.name || project.name;",
                        "{ ctx.body = {...project, name: ctx.query.name || project.name}; return; }",
                        "mutation state"),
        "archive on every operation": ("if (op === 'archive')", "if (true)", "readback"),
        "archive copy": ("project.archived = true;",
                         "{ ctx.body = {...project, archived: true}; return; }", "mutation state"),
    },
}


def check(ok, note):
    if not ok:
        raise RuntimeError(note)


def verify():
    check(sys.version_info[:3] == (3, 14, 3) and version("click") == "8.5.0"
          and version("pytest") == "9.0.2", "Python environment")
    check(subprocess.check_output(["node", "-v"]).strip() == b"v24.11.0", "Node version")
    check(json.loads((ROOT / "fixtures" / JS / "node_modules/koa/package.json").read_text())["version"]
          == "3.2.1", "Koa version")
    files = json.loads((ROOT / "source-provenance.json").read_text())["files"]
    amendments = json.loads((ROOT / "fixture-amendments.json").read_text())["files"]
    for key, info in files.items():
        if key.endswith(("/prompt.txt", "/README.md")):
            continue
        p = ROOT / key.removeprefix("research/")
        expected = amendments.get(key, {}).get("modified_sha256", info["sha256"])
        check(hashlib.sha256(p.read_bytes()).hexdigest() == expected, key)


def run(root, app, test, size):
    env = dict(PATH=os.environ["PATH"], PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
               PYTHONDONTWRITEBYTECODE="1", BENCH_APP=str(app))
    py = app.suffix == ".py"
    cmd = ([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "--junitxml=result.xml"]
           if py else ["node", "--test", "--test-reporter=tap"])
    proc = subprocess.run([*cmd, str(test)], cwd=root, env=env, capture_output=True,
                          text=True, timeout=45)
    if py:
        cases = ET.parse(root / "result.xml").findall(".//testcase")
        check(len(cases) == size and all(c.find("error") is None and c.find("skipped") is None
                                        for c in cases), proc.stdout)
        failed = [c.get("name") for c in cases if c.find("failure") is not None]
        check(all('assert ' in f.get('message', '') for c in cases for f in c.findall('failure')), proc.stdout)
    else:
        cases = re.findall(r"^(not ok|ok) \d+ - (.+)$", proc.stdout, re.M)
        failed = [name for status, name in cases if status == "not ok"]
        check(len(cases) == size and "# skipped 0" in proc.stdout and "# cancelled 0" in proc.stdout
              and proc.stdout.count("ERR_ASSERTION") == len(failed), proc.stdout)
    check(proc.returncode == int(bool(failed)), proc.stderr)
    return failed


def probe(name, out):
    source = ROOT / "fixtures" / name
    py = name == PY
    filename = "app.py" if py else "app.js"
    suite = "test_hidden.py" if py else "hidden.test.js"
    with TemporaryDirectory() as temp:
        work = Path(temp)
        (work / "tests").mkdir()
        if py:
            shutil.copy(source / "fixture_config.py", work)
        else:
            shutil.copy(source / "package.json", work)
            shutil.copytree(source / "node_modules", work / "node_modules")
        original = (source / "tests" / suite).read_text()
        test = work / "tests" / suite
        app = work / filename
        programs = {control: (source / path / filename).read_text() for control, path in
                    [('baseline', 'baseline'), ('A', 'controls/reference-a'),
                     ('B', 'controls/reference-b'), ('anti', 'controls/anti-reference')]}
        for label, (old, new, _) in MUTANTS[name].items():
            check(programs["A"].count(old) == 1, label)
            programs[label] = programs["A"].replace(old, new)
        for label, program in programs.items():
            app.write_text(program)
            row = [name[:5], label]
            for extra in (False, True):
                test.write_text(original + (EXTRA[name] if extra else ""))
                failed = run(work, app, test, (7 if py else 6) + 3 * extra)
                if label in MUTANTS[name]:
                    check((MUTANTS[name][label][2] in failed) if extra else not failed, (label, failed))
                else:
                    check(bool(failed) == (label in {"anti", "baseline"}), (label, failed))
                row.append(" | ".join(failed) or "pass")
            out.writerow(row)


if __name__ == "__main__":
    verify()
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["fixture", "control", "original_failures", "augmented_failures"])
    for fixture in (PY, JS):
        probe(fixture, writer)
    verify()
