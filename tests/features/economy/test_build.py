import json
import tempfile
import unittest
from pathlib import Path

from tools.core.constants.paths import DATA
from tools.features.economy.build import spell_tome, values
from tools.features.economy.values import BOOK, SPELL_TOME, TOME_VALUES


class EconomyBuildTests(unittest.TestCase):
    """Class EconomyBuild behaves correctly"""

    VALUES = values()['values']

    def test_every_priced_item_exists(self) -> None:
        items = set(json.loads((DATA / 'all_items.json').read_text(encoding='utf-8'))['items'])
        self.assertEqual(sorted(set(self.VALUES) - items), [])

    def test_every_spell_has_the_price_of_its_rank(self) -> None:
        prices = self.VALUES[SPELL_TOME]['prices']
        for spell in json.loads((DATA / 'spells.json').read_text(encoding='utf-8')):
            self.assertIn(spell['id'], prices[str(TOME_VALUES[spell['rank']])])

    def test_selling_a_tome_or_treatise_teaches_only_a_book(self) -> None:
        self.assertEqual(self.VALUES[SPELL_TOME]['learns'], BOOK)
        self.assertEqual(self.VALUES['mushoku_tensei:treatise']['learns'], BOOK)

    def test_each_spell_has_one_price_keyed_by_the_spell(self) -> None:
        """The tome is priced by its spell component, and no spell sits under two prices."""
        tome = self.VALUES[SPELL_TOME]
        names = [name for group in tome['prices'].values() for name in group]
        self.assertEqual(tome['by'], 'mushoku_tensei:spell')
        self.assertEqual(len(names), len(set(names)))

    def test_what_the_stations_make_has_no_price(self) -> None:
        """Their recipes are hidden from the economy mod, so a price could make money from cheap inputs."""
        for name in ('mana_crystal', 'magic_stone_dust', 'steel_ingot', 'black_iron_ingot', 'magic_steel_ingot'):
            self.assertNotIn('mushoku_tensei:' + name, self.VALUES)

    def test_a_treatise_keeps_its_own_price(self) -> None:
        """It sells for its value while teaching a book."""
        self.assertEqual(self.VALUES['mushoku_tensei:treatise'], {'value': 5000, 'learns': BOOK})

    def test_a_rank_with_no_price_is_refused(self) -> None:
        """A new rank in the dump fails by name."""
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / 'spells.json').write_text('[{"id": "a:spell", "rank": "mythic"}]', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'mythic'):
                spell_tome(Path(folder))


if __name__ == '__main__':
    unittest.main()
