# Tools

This pack's content and the scripts that turn it into the files in `pack/`. The engine is [Packwright](https://github.com/CubloomMods/Packwright).

## Set up

Python 3.15, from the repository root:

```
python -m venv .venv
.venv/Scripts/python -m pip install --group dev
```

To work on Packwright at the same time, then run `.venv/Scripts/python -m pip install -e ../Packwright`.

Check the code with `ruff format tools tests`, `ruff check tools tests`, `mypy` and `python -m unittest discover -s tests -t .`.

## Folders

| Folder | Holds | Main commands |
|---|---|---|
| `features/economy/` | The numbers and text of the coin economy, and the Equivalent Access files built from them. | `build` |
| `features/interface/` | Widgets and cover art. | `make_widget_pack`, `make_cover`, `make_story_scenes`, `make_codex_look`, `make_compasses` |
| `core/constants/` | Paths and check settings. | |
| (Packwright) | Store, check, build and ship the places; see [Landmark files and tools](../docs/design/landmark-tools.md). | `python -m packwright landmarks ...` |
| `checks/` | Generated files are current; a release takes every mod from CurseForge. | `python -m tools.checks.verify`, `python -m tools.checks.check_release` |
| `testing/` | Scripted client run and its auto-stop script. | `bash tools/testing/run_client.sh <log> <seconds>` |

`tests/` mirrors `tools/`. Checks that read the whole pack, not one module, are in `tests/content/`.

## Test instances

The pack is tested in isolated folders under `test/` (ignored by Git), never in your own installs. Run from the repository root:

```
python -m packwright.features.testing.cli guard client|server
python -m packwright.features.testing.cli sync-server
python -m packwright.features.testing.cli sync-overrides
python -m packwright.features.testing.cli sync-client
python -m packwright.features.testing.cli run-server LOG CMDFILE
```

Nothing here launches or closes the client, except the scripted run above.

## Mineshoku dumps

After a Mineshoku update, with the test server synced, `python -m tools.testing.dump.dump_ids` refreshes the id, spell and technique dumps.
