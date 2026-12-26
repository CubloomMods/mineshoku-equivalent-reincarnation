class Problems:
    """A stand-in for the validator's list of mistakes."""

    def __init__(self) -> None:
        """Starts empty."""
        self.items = []

    def add(self, text: str) -> None:
        """Records a mistake."""
        self.items.append(text)
