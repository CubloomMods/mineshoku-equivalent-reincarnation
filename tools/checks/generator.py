from dataclasses import dataclass


@dataclass(frozen=True)
class Generator:
    """A generator script and the paths it owns."""

    script: str
    owned: tuple
