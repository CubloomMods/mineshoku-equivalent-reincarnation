from ..dsl import Book
from ..model import Chapter, Check, Item, Interact, Kill, Give, Voucher, Deed, Sigil, Scroll, Tome, Treatise


class MageChapter(Chapter):
    key = 'path_of_the_mage'
    title = 'Path of the Mage'
    icon = 'mushoku_tensei:mage_staff'
    shape = 'circle'
    accent = (138, 108, 216)
    group = 'mineshoku'

    def quests(self):
        b = Book()
        b.add('first_spell', 'Your First Spell', 'mushoku_tensei:mage_hat', 0, 0, desc=[
            'Open your player information screen (K), choose a spell, then hold R to charge it and release to cast.',
            'Magic costs mana and takes a chant. Chantless casting comes with practice and is far stronger.',
            'Your first Spell Tome is the reward for this quest: right-click it to learn Water Ball. It needs 10 Water knowledge, so study the Treatise that comes with it first.',
            'Tick the box when you have cast your first spell.'], rewards=[Tome('mushoku_tensei:water_ball'), Treatise('water', 1)], subtitle='Begin')
        b.add('library', 'The Library', 'mushoku_tensei:spell_tome', 1, 0, ['first_spell'],
              tasks=[Item('mushoku_tensei:treatise', 1)], desc=[
                  'Open your Codex (apostrophe) and click the Library tab. Every spell tome and treatise is for sale there, by school, priced in EMC.',
                  'Treatises raise your Knowledge of a school; a tome teaches one spell, but only if you have enough Knowledge of its school: 10 for Elementary, 40 Intermediate, 100 Advanced, 300 Saint.',
                  'Higher ranks unlock as your income grows. Hold any treatise to complete this quest.'],
              rewards=[Voucher(1_000)])
        b.add('staff', 'A Proper Staff', 'mushoku_tensei:mage_staff', 2, 0, ['library'],
              tasks=[Item('mushoku_tensei:mage_staff', 1, crafted=True)], desc=[
                  'A staff focuses your mana. Crafting one is the first step to casting properly.'], rewards=[Voucher(500)])
        b.add('goblins', 'Target Practice', 'minecraft:bow', 3, 0, ['staff'],
              tasks=[Kill('mushoku_tensei:goblin', 3)], desc=[
                  'Goblins are weak and numerous: the traditional first opponent. Defeat three with spells.',
                  'Identify them with your journal to learn what they are weak against.'], rewards=[Voucher(500)])
        b.add('robes', 'Dress the Part', 'mushoku_tensei:mage_robe', 4, 0, ['staff'],
              tasks=[Item('mushoku_tensei:mage_robe', 1)], desc=[
                  'Mage robes protect your body and your mana. Craft them or earn them on the way.'], rewards=[Voucher(500)])
        b.add('ink', 'Circle Ink', 'mushoku_tensei:circle_ink', 0, 1, ['staff'],
              tasks=[Item('mushoku_tensei:circle_ink', 4, crafted=True)], desc=[
                  'Magic circles are drawn with ink. Many circles, many scrolls, much ink.'], rewards=[Voucher(500)])
        b.add('healing_scroll', 'A Healing Circle', 'mushoku_tensei:healing_circle_scroll', 1, 1, ['ink'],
              tasks=[Item('mushoku_tensei:healing_circle_scroll', 1, crafted=True)], desc=[
                  'A circle scroll holds a spell on paper so even non-casters can use it. It needs a lesser magic stone: a rare drop, so expect a hunt.',
                  'Use the Surveyor\'s Compass if you need help finding a place to hunt.'], rewards=[Voucher(1_000)])
        b.add('desk', 'Research Desk', 'mushoku_tensei:research_desk', 2, 1, ['ink'],
              tasks=[Item('mushoku_tensei:research_desk', 1, crafted=True), Interact('mushoku_tensei:research_desk')], desc=[
                  'Study here to advance your magic. Research is how a mage grows beyond reading tomes.'], rewards=[Voucher(1_000)])
        b.add('inscribe', 'Inscription Table', 'mushoku_tensei:inscription_table', 3, 1, ['desk'],
              tasks=[Item('mushoku_tensei:inscription_table', 1, crafted=True), Interact('mushoku_tensei:inscription_table')], desc=[
                  'Inscribe circles onto scrolls and plates. This is the workshop of a circle mage.'], rewards=[Voucher(1_000)])
        b.add('intermediate', 'Intermediate Rank', 'minecraft:experience_bottle', 0, 2, ['goblins'], desc=[
            'Reach Intermediate rank in any school of magic. Ranks gate stronger spells, and the message tells you when you have earned one.',
            'Tick the box once you have reached it.'], rewards=[Voucher(2_500)])
        b.add('reservoir', 'Mana Reservoir', 'mushoku_tensei:mana_reservoir', 1, 2, ['desk'],
              tasks=[Item('mushoku_tensei:mana_reservoir', 1, crafted=True)], desc=[
                  'A reservoir stores mana in the world for altars and machines, so a single mage does not have to pay for everything.'],
              rewards=[Voucher(2_500)])
        b.add('altar', 'Infusion Altar', 'mushoku_tensei:infusion_altar', 2, 2, ['reservoir'],
              tasks=[Item('mushoku_tensei:infusion_altar', 1, crafted=True), Item('mushoku_tensei:infusion_pedestal', 4, crafted=True),
                     Interact('mushoku_tensei:infusion_altar')], desc=[
                  'Place an altar surrounded by pedestals, put materials on them and the altar infuses them using nearby mana.',
                  'It needs you to know the circle, and enough mana in your reservoirs.'], rewards=[Voucher(5_000)])
        b.add('loom', "Tailor's Loom", 'mushoku_tensei:tailors_loom', 3, 2, ['inscribe'],
              tasks=[Item('mushoku_tensei:tailors_loom', 1, crafted=True), Interact('mushoku_tensei:tailors_loom')], desc=[
                  'Cloth for robes and cloaks. Mage gear starts with silk and a loom.'], rewards=[Voucher(2_500)])
        b.add('tome', 'A Spell Tome', 'mushoku_tensei:spell_tome', 0, 3, ['intermediate'],
              tasks=[Item('mushoku_tensei:spell_tome', 1)], desc=[
                  'Spell tomes cannot be crafted, burned or transmuted. They turn up in dungeon chests, and librarian villagers sell them for emeralds.',
                  'Dungeons, labyrinths and bosses are where to look. The compass in the Labyrinths chapter will take you there.'],
              rewards=[Voucher(100_000)], subtitle='Rare')
        b.add('advanced', 'Advanced Rank', 'minecraft:enchanted_book', 1, 3, ['intermediate'], desc=[
            'Advanced spells reshape the battlefield: walls of earth, storms, healing that reaches several people.',
            'Reach Advanced rank in any school and tick the box.'], rewards=[Voucher(25_000)])
        b.add('sage', 'Sage Staff', 'mushoku_tensei:sage_staff', 2, 3, ['altar'],
              tasks=[Item('mushoku_tensei:sage_staff', 1, crafted=True)], desc=[
                  'A staff for a master. It needs a mana crystal, which is a rare drop worth a million EMC.',
                  'Crafting it yourself proves you hunted the crystal.'], rewards=[Voucher(250_000)])
        b.add('archmage', 'Archmage Staff', 'mushoku_tensei:archmage_staff', 3, 3, ['sage', 'advanced'],
              tasks=[Item('mushoku_tensei:archmage_staff', 1, crafted=True)], desc=[
                  'The staff of an archmage. It wants a greater magic stone and rare materials from the deep Overworld.',
                  'The road is long. The reward is power.'], rewards=[Voucher(1_000_000), Deed('tower')], subtitle='Capstone')
        return b.quests
