from ..dsl import Book
from ..model import Chapter, Check, Item, Kill, Structure, Give, Voucher, Deed, Sigil, Compass


class SwordsmanChapter(Chapter):
    key = 'path_of_the_swordsman'
    title = 'Path of the Swordsman'
    icon = 'mushoku_tensei:forged_sword'
    shape = 'diamond'
    accent = (190, 90, 80)
    group = 'mineshoku'

    def quests(self):
        b = Book()
        b.add('touki', 'Battle Aura', 'mushoku_tensei:might_ring', 0, 0, desc=[
            'Battle Aura (Touki) is a swordsman\'s magic. Toggle it with "{key.mushoku_tensei.toggle_touki}" and change its intensity with "{key.mushoku_tensei.cycle_touki_intensity}".',
            'It strengthens your body and raises your Touki rank. Keep it on while you fight.',
            'Tick the box when you have turned it on.'], rewards=[Voucher(250)], subtitle='Begin')
        b.add('guard', 'Dodge and Guard', 'minecraft:shield', 1, 0, ['touki'], desc=[
            'Dodge with "{key.mushoku_tensei.dodge}". Use "{key.mushoku_tensei.guard}" to guard, and tap it just before a hit lands to parry.',
            'Timing beats armour. Practise on something that cannot hurt you much.',
            'Tick the box once you have parried a hit.'], rewards=[Voucher(500)])
        b.add('teacher', 'Find a Teacher', 'minecraft:book', 4, 0, ['touki'], desc=[
            'Sword styles are taught by teachers, not bought: a teacher wants your Battle Aura awakened, a sword in your hand, and a payment of gold or iron ingots.',
            'After each lesson they make you rest for a while. Each lesson raises your proficiency in their style, up to a point, and the forms they can show you depend on your Touki rank.',
            'Tick the box after your first lesson. Your Bestiary and the Adventurers\' Guild will tell you where to look.'], rewards=[Voucher(1_000)])
        b.add('sword', 'A Forged Sword', 'mushoku_tensei:forged_sword', 2, 0, ['guard'],
              tasks=[Item('mushoku_tensei:forged_sword', 1)], desc=[
                  'A sword made at a forge is better than anything off a shelf. The Forge chapter shows how.',
                  'Hold one in your inventory to complete this quest.'], rewards=[Voucher(1_000)])
        b.add('technique', 'Sword Technique', 'minecraft:iron_sword', 3, 0, ['guard'], desc=[
            'Use a sword technique with "{key.mushoku_tensei.use_technique}" and cycle between them with "{key.mushoku_tensei.cycle_technique}". Each needs a Touki rank.',
            'Tick the box once you have performed one.'], rewards=[Voucher(1_000)])
        b.add('goblin_village', 'Goblin Village', 'minecraft:zombie_head', 0, 1, ['sword'],
              tasks=[Kill('mushoku_tensei:goblin', 10)], desc=[
                  'A swordsman earns his rank by fighting. Defeat ten goblins.',
                  'Goblin villages are real places in this world: use the compass below if you have not found one yet.'],
              rewards=[Voucher(1_000), Compass('mushoku_tensei:goblin_village')])
        b.add('village', 'Visit a Goblin Village', 'minecraft:compass', 1, 1, ['goblin_village'],
              tasks=[Structure('mushoku_tensei:goblin_village')], desc=[
                  'Use the compass to find a goblin village and walk in. Take care: they are numerous.'], rewards=[Voucher(1_000)])
        b.add('boars', 'Boar Hunt', 'minecraft:porkchop', 2, 1, ['sword'],
              tasks=[Kill('mushoku_tensei:terminate_boar', 1)], desc=[
                  'Terminate boars are fast, heavy and angry. Learn to dodge their charge.',
                  'Identify one in your journal to see its rank first.'], rewards=[Voucher(2_500), Sigil('mushoku_tensei:terminate_boar')])
        b.add('wolves', 'Wolves at the Door', 'minecraft:bone', 3, 1, ['boars'],
              tasks=[Kill('mushoku_tensei:acid_wolf', 3)], desc=[
                  'Acid wolves come in packs. Fight with your back to a wall, and keep your aura up.'],
              rewards=[Voucher(2_500), Sigil('mushoku_tensei:acid_wolf')])
        b.add('bracer', 'God-Style Bracer', 'mushoku_tensei:sword_god_bracer', 0, 2, ['technique'],
              tasks=[Item('mushoku_tensei:sword_god_bracer', 1, crafted=True)], desc=[
                  'Each of the three god styles has a bracer: Sword God, Water God and North God.',
                  'It is built around a greater magic stone, a rare drop valued at 400,000 EMC. Craft one when you have hunted it.'],
              rewards=[Voucher(50_000)])
        b.add('katana', 'Crimson Katana', 'mushoku_tensei:crimson_katana', 1, 2, ['bracer'],
              tasks=[Item('mushoku_tensei:crimson_katana', 1, crafted=True)], desc=[
                  'A blade of Shirone style. Elegant, deadly, and not cheap to make.'], rewards=[Voucher(100_000)])
        b.add('executioner', 'The Executioner', 'mushoku_tensei:executioner_hood', 2, 2, ['wolves'],
              tasks=[Kill('mushoku_tensei:executioner', 1)], desc=[
                  'A heavily armoured foe, and the source of the executioner armour set (worth about 300,000 EMC a piece).',
                  'Use the sigil if you cannot find one. It spawns one next to you, once.'],
              rewards=[Voucher(25_000)])
        b.add('demon_axe', 'Demon Lord Axe', 'mushoku_tensei:demon_lord_axe', 3, 2, ['executioner'],
              tasks=[Item('mushoku_tensei:demon_lord_axe', 1, crafted=True)], desc=[
                  'A weapon from a Behemoth\'s core. It costs about six million EMC in materials, so it is a trophy more than a purchase.'],
              rewards=[Voucher(1_000_000)], subtitle='Capstone')
        return b.quests
