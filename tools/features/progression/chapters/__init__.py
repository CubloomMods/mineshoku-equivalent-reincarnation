from .adventurer import AdventurerChapter
from .artificer import ArtificerChapter
from .emc_empire import EmcEmpireChapter
from .estate import EstateChapter
from .exchange import ExchangeChapter
from .exploration import ExplorationChapter
from .forge import ForgeChapter
from .home import HomeChapter
from .labyrinths import LabyrinthsChapter
from .mage import MageChapter
from .relics import RelicsChapter
from .swordsman import SwordsmanChapter
from .transcendence import TranscendenceChapter
from .tutorial import TutorialChapter
from .welcome import WelcomeChapter

# display order = list order; groups come from each chapter's `group`
ALL = [
    WelcomeChapter(),
    TutorialChapter(),
    ExchangeChapter(),
    EstateChapter(),
    EmcEmpireChapter(),
    MageChapter(),
    SwordsmanChapter(),
    ForgeChapter(),
    ArtificerChapter(),
    LabyrinthsChapter(),
    RelicsChapter(),
    HomeChapter(),
    ExplorationChapter(),
    AdventurerChapter(),
    TranscendenceChapter(),
]
