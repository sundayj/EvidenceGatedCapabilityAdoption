# R-001 neutrality correction — 2026-12-14 UTC

Follow-up to immutable implementation/evidence commit
`59c9a90a942ef87de2df88c4e05021a988d39083`. Independent coordinator review
requested removal of two leading docstring passages. The baseline now says only
`Build using resolved options.`; the configuration docstring describes empty
configuration semantics without referring to hidden tests. No executable AST
change was observed after excluding docstrings. CLI help necessarily reflects
the shorter baseline documentation; command resolution behavior is unchanged.

`source-provenance.json` and all previous evidence files are unchanged.
`fixture-amendments.json` preserves the exact old/new byte replacements and
SHA-256 hashes. Staging and calibration verify the modified hash, the recorded
original hash, and recovery of the original bytes by reversing the replacement.
An isolated unrecorded `return {}` -> `return None` mutation was refused with
`fixture_amendment_drift`.

New baseline app SHA-256:
`7245900925be2f7dd68e98026e7c36782b859e4ff0c2a802aa024b02ee23120e`.
New fixture config SHA-256:
`ae37e02ef6e201e8b19f90db86b980c8429fff198e5fcb7e06f570cb7537ab35`.

Executed `calibrate.py .harness-local/calibration-neutrality-01`: exit 0;
all eight R-001/R-005 control outcomes matched their expected per-test results.
The sanitized result is byte-identical to existing `calibration.json`, SHA-256
`aea3d2b734b872697ae45f948e2b05d2ffc3229b80f9b829a70648aedcccc71a`.
Raw output remains local and ignored. No historical evidence was overwritten.

Five representative unittest cases passed in 16.830 seconds: reproducible
allowlisted baseline, untracked/ignored/branch capture, contamination refusal,
unconditional live-launch refusal, and all six standalone CLI simulation modes
with immutable-attempt checks. Both edited files passed executable-AST equality
against the parent commit. No model or treatment was launched.

Re-frozen proposal SHA-256:
`e34174123a87592c739b6218b97172c3b071d27a40855645aa911083ff01e2ba`.
New deterministic exported baseline commit:
`edd892384c0f6e8258b713181b1a39dc5bbaf3fc`.
`freeze.py --check` returned `manifest reproducible`.

Compared old/new manifest protocol, source pin, D, treatments, runtime, policy,
randomization, isolation, billing, review, execution window, runnable flag and
blocking list: all unchanged. Overall neutrality/blinding qualification remains
pending; removing these two cues does not approve the fixture or enable launch.
No push, issue comment, main change or amended historical commit.
