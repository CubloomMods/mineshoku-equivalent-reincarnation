# Playtest scenarios (native progression)

What the scripted runs could not do: they loaded the quest book and the add-on on a server and a real client, fired the Mage and Swordsman
detections by command, and placed and located the Training Hall (since replaced by the sword school). Everything below needs a person in a fresh world. Tick, and write down
what surprised you. Run `python -m tools.features.economy.simulate` for the pacing the numbers below are checked against.

## Library and Study (Equivalent Access shop)
- [ ] Codex > Library: a spell row is locked until the school's proficiency and Knowledge reach the rank's thresholds (Elementary 10/0, Intermediate 40/25,
      Advanced 120/100, Saint 300/250, King 600/500, Emperor 1200/1000, God 2500/2000), and the lock text names what is missing.
- [ ] A Study row sells the Knowledge still missing for a rank: the price shrinks as Knowledge grows, and a second purchase cannot overspend.
- [ ] Buying a spell teaches it at once; the purchase is refused (not charged) if a threshold was lost in between (the server re-checks).
- [ ] The manaless origin sees the chapters and a note, and cannot buy.
- [ ] Races limited to Intermediate or Advanced get only a note; nothing blocks the purchase (race caps are not enforced).

## Detection in the real game
- [ ] Mage chapter: quests complete by themselves when Knowledge, proficiency and spells reach their numbers; none needs a checkbox.
- [ ] Swordsman chapter: Conditioning, Discipline, the Trial, the aura, styles and techniques complete when they happen, not before.
      A quest completed by command can show as done while its prerequisites are open (FTB Quests behaviour).
- [ ] Time how long Conditioning (50) and Discipline (100) take with real play.

## Training
- [ ] A sigil stacks to 64 in one slot, and right-clicking a block summons the creature on that block (like a spawn egg); aimed at the air it does nothing and the sigil is kept.
- [ ] Codex > Training: a sigil row stays locked ("Unlocked by defeating Goblin once") until you have defeated that creature, also with a spell. Then it can be bought as often as you like.
- [ ] A summoned creature drops its normal loot table, but a stone, dragon bone or scale only a fifth as often as a wild one (a goblin: a lesser stone one time in ten). Count over 30 goblin summons: about 3 stones.
- [ ] Does the price feel fair? Sigils cost 70% of the expected drops at the summon's reduced rate. Buying one should win a little EMC on average if you win the fight, and a lot now and then; only the dragon scale counts are assumed (`SCALES_PER_KILL`), so count what a few dragons really drop.
- [ ] The Places tab sells a replacement compass for every place the book has handed one out for (1,000 early, 5,000 middle, 25,000 dangerous), with names that fit; the Codex tabs fit the window (icons only, names on hover).
- [ ] Detected quest tasks show a bar ("12 / 50"): Conditioning while you fight, Discipline on the dummy, Knowledge and Proficiency while you study and cast, EMC held, generators, income. A goal that is not a count (win the Trial, turn the aura on) shows 0 / 1. Does the bar move within about 5 seconds, and does the quest still complete by itself at the end?
- [ ] The rank quests (Advanced and up) show only the proficiency bar; check that this is not confusing.
- [ ] Create a NEW world: no "experimental settings" warning, and its `level.dat` has `confirmedExperimentalSettings` = 0 (Steadings builds the landmarks from the pack's config files, not from a data pack).
- [ ] The Sword God dojo generates in Fittoa and Asura meadows and woods, `The Sword God Dojo` quest completes inside it, its compass leads there, and Ghislaine stands in it (right-click her with a sword in hand once your aura is awake; she wants iron or gold ingots).
- [ ] No quest hands out a Summoning Sigil, and the first spell comes with a basic mage staff.
- [ ] Every detected quest shows its own goal and icon instead of "Custom".

## Rewards and pacing
- [ ] The first quest pays the Study stipend; the first Elementary spell can be bought at once, in any school.
- [ ] Note EMC per hour at hours 1, 3, 10 and 20. The simulator's target is the top of the tree within about 40 online hours
      (specialist about 20 h, generalist about 35 h).

## Not covered by anything
- Multiplayer, FTB Teams, existing saves, dedicated-server install, performance, CurseForge import, GitHub CI (the add-on commit must be pushed first).
