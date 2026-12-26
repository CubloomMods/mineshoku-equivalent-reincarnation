class Chapter:
    def __init__(self, key: str, quests: list) -> None:
        self.key, self._q = key, quests

    def quests(self) -> object:
        return self._q
