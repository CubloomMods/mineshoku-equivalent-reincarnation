"""Writes pack/overrides/config/steadings/residents.json: who stands in the resident slots of Steadings' structures."""

from tools.core.constants.paths import OVERRIDES
from tools.features.places.landmarks import RESIDENTS
from tools.integrations.steadings.residents import residents_file, write_residents

OUT = OVERRIDES / 'config' / 'steadings' / 'residents.json'


def main() -> None:
    content = residents_file(RESIDENTS)
    write_residents(OUT, content)
    print('%d resident slot(s)' % len(content['residents']))


if __name__ == '__main__':
    main()
