from dataclasses import dataclass


@dataclass(frozen=True)
class Generator:
    """One script that writes files, and which files it is responsible for."""

    script: str  # script or module that writes the files, then any arguments
    owned: tuple  # file patterns it is responsible for
