# Everything we can make our own

One list of what a player sees or hears, so a new look does not need a new task. Checked against the pack's files, Equivalent Access's code and the assets each mod ships. Nothing here was judged from the game.

"Pack" means a file in `pack/overrides` is enough. "Mod" means Equivalent Access has to change first.

## Equivalent Access

| What | Today | Needs |
|---|---|---|
| Codex, Skills and Compasses windows | Ours | Pack |
| Colours, and the icons of tabs and requirements | Ours, in `codex_theme.json` | Pack |
| Coin pictures | The mod's | Pack: `textures/font/coins.png` |
| All wording | Partly ours | Pack: `lang/en_us.json` |
| Chronicle scenes | Ours, six stories | Pack |
| Compass faces | Ours, 21 places | Pack |
| School and spell icons | Mineshoku's | Pack |
| Bestiary heads | Taken from the creature | Pack: `textures/gui/sprites/heads/<mod>/<creature>.png` |
| Codex sounds: click, page, coins, stamp, unlock | Vanilla sounds | Pack: `sounds.json` and our `.ogg` files |
| Vouchers, Knowledge Scroll, Sigil, Keepsake, Codex Tablet | The mod's, drafts for four | Pack: `textures/item` |
| Codex Table | The mod's, draft | Pack: textures, or the block model for a new shape |
| Keepsake picture for each story | One for all, drafts for six | **Mod** |
| Sigil picture for each creature | One for all | **Mod** |
| Scroll picture for each knowledge set | One for all | **Mod** |
| Sounds of using a Sigil, a voucher and a scroll | Vanilla sounds named in code | **Mod** |
| Where things sit in a window | Fixed in code | **Mod** |

## One mod change that ends the "Mod" rows

Do these in one release of Equivalent Access, the way compasses already work: the item or sound is looked up by id, and the shared one is used when a pack has none.

1. Keepsake, Sigil and scroll pictures by story, creature and knowledge set.
2. Sigil, voucher and scroll sounds as events in `sounds.json`.

Window layouts stay fixed. Making them data is far more work than any look we have asked for.

## The rest of the pack

| What | Today | Needs |
|---|---|---|
| Quest book backgrounds | 16 copies of one parchment | Pack |
| Quest book frame and colours | FTB's | Pack: `assets/ftbquests/ftb_quests_theme.txt` |
| Quest icons | 37 of 80 are vanilla items | Pack |
| Buttons | Ours | Pack |
| Inventory, hotbar, hearts, tooltips, containers | Vanilla | Pack: vanilla sprites |
| Splash texts | Vanilla | Pack: `assets/minecraft/texts/splashes.txt` |
| Names of any item, block, creature or place of any mod | Theirs | Pack: a `lang` file |
| Backpacks, storage, waystones, Lootr chests | Their own art | Pack: textures |
| Structure loot, residents and names | Partly ours | Pack: Steadings files and data packs |
| Default key binds and video settings | Each game's own | Pack: a defaults file, not chosen |
| Server list icon and message | None | Server files |
| Cover and logo (`assets/`) | Generic night scene | `tools/features/interface/make_cover.py` |
| CurseForge page text and screenshots | None | Written by hand |

## Left to Mineshoku

The [style guide](../UI_STYLE_GUIDE.md) leaves the title screen, loading screen, menu music, and Mineshoku's inventory, HUD and journal as they are. A resource pack could replace Mineshoku's art, but it would fight the mod we follow.

## Order

1. The mod change above, so nothing later waits for a release.
2. Items and the Codex Table, from the drafts.
3. Quest book frame and backgrounds.
4. Vanilla screens, splash texts and names.
5. Cover, logo and the CurseForge page.
