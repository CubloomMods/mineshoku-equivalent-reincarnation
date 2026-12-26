import unittest

from tools.core.constants.paths import OVERRIDES
from tools.features.interface import menu_text

LAYOUT = OVERRIDES / 'config' / 'fancymenu' / 'customization' / 'mineshoku_title_screen.txt'


class MenuTextTests(unittest.TestCase):
    """Class MenuText behaves correctly"""

    def test_the_committed_title_screen_states_what_the_pack_holds(self) -> None:
        layout = LAYOUT.read_text(encoding='utf-8')
        for text in (menu_text.whats_new(), menu_text.journey(), menu_text.tip()):
            self.assertIn('source = ' + text.replace('\n', '%n%'), layout)
