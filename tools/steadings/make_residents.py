"""Writes pack/overrides/config/steadings/residents.json: who stands in the resident slots of Steadings' structures."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from repo import OVERRIDES

from steadings.landmarks import residents_file

OUT = OVERRIDES / 'config' / 'steadings' / 'residents.json'


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(residents_file(), indent=1) + '\n', encoding='utf-8', newline='\n')
    print('%d resident slot(s)' % len(residents_file()['residents']))


if __name__ == '__main__':
    main()
