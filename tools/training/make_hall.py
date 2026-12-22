"""Writes the Training Hall data pack into pack/overrides/kubejs/data/<namespace>/ (see hall.py)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from repo import OVERRIDES
from training import hall, nbt

OUT = OVERRIDES / 'kubejs' / 'data' / hall.NAMESPACE


def files():
    """{path relative to OUT: bytes}"""
    out = {'structure/training_hall/hall.nbt': nbt.dumps(hall.template())}
    for path, content in hall.world_generation().items():
        out[path] = (json.dumps(content, indent=1) + '\n').encode('utf-8')
    return out


def main():
    for path, data in files().items():
        target = OUT / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    print('Training Hall written to %s' % OUT)


if __name__ == '__main__':
    main()
