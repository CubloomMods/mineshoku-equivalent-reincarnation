# Mineshoku: Equivalent Reincarnation - UI Style Guide (v1)

**Principle: follow Mineshoku.** Its inventory, HUD, journal and spell screens are the screens players see most, so the rest of the pack
(menus, buttons, tooltips, cover art) is styled to sit next to them. Colors below were *measured* from Mineshoku's own UI textures
(only the colors are reused, no artwork is copied).

## Palette
| Role | Hex | Use |
|---|---|---|
| Parchment light | `#D8C898` | panel highlights, text on dark |
| Parchment | `#C8B088` | main panel fill (cards, tooltips) |
| Parchment shade | `#C0A880` | panel shadow / inset |
| Ink | `#382808` | text on parchment |
| Wood dark | `#503018` | frames, outlines, pressed buttons |
| Wood | `#684828` | button body, borders |
| Wood mid | `#805830` | button hover body |
| Wood light | `#A07040` | bevel highlight |
| Gold | `#B88830` | trims, dividers, selected state |
| Gold bright | `#E8C060` | titles, highlights (derived) |
| Night | `#1C1410` | dark backgrounds behind parchment (derived) |
| EMC accent | `#5CC8E8` | everything EMC / ProjectE |
| Magic accent | `#8A6CD8` | everything Mineshoku magic |
| Danger | `#B83A2A` | warnings only |

Rule: **warm browns/golds for chrome, cool accents only for meaning** (cyan = EMC, violet = magic). No blue/purple chrome.

## Typography
- In-game: Minecraft's own font (matches Mineshoku). Never replace it.
- Logo / big titles only: bold serif (the logo art).
- Title case for buttons, no ALL CAPS except the logo.

## Components
- **Buttons:** wood body, 2px dark-wood outline, gold top bevel; hover = wood mid + bright gold outline; disabled = 50% desaturated.
- **Panels / cards:** parchment fill, wood frame, gold corner studs, ink text (never white on parchment).
- **Tooltips:** dark night fill with a gold 1px frame, parchment text.
- **Scrollbars / sliders / tabs:** wood track, gold handle.
- **Backgrounds:** warm dusk scenes (amber horizon, deep teal/plum sky); title/pause use a darkened scene, never flat grey.

## Where it applies (and who controls it)
| Screen | How | Status |
|---|---|---|
| Title hub, pause menu, world select, options | FancyMenu layouts + vanilla widget sprites | planned |
| All vanilla-styled widgets | sprite overrides in the always-on KubeJS resource pack | planned |
| Loading screen | Drippy Loading Screen (NeoForge's red startup window can only be resized) | planned |
| Mineshoku inventory/HUD/journal | untouched (reference style) | n/a |
| Quest book, Jade, AE2, Create, Sodium/Iris, JEI | per-mod themes where available, otherwise left | later |

## Don'ts
- No third-party artwork, no anime character art, no Mojang logo in custom screens.
- No text baked into background images (logo is a separate element; all other text is real UI text).
