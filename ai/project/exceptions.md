# Exceptions

Shared rules that this pack does not follow yet. Only the owner approves an exception.

| Rules | What differs | Ends when | Status |
| --- | --- | --- | --- |
| STYLE-003 | One module may hold a family of small value types, such as the quest task types. | The shared rule allows it, or the owner asks for the split. | Approved by owner, 2026-12-25 |
| PACK-016 | Features name item and entity ids; only integrations know file formats and commands. | The shared rule says so. | Approved by owner, 2026-12-25 |
| PACK-016 | `features/interface/`, `progression/quest_theme.py` and `economy/emc_rarity.py` still know a mod's formats. The menus are replaced with Mineshoku 0.2.0. | That work moves or removes them. | Proposed |
| HOOK-001, HOOK-005 | No commit hook. CI runs the checks. | A Python hook exists in the shared standards. | Approved by owner, 2026-12-25 |
| STYLE-001 | Overriding methods, `main()`, nested helpers, record fields, test code and the drawing helpers of `features/interface/` have no doc strings. | The owner asks for them. | Proposed |
| STYLE-004, PY-003 | Module constants stay with the module that owns them; only repository paths are in `core/constants/`. | A constant is needed by a second owner. | Proposed |
| STYLE-006 | Failures are exceptions defined beside the code that raises them, with no `core/errors/`. | A tool treats two failures differently. | Proposed |
| PY-002 | Test functions have no type hints. | The owner asks for them. | Proposed |
| PACK-005 | The title screen text is written by hand and out of date. | Mineshoku 0.2.0 replaces the screen. | Proposed |
