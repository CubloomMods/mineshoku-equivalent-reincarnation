class Band:
    """Items that share one rarity, each with its price."""

    def __init__(self, name: str, items: dict[str, int]) -> None:
        """A group of equally rare items with their prices."""
        self.name, self.items = name, items  # items: {item_id: emc}
