"""The Mineshoku creatures that can be summoned with a Sigil. People and story characters cannot."""

from tools.features.economy.values import MOD

SUMMONABLE = tuple(
    '%s:%s' % (MOD, name)
    for name in (
        'goblin',
        'behemoth',
        'fenris_wolf',
        'elder_treant',
        'blue_dragon',
        'red_dragon',
        'earth_dragon',
        'snow_dragon',
        'snow_drake',
        'wyvern',
        'executioner',
        'gigantic_jaw',
        'twin_death_scorpion',
        'terminate_boar',
        'succubus',
        'almond_anaconda',
        'giant_tortoise',
        'luster_grizzly',
        'acid_wolf',
        'assault_dog',
        'pax_coyote',
        'wing_goat',
    )
)
