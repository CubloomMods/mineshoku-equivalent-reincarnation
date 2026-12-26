import collections
import json
import sys
from pathlib import Path


def main() -> None:
    """Prints which items still have no EMC, grouped by mod."""
    pre = {e['item']: e['emc'] for e in json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))}
    items = json.loads(Path('test/server/kubejs/exported/all_items.json').read_text(encoding='utf-8'))['items']
    by: dict[str, list[int]] = collections.defaultdict(lambda: [0, 0])
    miss = collections.defaultdict(list)
    for i in items:
        ns = i.split(':')[0]
        by[ns][1] += 1
        if i in pre:
            by[ns][0] += 1
        else:
            miss[ns].append(i)
    print('total', len(items), 'with emc', sum(v[0] for v in by.values()))
    for ns, (a, b) in sorted(by.items(), key=lambda x: -x[1][1]):
        print(f'{ns:22}{a:5}/{b:<5}')
    Path('cache/missing_emc.json').write_text(json.dumps(miss, indent=0), encoding='utf-8')


if __name__ == '__main__':
    main()
