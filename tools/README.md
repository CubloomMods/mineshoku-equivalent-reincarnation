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
| `core/constants/` | Paths and check settings. | |
| (Packwright) | Store, check, build and ship the places; see [Landmark files and tools](../docs/design/landmark-tools.md). | `python -m packwright landmarks ...` |
| `checks/` | Generated files are current; a release takes every mod from CurseForge. | `python -m tools.checks.verify`, `python -m tools.checks.check_release` |
| `testing/` | Scripted client run and its auto-stop script. | `bash tools/testing/run_client.sh <log> <seconds>` |

`tests/` mirrors `tools/`. Checks that read the whole pack, not one module, are in `tests/content/`.

## Build and play

```
python -m packwright build    write every generated file from content/ and the places
python -m packwright play     build, copy into test/client and open the game (refuses while it runs)
```

`play` needs the mods fetched (`python -m packwright fetch`) and portablemc installed.

## Test instances

The pack is tested in isolated folders under `test/` (ignored by Git), never in your own installs. Run from the repository root:

```
python -m packwright.features.testing.cli guard client|server
python -m packwright.features.testing.cli sync-server
python -m packwright.features.testing.cli sync-overrides
python -m packwright.features.testing.cli sync-client
python -m packwright.features.testing.cli run-server LOG CMDFILE
```

Of these, only the scripted run above launches or closes the client; `packwright play` opens it.

## Mineshoku dumps

After a Mineshoku update, with the test server synced, `python -m tools.testing.dump.dump_ids` refreshes the id, spell and technique dumps.
