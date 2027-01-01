"""Writes the pack's compasses, Bestiary, Chronicle and rewards.

Run from the repository root:  python -m tools.features.economy.build
"""

from packwright.integrations.equivalent_access import config_files
from packwright.integrations.equivalent_access.bestiary_files import bestiary_files
from packwright.integrations.equivalent_access.stories_file import stories_file

from tools.core.constants.paths import EA_CONFIG_DIR
from tools.features.economy.chronicle import REPLACED, STORIES
from tools.features.economy.compasses import MOD, compasses
from tools.features.economy.creatures import CREATURES
from tools.features.economy.rewards import KNOWLEDGE_SETS, rewards


def main() -> None:
    """Writes the files into the pack."""
    config_files.write(EA_CONFIG_DIR / 'compasses', {'places.json': compasses()})
    for folder, files in bestiary_files(MOD, CREATURES).items():
        config_files.write(EA_CONFIG_DIR / 'bestiary' / folder, files)
    config_files.write(EA_CONFIG_DIR / 'chronicle', {'stories.json': stories_file(STORIES, REPLACED)})
    config_files.write(EA_CONFIG_DIR / 'rewards', {'rewards.json': rewards(), 'knowledge_sets.json': KNOWLEDGE_SETS})


if __name__ == '__main__':
    main()
