# Building standards for landmarks

How to analyse, design, build and check a landmark: a generated place with a building, residents, loot and an anchor.

<!-- standards-requires: generic/engineering.md, generic/testing.md, frameworks/minecraft-modpack.md -->

## World fit

**LAND-001 — Design for where it spawns (MUST).**
- Design the place as part of a Minecraft world, not as a model on a blank plane.
- Choose only biomes whose ground and plants suit its materials, and look at it against each one.
- Choose a size that the chosen biomes can place, and state it with the design.

**LAND-002 — Level border, no borrowed terrain (MUST).**
- The whole outer border of the template sits at one height, as ground with air above it.
- Do not build a cliff, hillside or backdrop that only looks right if the surrounding land matches it.
- Keep tall ground and tall parts inside the border.

## Anchor

**LAND-003 — The anchor is the heart of the place (MUST).**
- The anchor is a main element of the design that says what the place is, such as a sword in a stone at a sword school or a great crystal at a university.
- Give it a setting that marks it out: a pedestal, a room or a space built around it.
- Do not add a small prop to the finished building to serve as the anchor.

**LAND-004 — One anchor position (MUST).**
- The anchor is one block position. The same block may appear elsewhere in the building.
- It can be reached on foot. It needs no guard.

## Loot

**LAND-005 — Meaningful treasure (MUST).**
- Every place has one treasure container.
- It always gives at least one signature item of the place, drawn from a pool that belongs there, such as a blade at a sword school or a staff at a university.
- Ordinary loot is extra, never the whole treasure.

**LAND-006 — Where loot sits (MUST).**
- Loot stands indoors, unless the place has no indoors.
- Use the building's own chests, or remove them. No empty chest stands beside a loot one.
- A chest stands against something and has air above it, so it opens.
- No container is empty. A barrel or chest that is only decoration becomes a block that does not open.
- Leave some shelves and corners free for decoration.

## Residents and guards

**LAND-007 — Guards fit the setting (MUST).**
- A guard is a character or a mob of the themed mod whose story puts it at that place.
- When the story puts none there, or the mod's one does not work well enough, use an iron golem.
- Guards stand at the entrances.

**LAND-008 — Residents belong (MUST).**
- A resident fits its spot: a librarian in the library, students in the classrooms.
- A named character lives only where the story puts them.
- Every resident stands on free floor they can walk from, and nowhere they can get stuck.
- In a large place, every main section has at least one resident.

**LAND-009 — Counts by size (MUST).** The numbers are for the whole place. Loot containers and residents are minimums, not a reason to fill every space.

| Size | Such as | Loot containers | Better chests | Residents | Named | Guards |
| --- | --- | --- | --- | --- | --- | --- |
| Small | Monument, camp | 3 to 6 | 1 | 2 to 4 | 1 | 0 to 1 |
| Medium | School, village, court | 8 to 15 | 1 to 2 | 6 to 10 | 1 to 2 | 2 |
| Large | University | 30 to 40 | 3 to 4, counting the treasure | 18 to 25 | 2 to 3 | 4 |

## Method

**LAND-010 — Order of work (MUST).**

| Step | What to do | Done when | Owner's say |
| --- | --- | --- | --- |
| 1. Analyse the whole place | Every building, room, floor, tower, wall, gate, road and ground feature | Each section has what works, what is wrong and what stays | Confirms the list and order |
| 2. Study examples | Finished builds for each kind of space (LAND-012) | Notes on what they do that ours does not | Approves any download |
| 3. Design one section | Layout, materials, furniture, light and route, before writing blocks | Before and after pictures | Keeps, rejects or asks for another |
| 4. Build | Only what was kept (LAND-015) | The script runs on a saved copy | |
| 5. Check | LAND-017 and LAND-018 | All pass, or each failure is reported | |
| 6. Read back from the game | LAND-020 | Differences are explained | Asked first (PACK-012) |
| 7. Fresh world | The whole place new, same seed | The owner walks it | Approves |

- Do not start a step the owner has not allowed. "Show me" means pictures only, with no change to a draft or world.
- Take one section at a time. When the owner asks for several, each still gets its own pictures and can be undone alone.
- Agree one layout of the whole yard before designing any zone of it.

**LAND-011 — Analyse from the whole (MUST).**
- Start from the whole, not from the part last mentioned. A fault usually repeats elsewhere.
- Follow the player: gate, grounds, each door, each floor, each dead end, and back.
- At each doorway, stair head, ladder top and window, look ahead, up, down and behind.
- Judge a piece from where it is met, such as a statue from the gate and the main road.
- Read the blocks before claiming anything about them.
- Reuse the positions of the owner's screenshots for pictures.

**LAND-012 — Study finished builds (MUST).**
- Study at least three builds for each kind of space, at eye level as well as from above.
- Note ceiling height, wall division, material count, what stands at the walls and in the middle, light and entrances.
- Copy blocks only when the licence file allows it (PACK-014). Ask before downloading.
- Say how much was studied.

**LAND-013 — Design each section (MUST).**
- Offer a real design with layout, materials and focal point, not only the broken block moved.
- Offer two options when the owner may reasonably differ, with one recommended.
- Keep the outside look unless the owner asks otherwise, and say what changes outside.
- Design interiors by hand. Do not fill rooms with a script by rule.

**LAND-014 — Show pictures before asking (MUST).**
- Show before and after from the same spots, at eye level, plus one view from above.
- Look from every side a player can stand on, with doors open and closed.
- Run the checks first, then open every picture, criticise it and say what is still weak.

## Building

**LAND-015 — Structure first (MUST).**
- Build the structure first, then chests, then residents and loot tables.
- Move a resident, never the structure.
- Back up the draft before each save, and save only what the owner kept.
- In a live world, list the area you touch and never clear a building's own walls.

**LAND-016 — Shapes that hold up (SHOULD).**

| Topic | Rule |
| --- | --- |
| Ceiling | About 6 to 7 blocks high. Lower a tall one and give it beams |
| Walls | Two materials split by timber: wainscot below, pale panels above, posts between |
| Wide walls | A wall wider than 4 blocks gets a column, shelf or opening |
| Furniture | Against walls and around a focal point, varied, never stamped in rows |
| Walking | Routes 3 wide and 4 high where the room allows, never under 2 wide; main entrances 3 wide; nothing at head height |
| Widening | Widen the side that has room and keep the other wall, after checking what is behind it |
| Crude solid shapes | Decorate them before cutting them away |
| Small rooms and lofts | A clear place to walk and stand; a rail does not take up the floor |
| Windows | Nothing solid behind the glass; check the shape the panes take |
| Stairs | Never across a window or walled in on both sides; walkable without jumping; judged from both floors |
| Heavy pieces | No column, post or desk big enough to hide the room |
| Entrances | A frame, a roof or lintel, light and a path to it |
| Doors | One door, a pair or an open arch, never three; after widening, check both sides |
| Roofs | One design for every roof of a place: tiles, edges and ridge ends |
| Emblems | Fixed item frames and displays for swords or signs, so players cannot take them |
| Rugs | One colour and a clean shape |
| Floors | Reach the walls everywhere, including crowns and attics where walls step out |
| Galleries | A clear walkway, with shelves against solid wall |
| Rails | Unbroken, on a floor, round every opening, with ladder tops open; vary them beyond fences |
| Statues | Readable in size, pose and face from where they are seen; never across the way in |
| Grounds | A focal point may stand between gate and main door, with a clear lane past each side |
| Ground cover | Pave inside the walls; leave soil only where a tree is wanted |
| Fences | No narrow strip between a fence and a wall where a resident can get stuck |

## Checks

**LAND-017 — Nothing broken (MUST).** Passing means nothing is broken, not that the place looks good.

| Check | Fails when |
| --- | --- |
| Reach | A chest, resident, room or the anchor cannot be walked to from outside |
| Holes | Open air leads into a room, counting stairs and slabs as see-through |
| Floor gaps | A floor stops short of its wall |
| Falls | A drop of 4 or more has no rail, ladders aside, including ladder tops and tower crowns |
| Water | Water touches air, or a waterloggable block touches water |
| In the way | A lone post, a low ceiling over a step, a doorway under LAND-016's width, or no room to stand |
| Floating | A block, plant, banner or lantern hangs on nothing |
| Ground | A column inside the outline has no block and no air |
| Edges | `clear` is not set, terrain stands against the walls, or the border is not level (LAND-002) |
| Light | A monster can spawn indoors, including sealed space above a ceiling |
| Chests | A container has no loot, or cannot open |
| Blocks | A block name or state is not valid for the pinned game version |
| Empty | A recess, corner or large floor has nothing in it |
| Banners | A wall banner is saved without a direction |
| Plants | A plant stands on a block that is not soil |

**LAND-018 — Check again and say what was checked (MUST).**
- Run every check again after any change.
- Run a new check on approved places too.
- Never change blocks only to pass a check. Judge the change by how it looks.
- Say which checks ran, over which area, and which were done by eye (TEST-005).

**LAND-019 — Proof is in the game (MUST).**
- File checks and pictures are not a game test. Say which is which (PACK-013).
- "Reachable" does not mean "works". Do not report it as such.
- Walk the place in game before calling it finished.

**LAND-020 — Read back every block (MUST).**
- Compare every position of the place with the design, including the air.
- Loot chests replacing chests, biome snow, ice, trees and grass, and doors closed by residents are expected.
- Anything else is a fault until explained.

**LAND-021 — Test worlds (MUST).**
- Ask before starting, restarting or closing a game, server or world (PACK-012). Stop only programs you started.
- Building files are read when a world opens, so test a change in a new world or with live block commands.
- Keep earlier test worlds.
- Players have `mobGriefing` on. Turn it off in a test world only after asking, and check walls after time with it on.

## Template and generation behaviour

**LAND-022 — Save the template to survive placement (MUST).**

| Behaviour | Do |
| --- | --- |
| A stair or slab beside its own water is soaked, and floods | Rim pools with whole blocks |
| World generation puts trees and snow on open grass | Pave; a tree can hide the focal point |
| Columns a template says nothing about keep the world's ground | List air in every column |
| Fence, wall and pane connections stay as saved | Recompute them after the last edit, then read them back |
| Entities in a template, such as item frames and displays, are placed with it | Check their positions in game |
| A frame saved with a template position logs "invalid position" and still lands right | Check the frame, not the log |
| Loot chests turn with the building | Set positions in the template's own frame |
| Water freezes in a cold biome | Light the pool |
| A door half placed live copies the other half | Set both to air, then place lower, then upper |

**LAND-023 — Steadings and world generation settings (MUST).**

| Behaviour | Do |
| --- | --- |
| A later `step`, such as `top_layer_modification`, slices trees flat and leaves floating logs | Keep the step; stop trees with the ground |
| Ore and other terrain features can replace stone in a built place | Read back and restore |
| Mushoku Tensei refuses a `surface_structures` place near a rarer structure | Set `"step": "strongholds"` |
| `/steadings check` cannot see that rule | Confirm with `/locate` |
| Spacing above 24 can push a place thousands of blocks farther | Use 16 or 24 |
| `clear.sides` leaves a slope that climbs 2 blocks for each block out | Put a margin of ground and air in the template |
