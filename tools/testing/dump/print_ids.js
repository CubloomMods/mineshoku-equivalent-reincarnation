// Prints what the running mod set registers, one `PACKDUMP|<kind>|<json>` line each. Copied into the test server by dump_ids.py.
ServerEvents.loaded(event => {
  const BuiltIn = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
  const Registries = Java.loadClass('net.minecraft.core.registries.Registries')
  const Mod = Java.loadClass('com.finndoesminecraft.mushokutensei.registry.ModRegistries')
  const print = (kind, value) => console.info('PACKDUMP|' + kind + '|' + JSON.stringify(value))

  BuiltIn.ITEM.keySet().forEach(id => print('item', String(id)))
  BuiltIn.ENTITY_TYPE.keySet().forEach(id => print('entity', String(id)))
  BuiltIn.CUSTOM_STAT.keySet().forEach(id => print('stat', String(id)))
  event.server.registryAccess().registryOrThrow(Registries.STRUCTURE).keySet().forEach(id => print('structure', String(id)))

  Mod.SPELLS.keySet().forEach(id => {
    const spell = Mod.SPELLS.get(id)
    print('spell', {
      id: String(id),
      school: String(spell.school().getSerializedName()),
      rank: String(spell.rank().getSerializedName()),
      knowledge: Number(spell.requiredKnowledge()),
      mana: Number(spell.baseManaCost()),
      secondary: spell.secondarySchool() == null ? '' : String(spell.secondarySchool().getSerializedName())
    })
  })
  Mod.TECHNIQUES.keySet().forEach(id => {
    const technique = Mod.TECHNIQUES.get(id)
    print('technique', {
      id: String(id),
      style: String(technique.style().getSerializedName()),
      proficiency: Number(technique.requiredProficiency()),
      touki_rank: String(technique.minToukiRank().getSerializedName())
    })
  })
  print('done', true)
})
