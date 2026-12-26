from dataclasses import dataclass, field


@dataclass
class Report:
    """What a check of the generated files found: scripts that failed and files that differ."""

    failed_generators: list = field(default_factory=list)  # scripts that failed, with their error
    differences: list = field(default_factory=list)  # files that differ from what is committed

    @property
    def ok(self) -> bool:
        """True when every script ran and every file matches."""
        return not self.failed_generators and not self.differences
