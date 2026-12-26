"""This pack's numbers handed to the quest engine."""

from packwright.features.quests.reward_policy import RewardPolicy
from packwright.features.quests.validate import Problems, QuestValidator
from packwright.features.quests.validate.reward_check import RewardCheck
from packwright.integrations.equivalent_access.equivalent_access_reward_check import EquivalentAccessRewardCheck
from packwright.integrations.equivalent_access.sigil_rule import SigilRule
from packwright.integrations.mushoku_tensei.spell_reward_check import SpellRewardCheck
from packwright.shared.emc_values import EmcValues
from packwright.shared.registry import Registry

from tools.core.constants.paths import DATA, OVERRIDES
from tools.features.economy.data import CONJURED_ITEMS, GENERATORS, ITEM_REWARD_WARN_EMC, STARTING_ITEMS, SUMMONABLE

# Quest-book sidebar groups: key -> title. Chapters name their group by key; '' is the ungrouped top of the list.
GROUP_TITLES = {'emc': 'Equivalent Exchange', 'mineshoku': 'Mineshoku', 'world': 'Home and World'}


def emc_values() -> EmcValues:
    """What each item is worth in this pack: ProjectE's value unless the pack sets its own."""
    return EmcValues.load(DATA / 'emc_baseline.json', OVERRIDES / 'config' / 'ProjectE' / 'custom_emc.json')


def validator(registry: Registry, problems: Problems, spells: frozenset[str] | None = None) -> QuestValidator:
    """The validator with what this pack's generators, sigils and starting kit allow."""
    checks: list[RewardCheck] = [EquivalentAccessRewardCheck(registry, GENERATORS, SUMMONABLE)]
    if spells is not None:
        checks.append(SpellRewardCheck(spells))
    return QuestValidator(
        registry,
        problems,
        starting_items=STARTING_ITEMS,
        temporary_items=CONJURED_ITEMS,
        reward_checks=checks,
    )


def reward_policy(values: EmcValues | None = None) -> RewardPolicy:
    """The reward rules with this pack's limit for a valuable item."""
    return RewardPolicy(values or emc_values(), item_warn_emc=ITEM_REWARD_WARN_EMC, rules=[SigilRule()])
