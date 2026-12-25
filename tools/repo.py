"""Repository paths, resolved from this file so every script works from any working directory."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'tools' / 'data'
OVERRIDES = ROOT / 'pack' / 'overrides'
QUEST_DIR = OVERRIDES / 'config' / 'ftbquests' / 'quests'
QUEST_ART_DIR = OVERRIDES / 'kubejs' / 'assets' / 'kubejs' / 'textures' / 'gui' / 'quests'
EA_CONFIG_DIR = OVERRIDES / 'config' / 'equivalent_access'
