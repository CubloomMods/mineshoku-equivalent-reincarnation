import re
import unittest

from packwright.integrations.ftbquests import snbt

from tools.core.constants.paths import QUEST_DIR
from tools.features.progression.chapters import ALL


# The committed quest files must be exactly what the writer produces (verify.py checks the same from outside).
class CommittedBookTests(unittest.TestCase):
    """Class CommittedBook behaves correctly"""

    def test_every_committed_chapter_equals_writer_output(self) -> None:
        for index, chapter in enumerate(ALL):
            committed = (
                (QUEST_DIR / 'chapters' / (chapter.key + '.snbt')).read_bytes().replace(b'\r\n', b'\n').decode('utf-8')
            )
            self.assertEqual(committed, snbt.chapter_snbt(index, chapter, chapter.quests()), chapter.key)

    def test_all_committed_ids_are_signed_long_safe(self) -> None:
        ids = []
        for path in (QUEST_DIR / 'chapters').glob('*.snbt'):
            ids += re.findall(r'id: "([0-9A-F]{16})"', path.read_text(encoding='utf-8'))
        self.assertGreater(len(ids), 500)
        self.assertEqual(len(ids), len(set(ids)), 'object ids must be unique')
        self.assertTrue(all(int(i, 16) < 2**63 for i in ids))

    def test_quest_keys_are_unique_within_each_chapter(self) -> None:
        for chapter in ALL:
            keys = [q.key for q in chapter.quests()]
            self.assertEqual(len(keys), len(set(keys)), chapter.key)


if __name__ == '__main__':
    unittest.main()
