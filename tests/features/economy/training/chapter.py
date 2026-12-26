class Chapter:
    """A chapter made of whatever quests a test gives it."""

    key = 'c'

    def __init__(self, quests: list) -> None:
        """Takes the quests."""
        self._q = quests

    def quests(self) -> object:
        """The quests given to it."""
        return self._q
