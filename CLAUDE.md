# Project rules

## Releases
- A pack release (a `v*` tag) takes every mod from CurseForge, including our own. No jar is bundled, so `ownMods` in
  `packwright.json` must be empty. Never release a ZIP that carries a jar from GitHub.
- Between releases, a build of our mods that is not on CurseForge yet may be listed in `ownMods` for development and testing.
- CI enforces this with `tools/release/check_release.py` on `v*` tags and on pull requests from `release/*` branches.
