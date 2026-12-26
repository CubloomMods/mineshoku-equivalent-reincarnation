# Ratchets: today's counts. A change that adds one must raise the number here on purpose (and say why in the commit).
MAX_POSSESSION_TASKS = {
    'equivalent_exchange': 4,
    'emc_empire': 1,
    'path_of_the_mage': 2,
    'path_of_the_swordsman': 0,
    'forge': 1,
    'relics': 13,
    'comfortable_life': 1,
    'adventurer': 2,
    'transcendence': 1,
}


# path_of_the_mage 0: every step of the magic path is detected from the player's saved data.
MAX_CHECKBOX_QUESTS = {
    'welcome_guide': 12,
    'tutorial': 8,
    'equivalent_exchange': 1,
    'path_of_the_mage': 0,
    'path_of_the_swordsman': 1,
    'labyrinths': 2,
    'comfortable_life': 1,
    'exploration': 1,
    'transcendence': 1,
}


INFORMATIONAL_CHAPTERS = {'welcome_guide'}  # a guide: ticking is the point


VANILLA_CRAFTABLE = {
    'minecraft:beacon',
    'minecraft:book',
    'minecraft:furnace',
    'minecraft:oak_door',
    'minecraft:stone_sword',
}  # recipes live in the game, not in mod jars


def has_cycle(quests: list) -> object:
    """Whether quests depend on each other in a circle."""
    deps = {q.key: q.deps for q in quests}
    state = {}

    def visit(key: str) -> bool:
        """Follows the dependencies of one quest, looking for a way back to it."""
        if state.get(key) == 'done':
            return False
        if state.get(key) == 'open':
            return True
        state[key] = 'open'
        if any(visit(d) for d in deps.get(key, [])):
            return True
        state[key] = 'done'
        return False

    return any(visit(k) for k in deps)
