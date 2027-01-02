// Quest rewards that are not items, claimed from the quest book.
// Mana, practice and Knowledge are saved by Mineshoku itself. Attribute bonuses are lost on death, so their totals
// are kept on the server and put back.

const Magic = Java.loadClass('com.finndoesminecraft.mushokutensei.magic.PlayerMagicData')
const School = Java.loadClass('com.finndoesminecraft.mushokutensei.magic.MagicSchool')
const Sword = Java.loadClass('com.finndoesminecraft.mushokutensei.sword.PlayerSwordData')
const Style = Java.loadClass('com.finndoesminecraft.mushokutensei.sword.SwordStyle')
const AttributeModifier = Java.loadClass('net.minecraft.world.entity.ai.attributes.AttributeModifier')
const Operation = Java.loadClass('net.minecraft.world.entity.ai.attributes.AttributeModifier$Operation')
const Location = Java.loadClass('net.minecraft.resources.ResourceLocation')

const ATTRIBUTES = ['strength', 'dexterity', 'cast_speed', 'magic_resistance', 'dodge_chance']

// The player's saved totals, one number for each attribute.
const totals = (player) => {
  const data = player.server.persistentData
  if (!data.contains('mineshoku_boosts')) data.put('mineshoku_boosts', {})
  const all = data.getCompound('mineshoku_boosts')
  const id = player.stringUuid
  if (!all.contains(id)) all.put(id, {})
  return all.getCompound(id)
}

const applyAttribute = (player, name, total) => {
  const instance = player.getAttribute('mushoku_tensei:' + name)
  if (instance == null) return
  const id = Location.parse('mineshoku_er:quest_' + name)
  instance.removeModifier(id)
  instance.addPermanentModifier(new AttributeModifier(id, total, Operation.ADD_VALUE))
}

const reapply = (player) => {
  const saved = totals(player)
  ATTRIBUTES.forEach((name) => {
    if (saved.contains(name)) applyAttribute(player, name, saved.getDouble(name))
  })
}

// Returns false for a kind it does not know.
const boost = (player, kind, amount) => {
  if (ATTRIBUTES.indexOf(kind) >= 0) {
    const saved = totals(player)
    saved.putDouble(kind, saved.getDouble(kind) + amount)
    applyAttribute(player, kind, saved.getDouble(kind))
    return true
  }
  if (kind === 'mana') {
    Magic.setMaxMana(player, Magic.maxMana(player) + amount)
    return true
  }
  if (kind === 'regen') {
    Magic.setRegenPerSecond(player, Magic.regenPerSecond(player) + amount)
    return true
  }
  const parts = kind.split('.')
  const group = parts[0]
  const name = String(parts[1]).toUpperCase()
  if (group === 'practice') Magic.addProficiency(player, School.valueOf(name), amount)
  else if (group === 'knowledge') Magic.addKnowledge(player, School.valueOf(name), amount)
  else if (group === 'style') Sword.addProficiency(player, Style.valueOf(name), amount)
  else return false
  return true
}

// A boost reward carries its kind and amount in a tag: `mineshoku_boost:mana:30`.
FTBQuestsEvents.customReward((event) => {
  event.reward.tags.forEach((tag) => {
    const parts = String(tag).split(':')
    if (parts[0] !== 'mineshoku_boost') return
    if (!boost(event.entity, parts[1], Number(parts[2]))) console.warn('Unknown quest boost: ' + tag)
  })
})

PlayerEvents.respawned((event) => reapply(event.player))
PlayerEvents.loggedIn((event) => reapply(event.player))
