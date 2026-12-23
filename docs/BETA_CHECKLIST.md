# Beta-testing checklist

Scenarios for the native magic and sword progression, Study, the Training shop and the Training Hall are in docs/PLAYTEST.md.

Tick in a fresh world with a name you have never used. Items marked (new) were changed after the last play session.

## First 10 minutes
- [ ] Import the ZIP into the CurseForge app and launch (watch for a missing-mod popup).
- [ ] Choose soul and race. The kit is the Quest Book only. EMC starts near 0.
- [ ] Open the quest book (First Steps). The first quests give a backpack and small vouchers; claim them.
- [ ] Press apostrophe: the Codex opens with Transmute, Estate and Library tabs.
- [ ] Quit, reload, relog: no second kit.

## The first spell (new)
- [ ] Path of the Mage, "Your First Spell": the reward is an EMC voucher worth 8,300. Right-click it.
- [ ] Library tab: pick **any** school's Elementary spell (not only Water). It is taught, EMC drops, the row reads Learned.
- [ ] The line above the hotbar says "You learned ..."; the raw "Learned spell: mushoku_tensei:..." chat line is hidden (new).

## Library and skill tree
- [ ] Locked rows show a short reason ("Water 25", "Know 2 Elem."); hovering shows the full sentence and the mana cost (new).
- [ ] Cast your spell for a couple of minutes. Water proficiency reaches 25 and Intermediate spells unlock (you also need 2 Elementary spells of that school).
- [ ] A melded spell (Bora Blast: Water + Wind) stays locked until both schools qualify.
- [ ] You cannot buy the same spell twice; a spell you learned some other way shows Learned.
- [ ] Rough pace: note how long each rank takes you.

## EMC
- [ ] Burn a diamond: learned, +8,192. Craft one back.
- [ ] **Cast Ice Blade and try to burn the blade: it must give nothing** (it was a 25M exploit; now has no EMC).
- [ ] Loops: nugget -> ingot -> nugget, glass -> glass panes, diorite + cobblestone -> andesite (known tiny gains, see KNOWN_ISSUES). Report any bigger one.
- [ ] Note your EMC per hour at the start, around hour 3, and in labyrinths: this calibrates the prices.
- [ ] Collector -> relay -> Klein Star: confirm it generates.

## Estate
- [ ] Buy a generator. EMC and income update live; the quest "Your First Generator" is claimable and not shown locked (new).
- [ ] Milestones at 2,500 / 25,000 / 250,000 EMC teach knowledge sets.

## Quests (new)
- [ ] Smelting completes only after you open a furnace; Treasure Hunter after opening a Lootr chest.
- [ ] Each Mineshoku craft station quest (hearth, anvil, casting table, pattern bench, assembly, smeltery, gem cutting, refinery, research desk,
      inscription table, infusion altar, loom) asks you to place and right-click it: does that complete it?
- [ ] No quest is claimable while shown locked.
- [ ] Dragons: the Rank D labyrinth gives a compass to a red dragon nest; "Where Dragons Sleep" completes on reaching one. "The Great Beasts" asks for a snow drake.

## World and Mineshoku
- [ ] Surveyor's compass finds structures; a lair gives a one-time sigil.
- [ ] Forging: hearth, anvil, casting, mithril. Sword teacher: where is one, and what payment?
- [ ] Structure mods with Mineshoku worldgen: any terrain cut-offs?

## Performance and play (3440x1440)
- [ ] FPS in a forest and a town, with and without a shader pack; memory at 8 GB.
- [ ] A short multiplayer session with two players and FTB Teams.
