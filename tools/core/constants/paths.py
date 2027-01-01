"""Repository paths, resolved from this file so every script works from any working directory."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'data'
OVERRIDES = ROOT / 'pack' / 'overrides'
EA_CONFIG_DIR = OVERRIDES / 'config' / 'equivalent_access'
# One folder per landmark.
PLACES = ROOT / 'docs' / 'design' / 'places'
QUEST_DIR = OVERRIDES / 'config' / 'ftbquests' / 'quests'
QUEST_ART_DIR = OVERRIDES / 'kubejs' / 'assets' / 'kubejs' / 'textures' / 'gui' / 'quests'
