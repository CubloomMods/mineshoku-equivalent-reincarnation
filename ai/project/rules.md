# Project rules

Rules that only this pack has. The shared rules are in `ai/standards/`.

## Releases

- A pack release (a `v*` tag) takes every mod from CurseForge, including our own (PACK-002).
- `ownMods` in `packwright.json` is empty at a release.
- Between releases, a build of our mods that is not on CurseForge yet may be listed in `ownMods`.
- CI enforces this with `tools/release/check_release.py` on `v*` tags and on pull requests from `release/*` branches.
