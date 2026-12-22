"""Finds the pack's own jars (packwright.json `ownMods` patterns) so the test scripts can install them next to the locked mods."""
import glob
import json
import os


def own_jars(root='.'):
    cfg = json.load(open(os.path.join(root, 'packwright.json'), encoding='utf-8'))
    jars = []
    for pattern in cfg.get('ownMods', []):
        jars += sorted(glob.glob(os.path.join(root, pattern)))
    return jars
