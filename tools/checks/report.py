from dataclasses import dataclass, field


@dataclass
class Report:
    """What a verification found."""

    failed_generators: list = field(default_factory=list)
    differences: list = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """Whether every generator ran and nothing differs."""
        return not self.failed_generators and not self.differences
