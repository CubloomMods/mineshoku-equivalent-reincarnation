"""Draft a keepsake picture for each Chronicle story, in place of the one Keepsake picture. Writes only into this folder."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
PALETTE = {
    'o': (42, 26, 12),
    'w': (248, 240, 220),
    'b': (80, 176, 240),
    'B': (40, 110, 196),
    'n': (52, 48, 92),
    'y': (232, 192, 80),
    'g': (86, 160, 70),
    'G': (48, 108, 50),
    't': (128, 84, 46),
    'T': (176, 124, 70),
    'r': (184, 48, 36),
    's': (244, 204, 166),
    'e': (64, 170, 140),
    'v': (118, 134, 160),
}

# Ten by ten, set in the middle of the medallion.
OBJECTS = {
    'first_water_ball': (
        'A water ball',
        [
            '...BBBB...',
            '..BbbbbB..',
            '.BbwwbbbB.',
            'BbbwbbbbbB',
            'BbbbbbbbbB',
            'BbbbbbbbbB',
            'BbbbbbbbBB',
            '.BbbbbbBB.',
            '..BBBBBB..',
            '..........',
        ],
    ),
    'roxy_lessons': (
        "Roxy's hat",
        [
            '....oo....',
            '...onno...',
            '...onno...',
            '..onnnno..',
            '..onnnno..',
            '..oyyyyo..',
            '.onnnnnno.',
            'onnnnnnnno',
            'oooooooooo',
            '..B....B..',
        ],
    ),
    'sylphie_tree': (
        'The tree',
        [
            '...GGGG...',
            '.GGggggGG.',
            'GggggggggG',
            'GgggggggGG',
            '.GGggggGG.',
            '...GttG...',
            '....tT....',
            '....tT....',
            '...ttTt...',
            '.GGGGGGGG.',
        ],
    ),
    'tutoring_eris': (
        'Practice sword',
        [
            '........TT',
            '.......TTt',
            '......TTt.',
            '.....TTt..',
            '..r.TTt...',
            '..rrTt....',
            '...rr.....',
            '..ttrr....',
            '.tt..r....',
            'oo........',
        ],
    ),
    'dead_end': (
        'Superd spear',
        [
            '..v.v.v...',
            '..v.v.v...',
            '..vvvvv...',
            '....v.....',
            '....e.....',
            '....v.....',
            '....v.....',
            '....v.....',
            '....v.....',
            '....o.....',
        ],
    ),
    'zanoba_workshop': (
        'A figurine',
        [
            '....nn....',
            '...nnnn...',
            '..nnnnnn..',
            '..BssssB..',
            '..BsosoB..',
            '..B.ss.B..',
            '...wwww...',
            '...wwww...',
            '..tttttt..',
            '..TTTTTT..',
        ],
    ),
}
NAMES = {
    'first_water_ball': 'First Water Ball',
    'roxy_lessons': "Roxy's Lessons",
    'sylphie_tree': "Sylphie's Tree",
    'tutoring_eris': 'Tutoring Eris',
    'dead_end': 'Dead End',
    'zanoba_workshop': 'Zanoba Figurines',
}


def keepsake(rows: list[str]) -> Image.Image:
    """A medallion with the object in its middle."""
    image = Image.new('RGBA', (16, 16))
    ImageDraw.Draw(image).ellipse((0, 0, 15, 15), fill=(232, 214, 170, 255), outline=(150, 104, 30, 255))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key != '.':
                image.putpixel((x + 3, y + 3), (*PALETTE[key], 255))
    return image


def main() -> None:
    """Writes the drafts and the preview sheet."""
    folder = OUT / 'textures' / 'keepsake'
    folder.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default(14)
    ink = (36, 24, 14, 255)
    sheet = Image.new('RGBA', (900, 220), (226, 208, 168, 255))
    draw = ImageDraw.Draw(sheet)
    for column, (key, (label, rows)) in enumerate(OBJECTS.items()):
        image = keepsake(rows)
        image.save(folder / f'{key}.png')
        left = 20 + column * 148
        sheet.alpha_composite(image.resize((96, 96), Image.NEAREST), (left, 20))
        sheet.alpha_composite(image.resize((32, 32), Image.NEAREST), (left + 32, 126))
        draw.text((left, 170), NAMES[key], fill=ink, font=font)
        draw.text((left, 190), label, fill=(110, 82, 48, 255), font=font)
    sheet.save(OUT / 'keepsake-drafts.png')


if __name__ == '__main__':
    main()
