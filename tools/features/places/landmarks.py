"""What this pack asks of Steadings (a separate mod, see docs/ARCHITECTURE.md): the landmark it uses and who stands in its resident slots.

The structures themselves come from the Steadings jar; the pack only names them (quests, compasses) and says who lives in them.
"""

HALL = 'steadings:training_hall'

# slot -> entity (any mod's id). Steadings places nobody in a slot that is not listed.
RESIDENTS = {
    'trainer': 'mushoku_tensei:ghislaine',  # the Sword King; teaches the Sword God Style (mushoku_tensei SwordTeacher)
}


def residents_file(residents=None):
    return {
        'residents': {
            slot: {'entity': entity} for slot, entity in (RESIDENTS if residents is None else residents).items()
        }
    }
