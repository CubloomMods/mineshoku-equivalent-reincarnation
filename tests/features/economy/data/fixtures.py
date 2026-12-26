from tools.core.constants.paths import ROOT


def read_ids(name: str) -> object:
    """The ids listed in one dump file of the game."""
    return set((ROOT / 'data' / name).read_text().split())
