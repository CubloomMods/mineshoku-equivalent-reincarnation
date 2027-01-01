"""A reward that is not an item: the pack's game script reads its tag and raises one of the player's numbers."""

from dataclasses import dataclass

from packwright.features.quests import model
from packwright.integrations.ftbquests.snbt import q, reward_snbt

from tools.features.quests.boost_art import file_name

# Every kind of boost, with the words the player sees.
WORDS = {
    'mana': 'Maximum mana',
    'regen': 'Mana a second',
    'strength': 'Strength',
    'dexterity': 'Dexterity',
    'cast_speed': 'Cast speed',
    'magic_resistance': 'Magic resistance',
    'dodge_chance': 'Dodge chance',
    'practice': 'practice',
    'knowledge': 'Knowledge',
    'style': 'sword practice',
}
# Where the pictures are, as the game names them.
ICONS = 'kubejs:textures/gui/quests/boost/'
# Kinds that are shares of one, shown as percentages.
SHARES = ('cast_speed', 'magic_resistance', 'dodge_chance')


@dataclass
class Boost(model.Reward):
    """`kind` is a name in `WORDS`; practice, knowledge and style also name what, as in `practice.water`."""

    # What the script raises, such as `mana` or `practice.water`.
    kind: str
    # How much it raises it by.
    amount: float

    def __post_init__(self) -> None:
        """Refuses a kind the game script does not know."""
        if self.kind.split('.')[0] not in WORDS:
            raise ValueError(f'the game script has no boost called {self.kind}')

    def title(self) -> str:
        """The words on the reward, such as `Water practice +20`."""
        group, _, name = self.kind.partition('.')
        words = WORDS[group]
        if name:
            words = f'{name.replace("_", " ").title()} {words}'
        if group in SHARES:
            return f'{words} +{self.amount * 100:g}%'
        return f'{words} +{self.amount:g}'

    def tag(self) -> str:
        """What the script reads from the reward: the kind and the amount."""
        return f'mineshoku_boost:{self.kind}:{self.amount:g}'


@reward_snbt.register
def _(reward: Boost, rid: str) -> str:
    """A boost in SNBT: a custom reward that shows only its words."""
    picture = '{id: "ftbquests:custom_icon", components: {"ftbquests:icon": %s}}' % q(ICONS + file_name(reward.kind))
    return '{id: "%s", type: "custom", title: %s, icon: %s, tags: [%s]}' % (
        rid,
        q(reward.title()),
        picture,
        q(reward.tag()),
    )
