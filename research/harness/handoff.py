"""Checked offline staging only; never executes product code or qualifies isolation."""
from pathlib import Path
import re
import runner as h


def inventory(root):
    # safe_files intentionally excludes Git metadata for captures; here it must
    # instead be rejected, including nested Git metadata and empty directories.
    files = h.safe_files(root)
    for path in Path(root).rglob('*'):
        relative = path.relative_to(root)
        for part in relative.parts:
            if (not re.fullmatch(r'[A-Za-z0-9_-]+(?:\.[A-Za-z0-9_-]+)*', part)
                    or part.lower() in {'con', 'nul', 'aux', 'prn', 'com1', 'lpt1'}):
                raise h.Refusal('unsupported_handoff_path')
        if path.is_dir() and not any(path.iterdir()):
            raise h.Refusal('unexpected_empty_directory')
    names = [name.casefold() for name in files]
    if len(names) != len(set(names)):
        raise h.Refusal('ambiguous_handoff_path')
    return files


def transfer(snapshot, destination, expected):
    """Expected hashes must come from a separately retained controller receipt.

    This checks bytes, not receipt authority. Caller must stop producers first.
    No evaluator is allowed to consume a directory without a successful receipt.
    """
    source = Path(snapshot) / 'tree'
    destination = Path(destination)
    if destination.exists() or destination.resolve().is_relative_to(Path(snapshot).resolve()):
        raise h.Refusal('handoff_destination_not_fresh_or_separate')
    if not isinstance(expected, dict) or not expected or any(
            not isinstance(v, str) or not re.fullmatch('[0-9a-f]{64}', v) for v in expected.values()):
        raise h.Refusal('invalid_handoff_inventory')
    h.assert_clean_bundle(inventory(source), expected)
    h.review_bundle(snapshot, destination, list(expected), {})
    h.assert_clean_bundle(inventory(destination), expected)
    return {'kind': 'offline_checked_staging', 'verified': True,
            'inventory_sha256': h.digest(h.canonical(expected)), 'file_count': len(expected),
            'os_isolation_qualified': False, 'code_executed': False, 'runnable': False}
