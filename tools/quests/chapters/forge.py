from ..dsl import Book
from ..model import Chapter, Check, Item, Interact, Give, Voucher, Deed


class ForgeChapter(Chapter):
    key = 'forge'
    title = 'The Forge'
    icon = 'mushoku_tensei:smithing_anvil'
    shape = 'gear'
    accent = (196, 120, 70)
    group = 'mineshoku'

    def quests(self):
        b = Book()
        b.add('hearth', 'The Smithing Hearth', 'mushoku_tensei:smithing_hearth', 0, 0,
              tasks=[Item('mushoku_tensei:smithing_hearth', 1, crafted=True), Interact('mushoku_tensei:smithing_hearth')], desc=[
                  'Mineshoku has its own forging craft: a hearth to heat metal, an anvil to shape it, tongs and a hammer to work it.',
                  'This chapter walks the whole chain, from a first ingot to a finished blade.'], rewards=[Voucher(250)], subtitle='Begin')
        b.add('tools', 'Hammer and Tongs', 'mushoku_tensei:smithing_hammer', 1, 0, ['hearth'],
              tasks=[Item('mushoku_tensei:smithing_hammer', 1, crafted=True), Item('mushoku_tensei:smithing_tongs', 1, crafted=True)], desc=[
                  'A smith is only as good as the tools in hand.'], rewards=[Voucher(250)])
        b.add('anvil', 'The Anvil', 'mushoku_tensei:smithing_anvil', 2, 0, ['tools'],
              tasks=[Item('mushoku_tensei:smithing_anvil', 1, crafted=True), Interact('mushoku_tensei:smithing_anvil')], desc=[
                  'The anvil is where metal is shaped into parts. Check the journal for how the hearth and anvil work together.'], rewards=[Voucher(500)])
        b.add('bellows', 'Bellows', 'mushoku_tensei:bellows', 3, 0, ['hearth'],
              tasks=[Item('mushoku_tensei:bellows', 1, crafted=True)], desc=[
                  'Bellows feed a fire. Look in your journal for what they do for the hearth.'], rewards=[Voucher(500)])
        b.add('steel', 'Steel', 'mushoku_tensei:steel_ingot', 0, 1, ['anvil'],
              tasks=[Item('mushoku_tensei:steel_ingot', 4, crafted=True)], desc=[
                  'Steel is the first alloy: stronger than iron, and the base for the better metals.'], rewards=[Voucher(1_000)])
        b.add('black_iron', 'Black Iron', 'mushoku_tensei:black_iron_ingot', 1, 1, ['steel'],
              tasks=[Item('mushoku_tensei:black_iron_ingot', 4, crafted=True)], desc=[
                  'A dark, tough alloy used by many Mineshoku weapons and armour.'], rewards=[Voucher(1_000)])
        b.add('mold', 'Casting', 'mushoku_tensei:casting_table', 2, 1, ['anvil'],
              tasks=[Item('mushoku_tensei:casting_table', 1, crafted=True), Item('mushoku_tensei:casting_basin', 1, crafted=True),
                     Interact('mushoku_tensei:casting_table')], desc=[
                  'Casting tables and basins shape molten metal into ingots and other forms.'], rewards=[Voucher(2_500)])
        b.add('pattern', 'Patterns', 'mushoku_tensei:pattern_bench', 3, 1, ['mold'],
              tasks=[Item('mushoku_tensei:pattern_bench', 1, crafted=True), Item('mushoku_tensei:blank_pattern', 1, crafted=True),
                     Interact('mushoku_tensei:pattern_bench')], desc=[
                  'Patterns tell a casting table what to make. The bench lets you carve your own.'], rewards=[Voucher(2_500)])
        b.add('assembly', 'Assembly Table', 'mushoku_tensei:assembly_table', 0, 2, ['black_iron'],
              tasks=[Item('mushoku_tensei:assembly_table', 1, crafted=True), Interact('mushoku_tensei:assembly_table')], desc=[
                  'Forged weapons are built from parts such as a blade, a guard and a grip. The assembly table puts them together.'], rewards=[Voucher(2_500)])
        b.add('forged', 'Your First Forged Sword', 'mushoku_tensei:forged_sword', 1, 2, ['assembly'],
              tasks=[Item('mushoku_tensei:forged_sword', 1)], desc=[
                  'A finished blade. Compare it to an iron sword and feel the difference.'], rewards=[Voucher(5_000)])
        b.add('smeltery', 'The Smeltery', 'mushoku_tensei:smeltery_controller', 2, 2, ['mold'],
              tasks=[Item('mushoku_tensei:smeltery_controller', 1, crafted=True), Item('mushoku_tensei:smeltery_tank', 4, crafted=True),
                     Interact('mushoku_tensei:smeltery_controller')], desc=[
                  'A multi-block furnace for large amounts of metal: a controller, tanks, windows and a drain.',
                  'Start small. It scales to anything you can afford.'], rewards=[Voucher(5_000)])
        b.add('mithril', 'Mithril', 'mushoku_tensei:mithril_ingot', 3, 2, ['smeltery'],
              tasks=[Item('mushoku_tensei:mithril_ingot', 4, crafted=True)], desc=[
                  'A rare, bright metal. Find the ore deep underground, smelt it, and you have the finest armour metal in the world.',
                  'Raw mithril has no EMC, so mining it is the only way.'], rewards=[Voucher(10_000)])
        b.add('gems', 'Gem Cutting', 'mushoku_tensei:gem_cutting_table', 0, 3, ['assembly'],
              tasks=[Item('mushoku_tensei:gem_cutting_table', 1, crafted=True), Interact('mushoku_tensei:gem_cutting_table')], desc=[
                  'Cut raw gems into jewels fit for rings and staffs.'], rewards=[Voucher(5_000)])
        b.add('refinery', 'Magic Stone Refinery', 'mushoku_tensei:magic_stone_refinery', 1, 3, ['gems'],
              tasks=[Item('mushoku_tensei:magic_stone_refinery', 1, crafted=True), Interact('mushoku_tensei:magic_stone_refinery')], desc=[
                  'Magic stones can be refined into finer grades. The refinery is how a mage turns a drop into a staff core.'],
              rewards=[Voucher(10_000)])
        b.add('magic_steel', 'Magic Steel', 'mushoku_tensei:magic_steel_ingot', 2, 3, ['mithril'],
              tasks=[Item('mushoku_tensei:magic_steel_ingot', 2, crafted=True)], desc=[
                  'Steel mixed with magic, valued at six thousand EMC an ingot. The top of the smith\'s craft.'],
              rewards=[Voucher(50_000)])
        b.add('masterwork', 'Masterwork', 'mushoku_tensei:mirror_blade', 3, 3, ['magic_steel', 'refinery'],
              tasks=[Item('mushoku_tensei:mirror_blade', 1, crafted=True)], desc=[
                  'A blade of magic steel with a high magic stone in its heart. It costs over three million EMC in materials.',
                  'Few ever hold one. You can.'], rewards=[Voucher(500_000), Deed('spring')], subtitle='Capstone')
        return b.quests
