from packwright.features.economy.model import GeneratorSpec


def spec(cost: int, income: int, growth: float = 1.0, id: str = 'g') -> object:
    """A generator with the given price, income and price growth."""
    return GeneratorSpec(id, id, 'minecraft:stone', cost, income, growth)
