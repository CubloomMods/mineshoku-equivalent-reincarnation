// A new player gets the quest book once.
const KIT_STAGE = 'mineshoku_starter_kit_v1'

PlayerEvents.loggedIn((event) => {
  const player = event.player
  if (player.stages.has(KIT_STAGE)) return
  player.stages.add(KIT_STAGE) // marked first, so a failure below can never give the book twice
  player.give(Item.of('ftbquests:book', 1))
  player.tell(Text.gold('[Mineshoku] ').append(Text.white("Open your quest book to begin. Press ' for the Codex.")))
})
