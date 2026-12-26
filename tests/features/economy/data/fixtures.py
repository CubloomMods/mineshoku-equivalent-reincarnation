from tools.core.constants.paths import ROOT


def read_ids(name: str) -> object:
    return set((ROOT / 'data' / name).read_text().split())
