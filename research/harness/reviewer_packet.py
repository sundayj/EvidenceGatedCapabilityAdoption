"""Synthetic mechanical packet qualification; not proof of human blinding."""
from pathlib import Path
import re
import io
import tempfile
import zipfile
import runner as h
from handoff import inventory


def archive(snapshot, destination, contract):
    destination = Path(destination)
    if destination.exists() or destination.resolve().is_relative_to(Path(snapshot).resolve()):
        raise h.Refusal('archive_destination_not_fresh_or_separate')
    with tempfile.TemporaryDirectory(dir=destination.parent) as temporary:
        packet = Path(temporary)/'packet'
        build(snapshot, packet, contract)
        files = inventory(packet)
        data = io.BytesIO()
        with zipfile.ZipFile(data, 'w', compression=zipfile.ZIP_STORED) as output:
            for name in sorted(files):
                entry = zipfile.ZipInfo(name, date_time=(1980,1,1,0,0,0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                entry.compress_type = zipfile.ZIP_STORED
                output.writestr(entry, files[name])
        payload = data.getvalue()
        with zipfile.ZipFile(io.BytesIO(payload)) as check:
            if check.namelist() != sorted(files) or check.comment:
                raise h.Refusal('archive_inventory_mismatch')
            for entry in check.infolist():
                if (entry.date_time != (1980,1,1,0,0,0) or entry.create_system != 3
                        or entry.external_attr != 0o100644 << 16 or entry.extra or entry.comment
                        or check.read(entry.filename) != files[entry.filename]):
                    raise h.Refusal('archive_content_or_metadata_mismatch')
        h.write_new(destination, payload)
    return {'archive_sha256':h.digest(payload), 'mechanical_pass':True,
            'human_blinding_proven':False, 'runnable':False}


def build(snapshot, destination, contract):
    if not isinstance(contract, dict) or set(contract) != {'reviewer_id', 'files', 'forbidden'}:
        raise h.Refusal('review_contract_schema')
    if not isinstance(contract['reviewer_id'], str) or not re.fullmatch('[0-9a-f]{32}', contract['reviewer_id']):
        raise h.Refusal('opaque_reviewer_id_required')
    entries = contract['files']
    if not isinstance(entries, dict) or not entries:
        raise h.Refusal('explicit_classification_required')
    expected = {}
    roles = set()
    for name, entry in entries.items():
        if not isinstance(entry, dict) or set(entry) != {'role', 'sha256'}:
            raise h.Refusal('explicit_classification_required')
        role = entry['role']
        if role not in ('task', 'baseline', 'product', 'envelope', 'rubric'):
            raise h.Refusal('ambiguous_or_nonproduct_classification')
        if not isinstance(name, str) or not name.startswith(role + '/'):
            raise h.Refusal('role_path_mismatch')
        if not isinstance(entry['sha256'], str) or not re.fullmatch('[0-9a-f]{64}',entry['sha256']):
            raise h.Refusal('invalid_review_hash')
        roles.add(role); expected[name] = entry['sha256']
    if roles != {'task', 'baseline', 'product', 'envelope', 'rubric'}:
        raise h.Refusal('required_review_material_missing')
    forbidden = contract['forbidden']
    if not isinstance(forbidden, list) or not forbidden or any(not isinstance(v,str) or not v for v in forbidden):
        raise h.Refusal('controller_canaries_required')
    files = inventory(Path(snapshot)/'tree')
    for name in files:
        if any(token.casefold() in name.casefold() for token in forbidden):
            raise h.Refusal('review_path_canary')
    h.assert_clean_bundle(files, expected, tuple(v.encode() for v in forbidden))
    baseline = {'baseline/'+name: h.fixture_bytes('research/fixtures/R-001-click-config-defaults/'+source)
                for name, source in [('app.py','baseline/app.py'), ('fixture_config.py','fixture_config.py'),
                                     ('pyproject.toml','pyproject.toml')]}
    baseline['baseline/AGENTS.md'] = b'Implement the requested behavior and preserve existing behavior.\n'
    if {n:b for n,b in files.items() if n.startswith('baseline/')} != baseline:
        raise h.Refusal('frozen_baseline_mismatch')
    for name, source in {'task/task.txt': h.R001/'prompt.txt',
                         'envelope/envelope.md':h.ROOT/'review-materials/envelope.md',
                         'rubric/rubric.md':h.ROOT/'review-materials/rubric.md'}.items():
        if {n for n in files if n.startswith(name.split('/')[0]+'/')} != {name} or files.get(name) != source.read_bytes():
            raise h.Refusal('frozen_review_material_mismatch')
    destination = Path(destination)
    if destination.resolve().is_relative_to(Path(snapshot).resolve()):
        raise h.Refusal('review_destination_not_separate')
    h.review_bundle(snapshot, destination, list(expected), {}, tuple(v.encode() for v in forbidden))
    h.assert_clean_bundle(inventory(destination), expected)
    # ID stays in controller receipt, never in the reviewer-facing content tree.
    return {'reviewer_id': contract['reviewer_id'], 'packet_sha256': h.digest(h.canonical(expected)),
            'mechanical_pass': True, 'human_blinding_proven': False, 'runnable': False}
