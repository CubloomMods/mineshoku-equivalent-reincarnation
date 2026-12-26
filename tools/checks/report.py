from dataclasses import dataclass, field


@dataclass
class Report:
    """What a check of the generated files found: scripts that failed and files that differ."""

    failed_generators: list = field(default_factory=list)
    differences: list = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """True when every script ran and every file matches."""
        return not self.failed_generators and not self.differences
