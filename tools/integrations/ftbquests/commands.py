"""FTB Quests commands."""


def complete_quest(quest_id: str) -> str:
    return 'ftbquests change_progress %%player%% complete %s' % quest_id
