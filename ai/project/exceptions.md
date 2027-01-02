# Exceptions

Shared rules that this pack does not follow yet. Only the owner approves an exception.

| Rules | What differs | Ends when | Status |
| --- | --- | --- | --- |
| PACK-016 | `progression/quest_theme.py` and `economy/emc_rarity.py` still know a mod's formats. | Both move to Packwright. | Approved 2026-12-26, temporary |
| PACK-004 | Generated files are not committed; CI and `packwright build` make them. | Permanent. | Approved 2027-01-01 |
| PY-001 | Packwright is taken from its `main` branch, not pinned to a commit, so one pack commit can build differently later. | Permanent. | Approved 2027-01-02 |
| PACK-003 | Content files live in `content/<feature>/`, not in `tools/`. | Permanent. | Approved 2027-01-01 |
