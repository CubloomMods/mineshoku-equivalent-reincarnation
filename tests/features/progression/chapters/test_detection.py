import unittest

from packwright.integrations.equivalent_access.rewards import Compass

from tests.fake_chapter import M
from tools.features.progression.chapters import ALL


# The conversions from checkbox/possession to real gameplay detection must stay in place.
class DetectionTests(unittest.TestCase):
    """Class Detection behaves correctly"""

    # The pattern bench, gem cutting table and tailor's loom no longer have a quest of their own (the quest book was cut down).
    STATIONS = [
        'smithing_hearth',
        'smithing_anvil',
        'casting_table',
        'assembly_table',
        'smeltery_controller',
        'magic_stone_refinery',
        'research_desk',
        'inscription_table',
        'infusion_altar',
    ]

    def tasks(self, chapter_key: str, quest_key: str) -> object:
        """The requirements of one real quest."""
        chapter = next(c for c in ALL if c.key == chapter_key)
        return next(q for q in chapter.quests() if q.key == quest_key).tasks

    def interactions(self) -> object:
        """Every block or creature a quest asks the player to right-click."""
        return {t.target for c in ALL for q in c.quests() for t in q.tasks if isinstance(t, M.Interact)}

    def test_every_craft_station_must_be_used_not_only_crafted(self) -> None:
        self.assertTrue({'mushoku_tensei:' + s for s in self.STATIONS} <= self.interactions())

    def test_station_quests_still_require_crafting_it_first(self) -> None:
        crafted = {t.item for c in ALL for q in c.quests() for t in q.tasks if isinstance(t, M.Item) and t.crafted}
        for station in self.STATIONS:
            self.assertIn('mushoku_tensei:' + station, crafted)

    def test_lootr_furnace_dragons_bosses_use_real_detection(self) -> None:
        self.assertEqual([type(t) for t in self.tasks('comfortable_life', 'lootr')], [M.Interact])
        self.assertIn(M.Stat, [type(t) for t in self.tasks('comfortable_life', 'furnace')])
        self.assertEqual([type(t) for t in self.tasks('labyrinths', 'dragons')], [M.Structure])
        self.assertEqual([type(t) for t in self.tasks('labyrinths', 'bosses')], [M.Kill])

    def test_the_nest_the_quest_asks_for_is_the_nest_the_compass_points_at(self) -> None:
        nest = self.tasks('labyrinths', 'dragons')[0].structure
        chapter = next(c for c in ALL if c.key == 'labyrinths')
        compasses = [r.target for q in chapter.quests() for r in q.rewards if isinstance(r, Compass)]
        self.assertIn(nest, compasses)
