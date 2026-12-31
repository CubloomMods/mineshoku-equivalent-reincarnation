import unittest
from contextlib import redirect_stdout
from io import StringIO

from packwright.cli import main

from tools.core.constants.paths import ROOT


class LandmarkRecipesTests(unittest.TestCase):
    """Class LandmarkRecipes behaves correctly"""

    def test_every_recipe_builds_the_saved_building(self) -> None:
        output = StringIO()
        with redirect_stdout(output):
            code = main(['-C', str(ROOT), 'landmarks', 'build', '--check'])
        self.assertEqual(code, 0, output.getvalue())
        self.assertIn('sword_god_dojo: matches its recipe', output.getvalue())


if __name__ == '__main__':
    unittest.main()
