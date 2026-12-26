from dataclasses import dataclass


@dataclass(frozen=True)
class Generator:
    """One script that writes files, and which files it is responsible for."""

    script: str
    owned: tuple
