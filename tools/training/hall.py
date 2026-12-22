"""The Training Hall: a small stone hall, placed once in a while on open ground, where the Training shop's sigils can be practised on.

Everything about it is placeholder art made of vanilla blocks (a model of the building can replace `blocks()` later). The generator
(`make_hall.py`) turns it into a KubeJS data pack: the structure template and the world generation that places it.
"""
NAMESPACE = 'equivalent_reincarnation'
HALL = NAMESPACE + ':training_hall'
WIDTH, HEIGHT, DEPTH = 13, 6, 11     # x, y, z of the template; the door is in the wall at z = 0, in the middle of x
DATA_VERSION = 3955                  # Minecraft 1.21.1
SPACING, SEPARATION, SALT = 36, 14, 718_364_201   # chunks between halls, and the least apart
BIOMES = ('plains', 'sunflower_plains', 'meadow', 'forest', 'birch_forest', 'taiga', 'savanna')

FLOOR, WALL, POST, ROOF = 'minecraft:stone_bricks', 'minecraft:stone_bricks', 'minecraft:oak_log', 'minecraft:oak_planks'
DOOR_X = WIDTH // 2


def blocks():
    """{(x, y, z): (block name, properties)} for every cell of the template, air included so that the hall clears its own room."""
    cells = {}
    for x in range(WIDTH):
        for z in range(DEPTH):
            edge_x, edge_z = x in (0, WIDTH - 1), z in (0, DEPTH - 1)
            cells[x, 0, z] = (FLOOR, {})
            for y in range(1, HEIGHT - 1):
                if edge_x and edge_z:
                    cells[x, y, z] = (POST, {'axis': 'y'})
                elif edge_x or edge_z:
                    cells[x, y, z] = (WALL, {})
                else:
                    cells[x, y, z] = ('minecraft:air', {})
            cells[x, HEIGHT - 1, z] = (ROOF, {})
    for y in (1, 2):                                   # the door
        cells[DOOR_X, y, 0] = ('minecraft:air', {})
    for x in (3, 9):                                   # windows in both long walls
        for z in (0, DEPTH - 1):
            cells[x, 3, z] = ('minecraft:glass_pane', {})
    for z in (3, 7):                                   # windows in both short walls
        for x in (0, WIDTH - 1):
            cells[x, 3, z] = ('minecraft:glass_pane', {})
    for x, z in ((4, 5), (8, 5), (6, 3), (6, 7)):      # a ring of hay to strike at
        cells[x, 1, z] = ('minecraft:hay_block', {'axis': 'y'})
    for x, z in ((2, 2), (10, 2), (2, 8), (10, 8)):    # light
        cells[x, HEIGHT - 2, z] = ('minecraft:lantern', {'hanging': 'true'})
    return cells


def template():
    from . import nbt
    cells = blocks()
    palette, index = [], {}
    for state in cells.values():
        key = (state[0], tuple(sorted(state[1].items())))
        if key not in index:
            index[key] = len(palette)
            entry = {'Name': state[0]}
            if state[1]:
                entry['Properties'] = dict(sorted(state[1].items()))
            palette.append(entry)
    listed = [{'pos': nbt.List(nbt.INT, [nbt.Int(c) for c in pos]),
               'state': nbt.Int(index[(state[0], tuple(sorted(state[1].items())))])} for pos, state in sorted(cells.items())]
    return {'DataVersion': nbt.Int(DATA_VERSION),
            'size': nbt.List(nbt.INT, [nbt.Int(WIDTH), nbt.Int(HEIGHT), nbt.Int(DEPTH)]),
            'palette': nbt.List(nbt.COMPOUND, palette),
            'blocks': nbt.List(nbt.COMPOUND, listed),
            'entities': nbt.List(nbt.END)}


def world_generation():
    """{path under the data pack's namespace folder: JSON} for the structure, its pool and the set that spreads it over the world."""
    return {
        'worldgen/structure/training_hall.json': {
            'type': 'minecraft:jigsaw', 'biomes': ['minecraft:' + b for b in BIOMES], 'step': 'surface_structures',
            'spawn_overrides': {}, 'terrain_adaptation': 'beard_thin', 'start_pool': NAMESPACE + ':training_hall/start', 'size': 1,
            'start_height': {'absolute': 0}, 'project_start_to_heightmap': 'WORLD_SURFACE_WG', 'max_distance_from_center': 80,
            'use_expansion_hack': False},
        'worldgen/template_pool/training_hall/start.json': {
            'fallback': 'minecraft:empty',
            'elements': [{'weight': 1, 'element': {'element_type': 'minecraft:single_pool_element', 'projection': 'rigid',
                                                   'location': NAMESPACE + ':training_hall/hall', 'processors': 'minecraft:empty'}}]},
        'worldgen/structure_set/training_hall.json': {
            'structures': [{'structure': HALL, 'weight': 1}],
            'placement': {'type': 'minecraft:random_spread', 'spacing': SPACING, 'separation': SEPARATION, 'salt': SALT}},
    }
