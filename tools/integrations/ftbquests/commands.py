"""FTB Quests commands."""


def complete_quest(quest_id):
    return 'ftbquests change_progress %%player%% complete %s' % quest_id
