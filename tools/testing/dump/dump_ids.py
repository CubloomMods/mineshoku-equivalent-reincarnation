"""Refreshes the dumps in data/ that only a running game knows: ids, spells, techniques and ProjectE's own EMC values.

Run from the repository root, with the test server synced:  python -m tools.testing.dump.dump_ids
It starts the headless test server once, with the pack's own EMC file taken out, so data/emc_baseline.json holds no custom value.
"""

import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from tools.core.constants.paths import DATA, ROOT

SERVER = ROOT / 'test' / 'server'
LINE = re.compile(r'PACKDUMP\|(\w+)\|(.*)$')
ID_FILES = {'entity': 'entity_ids.txt', 'stat': 'custom_stats.txt', 'structure': 'structure_ids.txt'}
SPELL_NAME = re.compile(r'^spell\.mushoku_tensei\.[a-z0-9_]+$')


def parse(log: str) -> dict[str, list]:
    """The printed values of each kind. Raises if the script did not reach its end."""
    found: dict[str, list] = {}
    for line in log.splitlines():
        match = LINE.search(line)
        if match:
            found.setdefault(match.group(1), []).append(json.loads(match.group(2)))
    if 'done' not in found:
        raise ValueError('the dump script did not finish: read the server log')
    return found


def write(path: Path, text: str) -> None:
    """Writes one dump file with Unix line ends."""
    path.write_text(text, encoding='utf-8', newline='\n')


def write_dumps(found: dict[str, list], data: Path) -> None:
    """Writes the id, spell and technique dumps in the form the generators read."""
    write(data / 'all_items.json', json.dumps({'items': sorted(found['item'])}))
    for kind, name in ID_FILES.items():
        write(data / name, '\n'.join(sorted(found[kind])) + '\n')
    for kind, name in (('spell', 'spells.json'), ('technique', 'techniques.json')):
        write(data / name, json.dumps(sorted(found[kind], key=lambda e: e['id']), indent=1) + '\n')


def ordered(entries: list) -> list:
    """The EMC entries in a fixed order, an item's plain entry after its variants: a reader that keeps one value takes it."""
    return sorted(entries, key=lambda e: (e['item'], 'data' not in e, json.dumps(e, sort_keys=True)))


def spell_names(jar: Path) -> dict[str, str]:
    """Every spell's English name, from the mod's language file."""
    with zipfile.ZipFile(jar) as z:
        lang = json.loads(z.read('assets/mushoku_tensei/lang/en_us.json'))
    return {key: value for key, value in lang.items() if SPELL_NAME.match(key)}


def main() -> None:
    """Runs the server with the print script and writes data/."""
    script = SERVER / 'kubejs' / 'server_scripts' / 'zz_print_ids.js'
    cli = [sys.executable, '-m', 'packwright.features.testing.cli']
    subprocess.run([*cli, 'sync-overrides'], cwd=ROOT, check=True)
    (SERVER / 'config' / 'ProjectE' / 'custom_emc.json').unlink()
    (SERVER / 'config' / 'ProjectE' / 'pregenerated_emc.json').unlink(missing_ok=True)
    shutil.copy(Path(__file__).with_name('print_ids.js'), script)
    try:
        subprocess.run([*cli, 'run-server', 'dump_ids', 'tools/features/economy/cmds_reload.txt'], cwd=ROOT, check=True)
    finally:
        script.unlink()
        subprocess.run([*cli, 'sync-overrides'], cwd=ROOT, check=True)
    found = parse((SERVER / 'dump_ids.log').read_text(encoding='utf-8', errors='replace'))
    write_dumps(found, DATA)
    emc = json.loads((SERVER / 'config' / 'ProjectE' / 'pregenerated_emc.json').read_text(encoding='utf-8'))
    write(DATA / 'emc_baseline.json', json.dumps(ordered(emc), separators=(',', ':')))
    names = spell_names(next((ROOT / 'cache' / 'jars').glob('*mineshoku*.jar')))
    write(DATA / 'spell_names.json', json.dumps(names, indent=1) + '\n')
    print({kind: len(values) for kind, values in found.items() if kind != 'done'}, 'spell names', len(names))


if __name__ == '__main__':
    main()
