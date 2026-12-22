"""What Mineshoku itself decides about magic, read from its code and data. The pack never changes these numbers; it builds on them.

Verified against mushoku_tensei-0.1.0-alpha-m195 (decompiled `Progression`, `SpellTomeItem`, `CastingManager`, `ModCommands`, `Race`, `OriginPerks`):
  - casting a spell needs the school's *proficiency* rank (proficiency thresholds below), and the spell must be known;
  - learning a spell from a tome needs the school's *Knowledge* (`learn_knowledge`, the same for every spell of a rank, both schools of a melded spell);
  - a Magic tab is visible when the player's *best* school reaches `tab_knowledge`. For three ranks that is more than learning needs, so a
    spell bought at the learning threshold could be hidden: the Library asks for the larger of the two in the spell's own school.
"""
from dataclasses import dataclass

MINESHOKU_FILE = 'mushoku_tensei-0.1.0-alpha-m195.jar'   # the build these numbers were read from; test_native_rules fails when the pin moves
MAGIC_ATTACHMENT = 'neoforge:attachments."mushoku_tensei:magic"'
ORIGIN_ATTACHMENT = 'neoforge:attachments."mushoku_tensei:origin"'
MANALESS_ORIGIN = 2        # `Origin.TRANSPORTED`: cannot cast or awaken


@dataclass(frozen=True)
class NativeRank:
    name: str
    proficiency: int        # school proficiency needed to cast a spell of this rank
    learn_knowledge: int    # school Knowledge needed to learn a spell of this rank
    tab_knowledge: int      # best-school Knowledge needed to open this rank's Magic tab

    @property
    def knowledge(self):
        """The Knowledge the Library asks for: enough to learn the spell and to see it in the Magic screen."""
        return max(self.learn_knowledge, self.tab_knowledge)


NATIVE_RANKS = (
    NativeRank('elementary', 0, 10, 0),
    NativeRank('intermediate', 25, 40, 40),
    NativeRank('advanced', 100, 100, 120),
    NativeRank('saint', 250, 300, 250),
    NativeRank('king', 500, 600, 600),
    NativeRank('emperor', 1_000, 1_000, 1_200),
    NativeRank('god', 2_000, 2_000, 2_500),
)

# Not modelled: four races cannot use a rank above their cap (Beastfolk Dedorudian and Adorudian and Demon Ogre above Intermediate, Demon
# Superd above Advanced; `Race.Traits.magicRankCap`). A shop `lacks` condition would read as "already owned", so the Library only says so.
RACE_CAP_NOTE = 'Some races cannot use ranks above Intermediate or Advanced.'


class MagicFacts:
    """Where Mineshoku keeps the numbers the shop and the quests read, as paths into the player's saved data."""

    @staticmethod
    def knowledge(school):
        return '%s.knowledge.%s' % (MAGIC_ATTACHMENT, school)

    @staticmethod
    def proficiency(school):
        return '%s.proficiency.%s' % (MAGIC_ATTACHMENT, school)

    SPELLS = MAGIC_ATTACHMENT + '.spells'
    SKILLS = MAGIC_ATTACHMENT + '.skills'
    ORIGIN = ORIGIN_ATTACHMENT
