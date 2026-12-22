from .welcome import WelcomeChapter
from .tutorial import TutorialChapter
from .exchange import ExchangeChapter
from .estate import EstateChapter
from .emc_empire import EmcEmpireChapter
from .mage import MageChapter
from .swordsman import SwordsmanChapter
from .forge import ForgeChapter
from .labyrinths import LabyrinthsChapter
from .relics import RelicsChapter
from .home import HomeChapter
from .exploration import ExplorationChapter
from .adventurer import AdventurerChapter
from .transcendence import TranscendenceChapter

# display order = list order; groups come from each chapter's `group`
ALL = [WelcomeChapter(), TutorialChapter(),
       ExchangeChapter(), EstateChapter(), EmcEmpireChapter(),
       MageChapter(), SwordsmanChapter(), ForgeChapter(), LabyrinthsChapter(), RelicsChapter(),
       HomeChapter(), ExplorationChapter(), AdventurerChapter(), TranscendenceChapter()]
