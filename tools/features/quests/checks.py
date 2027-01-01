"""The ways a quest can be completed, as the chapter tables name them."""

from packwright.integrations.equivalent_access import conditions

MOD = 'mushoku_tensei:'
STORIES = 'neoforge:attachments."equivalent_access:stories_owned".'
GUILD = 'neoforge:attachments."mushoku_tensei:guild".'

# A check is a tuple whose first word says how it is read: item, kill, place, biome, stat, or saved data.
Check = tuple[object, ...]


def item(name: str, count: int = 1) -> Check:
    """Have the item."""
    return ('item', name if ':' in name else MOD + name, count)


def kill(name: str, count: int = 1) -> Check:
    """Kill the creature."""
    return ('kill', name if ':' in name else MOD + name, count)


def place(name: str) -> Check:
    """Stand in the structure."""
    return ('place', name if ':' in name else 'steadings:' + name)


def biome(name: str) -> Check:
    """Stand in the biome."""
    return ('biome', name if ':' in name else MOD + name)


def stat(name: str, value: int = 1) -> Check:
    """A number Minecraft counts."""
    return ('stat', name, value)


def saved(*wanted: dict[str, object]) -> Check:
    """Conditions on the player's saved data, which Equivalent Access watches."""
    return ('saved', *wanted)


def spells(names: list[str], count: int = 1) -> Check:
    """Know this many of these spells."""
    return saved(conditions.knows('spells', [MOD + name for name in names], count))


def skill(*names: str) -> Check:
    """Have one of these skills."""
    return saved(conditions.knows('skills', [MOD + name for name in names]))


def technique(name: str) -> Check:
    """Know the sword technique."""
    return saved(conditions.knows('sword_techniques', [MOD + name]))


def practice(school: str, points: int) -> Check:
    """Have practised a school of magic this much."""
    return saved(conditions.at_least(school + '_proficiency', points, school.title() + ' practice'))


def story(name: str) -> Check:
    """Own the story."""
    return saved(conditions.at_least('story_' + name, 1, 'Story'))


def guild(field: str, minimum: int, label: str) -> Check:
    """Stand this high in the Adventurers' Guild."""
    return saved(conditions.at_least('guild_' + field, minimum, label))


def money(coins: int) -> Check:
    """Have this much money at once. Not `earned`: the mod counts only story income there, never a sale."""
    return ('coins', coins)


def stories(count: int) -> Check:
    """Own this many stories."""
    return ('stories', count)
