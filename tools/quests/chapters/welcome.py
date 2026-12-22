from ..model import Chapter, Quest


class WelcomeChapter(Chapter):
    """Showcase: what this modpack is, what each part does, the rules and the controls. No gameplay required."""
    key = 'welcome_guide'
    title = 'Welcome'
    icon = 'mushoku_tensei:journal'
    shape = 'rsquare'
    accent = (232, 192, 96)
    group = ''

    def quests(self):
        return [
            Quest('premise', 'The Premise', 'mushoku_tensei:journal', 0, 0, desc=[
                'You died, and woke up in a world of swords and sorcery. This pack blends two ideas.',
                'Mineshoku (a Mushoku Tensei RPG) gives you races and soul origins, around 80 spells across magic schools, Battle Aura, forging, ranked labyrinths, dragons and bosses.',
                'ProjectE gives you Equivalent Exchange: everything has an EMC value, and what you learn you can create again. Together they let you grow as a mage, a swordsman and an empire builder.',
                'Nothing here is mandatory in order. Pick the path that sounds fun.'], subtitle='Start here'),
            Quest('magic_sword', 'Magic and Sword', 'mushoku_tensei:mage_hat', 3, 0, ['premise'], desc=[
                'Magic: spells have ranks (Elementary up to God) and cost mana. You chant, then cast; learn more from Spell Tomes, scrolls and teachers.',
                'Sword: Battle Aura (Touki) strengthens your body, and sword techniques, dodging and parrying reward good timing.',
                'The Adventurers\' Guild gives ranked requests from F to S. Labyrinths are graded E to S. The Bestiary records every creature you identify.',
                'Open your player information screen to see stats, spells and skills (the "{key.mushoku_tensei.open_player_info}" key; see Options > Controls).']),
            Quest('exchange', 'Equivalent Exchange', 'projecte:philosophers_stone', 6, 0, ['premise'], desc=[
                'EMC is a personal currency. It is stored on YOU, not on a table, and it never drops when you die.',
                'Drop an item into your Transmutation interface to learn it and gain its EMC. Anything you have learned can be created again for its EMC price.',
                'Ores and raw materials have no EMC on purpose: smelt them first. Drops from bosses and dungeons are worth a fortune but cannot be crafted.',
                'You also earn EMC passively. Buy virtual generators in your Codex, on the Estate tab (nothing is placed in the world) to grow your income, and milestones teach you new knowledge as your account grows.']),
            Quest('estate', 'Your Estate', 'equivalent_access:generator_deed', 9, 0, ['exchange'], desc=[
                'Besides adventuring, you run a small estate: a workshop, a farmstead, a smithy, up to a guild hall and a vault in the labyrinths.',
                'They exist only in your Codex, on the Estate tab, and earn EMC every minute while you explore. Buy more as you grow, and watch the quests in The Estate chapter reward you.']),
            Quest('gear', 'Gear and Craft', 'sophisticatedbackpacks:backpack', 0, 3, ['premise'], desc=[
                'Sophisticated Backpacks and Sophisticated Storage keep your haul tidy: upgrade a backpack as you travel and link chests with a controller at home.',
                'Mineshoku has its own forge, smeltery and enchanting-style workshops. The Forge chapter walks you through them.']),
            Quest('world', 'The World', 'waystones:waystone', 3, 3, ['magic_sword'], desc=[
                'Dungeons and mineshafts from YUNG\'s, many village styles from Towns and Towers, and Mineshoku\'s own labyrinths and dragon lairs wait to be explored.',
                'Waystones let you travel between places you have visited. Lootr gives every player their own copy of dungeon loot.',
                'Lost? A Surveyor\'s Compass finds the nearest structure of one kind. Using it costs a little EMC.']),
            Quest('comfort', 'Quality of Life', 'minecraft:compass', 6, 3, ['exchange'], desc=[
                'JEI shows recipes and uses. Jade tells you what you are looking at. AppleSkin shows food values. Mouse Tweaks speeds up inventory work.',
                'Xaero\'s Minimap and World Map and FTB Chunks help you navigate and protect your base. FTB Chunks opens its map with the "{key.ftbchunks.map}" key.']),
            Quest('look', 'Look and Feel', 'minecraft:glass', 9, 3, ['estate'], desc=[
                'Sodium, Iris, ImmediatelyFast, Entity Culling, FerriteCore and ModernFix keep the game fast. Ambient Sounds and Sound Physics add atmosphere.',
                'No shader pack is bundled. Install any Iris-compatible pack if you want one.']),
            Quest('rules', 'Vanilla Rules', 'minecraft:clock', 0, 6, ['gear'], desc=[
                'This pack changes none of Minecraft\'s rules. Difficulty, hunger, sleeping, phantoms and what happens when you die all work exactly as in vanilla.',
                'Want it easier or harder? Change the difficulty or the game rules yourself, for example /gamerule keepInventory true, or in the world creation options.',
                'The challenge here is building and scaling your EMC economy.']),
            Quest('controls', 'Controls Cheat Sheet', 'minecraft:lever', 3, 6, ['world'], desc=[
                'Open the Codex (Transmutation, Estate): the "{key.equivalent_access.open_codex}" key. Player information: "{key.mushoku_tensei.open_player_info}". Cast: "{key.mushoku_tensei.cast_spell}". Spell wheel: "{key.mushoku_tensei.cycle_spell}".',
                'Battle Aura: "{key.mushoku_tensei.toggle_touki}" and "{key.mushoku_tensei.cycle_touki_intensity}". Sword technique: "{key.mushoku_tensei.use_technique}" and "{key.mushoku_tensei.cycle_technique}". Dodge: "{key.mushoku_tensei.dodge}". Guard: "{key.mushoku_tensei.guard}". Lock on: "{key.mushoku_tensei.lock_on}".',
                'FTB Chunks map: "{key.ftbchunks.map}". The quest book has no default key: use the button at the top left of your inventory, or the book item.',
                'The names above are the names in Options > Controls, where every key can be changed.']),
            Quest('book', 'How This Book Works', 'ftbquests:book', 6, 6, ['comfort'], desc=[
                'Chapters are grouped by theme. Quests with a checkmark ask you to tick them. Others complete by doing something, like crafting an item, defeating a mob or reaching an amount of EMC.',
                'Rewards are real items: EMC Vouchers (bronze up to diamond), Knowledge Scrolls, Generator Deeds, compasses and one-time Summoning Sigils. Right-click to use them.',
                'Click the chapter list at the left to switch chapters, and press the pin icon on a quest to track it on screen.']),
            Quest('help', 'Where to Get Help', 'minecraft:writable_book', 9, 6, ['look'], desc=[
                'Stuck? The Adventurers\' Guild explains requests, JEI shows how to craft anything, and every chapter explains where to go next.',
                'This is a beta: please report anything odd. Have fun, and welcome to your second life.']),
        ]
