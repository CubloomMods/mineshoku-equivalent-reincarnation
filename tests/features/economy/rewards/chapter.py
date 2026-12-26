class Chapter:
    """A chapter made of whatever quests a test gives it."""

    def __init__(self, key: str, quests: list) -> None:
        """Takes the chapter's id and quests."""
        self.key, self._q = key, quests

    def quests(self) -> object:
        """The quests given to it."""
        return self._q
