"""Steadings' config/steadings/residents.json: which entity stands in each resident slot."""

import json


def residents_file(residents):
    return {'residents': {slot: {'entity': entity} for slot, entity in residents.items()}}


def write_residents(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(content, indent=1) + '\n', encoding='utf-8', newline='\n')
