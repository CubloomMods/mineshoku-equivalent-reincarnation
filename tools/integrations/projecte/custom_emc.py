"""ProjectE's custom_emc.json."""

import json


def write_custom_emc(path, values, comment):
    content = {'comment': comment, 'entries': [{'id': k, 'emc': v} for k, v in sorted(values.items())]}
    path.write_text(json.dumps(content, indent=1), encoding='utf-8')
