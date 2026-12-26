import unittest

from tools.features.economy.data import PLAYSTYLES
from tools.features.economy.ladder import RANKS, path_cost
from tools.features.economy.simulate import (
    default_timeline,
    path_rows,
)


# These report where the model puts each rank; they do not fix when a rank must arrive (the income model is an estimate).
class PackPacingTests(unittest.TestCase):
    """Class PackPacing behaves correctly"""

    @classmethod
    def setUpClass(cls) -> None:
        cls.timeline = default_timeline()
        cls.bare = default_timeline(rewards=False)
        cls.rows = {name: per for name, price, per in path_rows(cls.timeline)}
        cls.bare_rows = {name: per for name, price, per in path_rows(cls.bare)}

    def test_every_rank_has_a_row_for_every_playstyle(self) -> None:
        self.assertEqual(list(self.rows), [r.name for r in RANKS])
        for per in self.rows.values():
            self.assertEqual(set(per), {p.name for p in PLAYSTYLES})

    def test_the_first_study_and_spell_are_within_the_first_hour(self) -> None:
        self.assertLessEqual(self.rows['elementary']['specialist'][1], 1.0)

    def test_each_rank_takes_longer_than_the_one_before_for_every_playstyle(self) -> None:
        for style in (p.name for p in PLAYSTYLES):
            hours = [self.rows[r.name][style][1] for r in RANKS]
            self.assertEqual(hours, sorted(hours), style)

    def test_mastering_every_school_takes_longer_than_one_and_exploring_is_never_slower(self) -> None:
        for r in RANKS:
            per = self.rows[r.name]
            self.assertGreater(per['generalist'][1], per['specialist'][1], r.name)
            self.assertLessEqual(per['explorer'][1], per['specialist'][1] + 1e-9, r.name)
            self.assertLessEqual(per['explorer'][0], per['specialist'][0], r.name)

    def test_the_cost_of_a_path_is_what_the_ladder_says(self) -> None:
        for i, r in enumerate(RANKS):
            for p in PLAYSTYLES:
                self.assertEqual(self.rows[r.name][p.name][0], path_cost(RANKS, i, p.schools, p.found_knowledge))

    def test_quest_rewards_never_slow_a_player_down(self) -> None:
        for r in RANKS:
            for p in PLAYSTYLES:
                self.assertLessEqual(
                    self.rows[r.name][p.name][1], self.bare_rows[r.name][p.name][1] + 1e-9, (r.name, p.name)
                )
