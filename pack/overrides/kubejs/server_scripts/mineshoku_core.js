// Mineshoku: Equivalent Reincarnation - first-join kit.
// The pack deliberately does NOT change gamerules, difficulty or hunger: it plays by vanilla rules.
// The kit is guarded by a persistent KubeJS stage so it is granted exactly once per player.

const KIT_STAGE = 'mineshoku_starter_kit_v1';

PlayerEvents.loggedIn(event => {
  const p = event.player;
  if (p.stages.has(KIT_STAGE)) return;
  p.stages.add(KIT_STAGE); // mark first so a failure below can never duplicate the kit

  p.give(Item.of('ftbquests:book', 1));
  p.tell(Text.gold('[Mineshoku] ').append(Text.white('Welcome, reincarnated one. Open the quest book (First Steps) to begin.')));
  console.info(`[Mineshoku] starter kit granted to ${p.username}`);
});
