"""Reads a ProjectE exploit log; any exploit whose OUTPUT item currently has a heuristic (pattern) value is dropped from the
pattern set so ProjectE derives it from the recipe instead.  python -m tools.features.economy.emc_autofix test/server/<log>
Writes data/emc_pattern_drop.json and cache/exploits_remaining.txt; prints how many exploits remain."""

import json
import sys
from collections.abc import Iterable

from packwright.integrations.projecte.exploits import ExploitReport

from tools.core.constants.paths import DATA, ROOT

SOURCES = ROOT / 'docs' / 'emc_sources.json'  # item -> [source, ...] written by emc_gen.py
DROP_FILE = DATA / 'emc_pattern_drop.json'
REMAINING = ROOT / 'cache' / 'exploits_remaining.txt'


class PatternDropper:
    """Drops heuristic ("pattern") values that cause exploits, so ProjectE derives those items from their recipes."""

    def __init__(self, sources: dict, already_dropped: Iterable[str] = ()) -> None:
        self.sources = sources
        self.dropped = set(already_dropped)

    def apply(self, report: 'ExploitReport') -> tuple:
        """Returns (newly dropped item ids, exploit lines that no pattern value explains)."""
        before = set(self.dropped)
        unexplained = []
        for line in report.lines:
            patterned = [o for o in line.outputs if self.sources.get(o, [None])[0] == 'pattern']
            self.dropped.update(patterned)
            if not patterned:
                unexplained.append(line)
        return sorted(self.dropped - before), unexplained


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    sources = json.loads(SOURCES.read_text(encoding='utf-8'))
    already = json.loads(DROP_FILE.read_text(encoding='utf-8')) if DROP_FILE.exists() else []
    dropper = PatternDropper(sources, already)
    new, unexplained = dropper.apply(ExploitReport.from_file(argv[0]))
    DROP_FILE.write_text(json.dumps(sorted(dropper.dropped), indent=0), encoding='utf-8', newline='\n')
    REMAINING.parent.mkdir(exist_ok=True)
    REMAINING.write_text('\n'.join(e.text[:200] for e in unexplained), encoding='utf-8', newline='\n')
    print('dropped', len(new), 'total', len(dropper.dropped), '| remaining non-pattern exploit lines', len(unexplained))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
