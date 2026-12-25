"""Writes pack/overrides/config/steadings/residents.json: who stands in the resident slots of Steadings' structures."""

import json

from tools.core.constants.paths import OVERRIDES
from tools.features.places.landmarks import residents_file

OUT = OVERRIDES / 'config' / 'steadings' / 'residents.json'


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(residents_file(), indent=1) + '\n', encoding='utf-8', newline='\n')
    print('%d resident slot(s)' % len(residents_file()['residents']))


if __name__ == '__main__':
    main()
