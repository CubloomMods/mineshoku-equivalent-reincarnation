import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COLOR_CODE = re.compile('§.')


def read(path: str) -> object:
    """A JSON file of the pack, by its path from the root."""
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


class SpellEffectsTests(unittest.TestCase):
    """Class SpellEffects behaves correctly"""

    def test_every_taught_spell_has_one_to_three_effect_lines(self) -> None:
        content = read('content/economy/schools.json')
        effects = read('content/economy/spell_effects.json')
        assert isinstance(content, dict)
        assert isinstance(effects, dict)
        unsold = re.compile(content['notTaught'])
        schools = {school['id'] for school in content['schools']}
        spells = read('data/spells.json')
        assert isinstance(spells, list)
        taught = {s['id'].split(':')[1] for s in spells if s['school'] in schools and not unsold.match(s['id'])}
        self.assertEqual(set(effects), taught)
        self.assertEqual([spell for spell, lines in effects.items() if not 1 <= len(lines) <= 3], [])

    def test_every_effect_line_is_short_enough_to_read_at_a_glance(self) -> None:
        effects = read('content/economy/spell_effects.json')
        assert isinstance(effects, dict)
        long = [words for lines in effects.values() for _, words in lines if len(COLOR_CODE.sub('', words)) > 36]
        self.assertEqual(long, [])


if __name__ == '__main__':
    unittest.main()
