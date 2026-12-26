"""Writes pack/overrides/config/steadings/residents.json: who stands in the resident slots of Steadings' structures."""

from packwright.integrations.steadings.residents import residents_file, write_residents

from tools.core.constants.paths import OVERRIDES
from tools.features.places.landmarks import RESIDENTS

OUT = OVERRIDES / 'config' / 'steadings' / 'residents.json'


def main() -> None:
    """Run the tool; the module doc string says what it does."""
    content = residents_file(RESIDENTS)
    write_residents(OUT, content)
    print('%d resident slot(s)' % len(content['residents']))


if __name__ == '__main__':
    main()
