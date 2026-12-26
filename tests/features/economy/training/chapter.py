class Chapter:
    key = 'c'

    def __init__(self, quests: list) -> None:
        self._q = quests

    def quests(self) -> object:
        return self._q
