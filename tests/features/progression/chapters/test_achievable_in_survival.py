import glob
import json
import unittest
import zipfile

from tests.fake_chapter import M
from tests.features.progression.chapters.fixtures import VANILLA_CRAFTABLE
from tools.core.constants.paths import ROOT
from tools.features.progression.chapters import ALL


@unittest.skipUnless(glob.glob(str(ROOT / 'cache' / 'jars' / '*.jar')), 'needs the mod jars (run `packwright fetch`)')
class AchievableInSurvivalTests(unittest.TestCase):
    """Class AchievableInSurvival behaves correctly"""

    @staticmethod
    def crafting_results() -> object:
        """Every item some recipe in the mod jars makes."""
        found = set()
        for jar in glob.glob(str(ROOT / 'cache' / 'jars' / '*.jar')):
            z = zipfile.ZipFile(jar)
            for name in z.namelist():
                if '/recipe/' in name and name.startswith('data/') and name.endswith('.json'):
                    try:
                        data = json.loads(z.read(name))
                    except ValueError:
                        continue
                    if str(data.get('type', '')).endswith(
                        ('crafting_shaped', 'crafting_shapeless', 'generic_wood_storage')
                    ):
                        result = data.get('result')
                        if isinstance(result, dict):
                            found.add(result.get('id') or result.get('item'))
        return found

    def test_every_crafted_item_task_has_a_crafting_recipe(self) -> None:
        craftable = self.crafting_results() | VANILLA_CRAFTABLE
        for chapter in ALL:
            for q in chapter.quests():
                for t in q.tasks:
                    if isinstance(t, M.Item) and t.crafted:
                        self.assertIn(
                            t.item,
                            craftable,
                            '%s/%s: only_from_crafting item has no crafting recipe, so it can never complete'
                            % (chapter.key, q.key),
                        )
