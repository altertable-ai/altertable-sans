"""Proof actual builds at matched sizes. Pass --before to compare a prior font directory."""
import argparse
from pathlib import Path

import freetype
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

from proof_geometry import contours
from proof_render import draw_text

ROOT = Path(__file__).resolve().parent
SCALE = 2
PANEL = 576


def label(image, x, y, text, color):
    ImageDraw.Draw(image).text((x * SCALE, y * SCALE), text, fill=color,
                               font=ImageFont.load_default(size=12 * SCALE))


def specimen(image, directory, x, y, dark):
    paper, ink, muted, rule = (
        ('#1c2021', '#f4f3ef', '#b6beba', '#4b5250') if dark else
        ('#faf9f5', '#1d2422', '#53605b', '#c5ccc6')
    )
    draw = ImageDraw.Draw(image)
    draw.rectangle((x*SCALE, y*SCALE, (x+PANEL)*SCALE-1, (y+440)*SCALE-1), fill=paper)

    def line(words, dx, dy, size, style='Regular', color=ink, **kwargs):
        family = 'Display-Regular' if style == 'Display' else 'Text-' + style
        path = directory / f'AltertableSans{family}.ttf'
        draw_text(image, path, words, x+dx, y+dy, size, color, SCALE, **kwargs)

    line('Weekly review', 25, 55, 48, 'Display')
    line('Activity overview', 26, 88, 23, 'SemiBold')
    line('Orders rose through Friday. After a quieter weekend, the team', 26, 115, 16)
    line('in Łódź added a second shift to cover the evening deliveries.', 26, 138, 16)
    line('“We’re ahead of last week,” wrote Anaïs.', 26, 164, 16, 'Italic')
    line('All regions', 26, 198, 14, 'Medium')
    line('Last 7 days', 154, 198, 14, 'Medium')
    line('Export CSV  →', PANEL-26, 198, 14, 'Medium', align='right')

    columns = (26, 275, 405, PANEL-26)
    for i, words in enumerate(('Region', 'Orders', 'Revenue', 'Change')):
        line(words, columns[i], 230, 12, 'Bold', muted, align='left' if i == 0 else 'right')
    rows = [('Zürich', '18,461', '€96,012.65', '+6.90%'),
            ('São Paulo', '11,111', '€71,889.44', '−1.85%'),
            ('Timișoara', '36,828', '€43,721.09', '+2.76%'),
            ('Montréal', '51,070', '€80,436.17', '+9.02%'),
            ('Gdańsk', '88,888', '€26,590.36', '−0.14%'),
            ('A Coruña', '20,409', '€19,908.71', '+3.68%')]
    for index, row in enumerate(rows):
        dy = 256 + 24*index
        draw.line(((x+26)*SCALE, (y+dy-17)*SCALE, (x+PANEL-26)*SCALE,
                   (y+dy-17)*SCALE), fill=rule, width=1)
        for i, words in enumerate(row):
            line(words, columns[i], dy, 14, features={'tnum': True},
                 align='left' if i == 0 else 'right')
    line('Updated at 09:16 · 6 regions', 26, 409, 12, color=muted)
    line('Page 1 of 3', PANEL-26, 409, 12, color=muted, align='right')


def comparison(directories, output):
    width, height = PANEL*len(directories), 916
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#e4e9e4')
    for i, directory in enumerate(directories):
        with TTFont(directory / 'AltertableSansText-Regular.ttf') as font:
            version = font['name'].getDebugName(5)
        label(image, i*PANEL+26, 9, version, '#26352e')
        for index, dark in enumerate((False, True)):
            specimen(image, directory, i*PANEL, 36+440*index, dark)
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def outline_detail(image, path, x, baseline):
    with TTFont(path) as font:
        name = font.getBestCmap()[ord('O')]
        glyph = font['glyf'][name]
        unit = 164*SCALE/font['head'].unitsPerEm
        draw = ImageDraw.Draw(image)

        def position(p):
            return (x*SCALE + p[0]*unit, baseline*SCALE - p[1]*unit)

        for ring in contours(font, name):
            draw.polygon([position(p) for p in ring.exterior.coords],
                         fill='#faf9f5' if ring.exterior.is_ccw else '#3a4843')
        start = 0
        for end in glyph.endPtsOfContours:
            pts = [position(p) for p in glyph.coordinates[start:end+1]]
            flags = glyph.flags[start:end+1]
            for i, point in enumerate(pts):
                if not flags[i] & 1:
                    draw.line([pts[i-1], point, pts[(i+1) % len(pts)]], fill='#78998b', width=1)
            for (px, py), flag in zip(pts, flags):
                r = 1.65*SCALE
                bounds = (px-r, py-r, px+r, py+r)
                if flag & 1:
                    draw.ellipse(bounds, fill='#c7623a')
                else:
                    draw.rectangle(bounds, fill='#faf9f5', outline='#44755f', width=SCALE)
            start = end+1
        return len(glyph.flags), sum(not (flag & 1) for flag in glyph.flags)


def details(directories, output):
    width, height = PANEL*len(directories), 843
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
    draw = ImageDraw.Draw(image)
    for i, directory in enumerate(directories):
        x = i*PANEL
        regular = directory/'AltertableSansText-Regular.ttf'
        with TTFont(regular) as font:
            version = font['name'].getDebugName(5)
        draw.rectangle((x*SCALE, 0, (x+PANEL)*SCALE-1, 36*SCALE), fill='#e4e9e4')
        label(image, x+26, 9, version, '#26352e')
        points, controls = outline_detail(image, regular, x+25, 187)
        label(image, x+191, 95, 'Text Regular  /  O  /  164 px', '#475d52')
        label(image, x+191, 121, f'{points} points, including {controls} curve controls', '#26352e')

        def row(style, words, y, size, **kwargs):
            path = directory/f'AltertableSansText-{style}.ttf'
            draw_text(image, path, words, x+25, y, size, features=kwargs)

        label(image, x+26, 217, 'Text Regular and Bold  /  52 px', '#475d52')
        row('Regular', '£69.95   §4*   {net}', 285, 52)
        row('Bold', '£69.95   §4*   {net}', 353, 52)
        label(image, x+26, 385, 'Counters and accents  /  Text Bold  /  42 px', '#475d52')
        row('Bold', 'Étage · cœur · æ · Å · Ĺ', 447, 42)
        label(image, x+26, 476, 'Text Italic  /  30 px  /  proportional figures', '#475d52')
        row('Italic', 'Le café coûte 16,90 €.', 523, 30, pnum=True)
        label(image, x+26, 554, 'Text Light through Bold  /  23 px  /  tabular figures', '#475d52')
        for j, style in enumerate(('Light', 'Regular', 'Medium', 'SemiBold', 'Bold')):
            row(style, 'NET ASSETS   €96,120   ¥19,680', 600+j*45, 23, tnum=True)
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def word_spacing(directories, output):
    width, height = PANEL*len(directories), 550
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
    for i, directory in enumerate(directories):
        x = i*PANEL
        regular = directory/'AltertableSansText-Regular.ttf'
        with TTFont(regular) as font:
            version = font['name'].getDebugName(5)
        caption = ('Earlier proof' if i == 0 else 'Revised proof') if len(directories) == 2 else 'Word proof'
        label(image, x+25, 16, f'{caption}  /  {version}', '#475d52')

        def line(words, baseline, size, style):
            draw_text(image, directory/f'AltertableSansText-{style}.ttf',
                      words, x+25, baseline, size)

        line('Étage', 130, 88, 'Bold')
        line('through', 225, 77, 'Regular')
        line('Le premier étage est ouvert.', 285, 30, 'SemiBold')
        line('Progress through the quarter', 333, 30, 'Regular')
        line('Current revenue grew more slowly through April.', 378, 20, 'Regular')
        line('Current revenue grew more slowly through April.', 410, 16, 'Regular')
        line('Current revenue grew more slowly through April.', 437, 13, 'Regular')
        line('rare · round · error · narrow · return', 499, 24, 'Italic')
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def etage(directories, output):
    width, height = PANEL*len(directories), 407
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
    ImageDraw.Draw(image).rectangle((0, 288*SCALE, width*SCALE, height*SCALE), fill='#202524')
    for i, directory in enumerate(directories):
        x = i*PANEL+24
        title = ('Previous drawing', 'Revised drawing')[i] if len(directories) == 2 else 'Current drawing'
        label(image, x, 12, title, '#475d52')
        for text, style, baseline, size, color in [
                ('Étage', 'Bold', 198, 164, '#22221f'),
                ('garage · bagage · passage', 'SemiBold', 269, 30, '#22221f'),
                ('Le premier étage est ouvert.', 'Regular', 334, 26, '#f4f3ef'),
                ('Agence locale · Accéder à la page', 'Medium', 376, 16, '#f4f3ef')]:
            draw_text(image, directory/f'AltertableSansText-{style}.ttf',
                      text, x, baseline, size, color)
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def lowercase_comparison(directories, output):
    width, height = PANEL*len(directories), 555
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
    ImageDraw.Draw(image).rectangle((0, 330*SCALE, width*SCALE, height*SCALE), fill='#202524')
    for i, directory in enumerate(directories):
        x = i*PANEL+24
        title = ('Previous drawing', 'Revised drawing')[i] if len(directories) == 2 else 'Current drawing'
        label(image, x, 12, title, '#475d52')
        for words, style, baseline, size in [
                ('public budget', 'Bold', 90, 60), ('booked rooms', 'Regular', 158, 53),
                ('minimum number', 'Bold', 232, 51), ('access status', 'SemiBold', 302, 45),
                ('weekly delivery', 'Bold', 391, 48), ('jazz festival', 'Regular', 452, 40),
                ('Queue the next export before office hours.', 'Medium', 498, 21),
                ('The team reviewed the monthly budget and fixed six missing invoices.', 'Regular', 535, 14)]:
            ink = '#f4f3ef' if baseline > 330 else '#22221f'
            draw_text(image, directory/f'AltertableSansText-{style}.ttf', words, x, baseline, size, ink)
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def lowercase_family(directory, output):
    styles = ['Text-Light', 'Text-LightItalic', 'Text-Regular', 'Text-Italic',
              'Text-Medium', 'Text-MediumItalic', 'Text-SemiBold', 'Text-SemiBoldItalic',
              'Text-Bold', 'Text-BoldItalic', 'Display-Regular']
    row_height = 222
    width, height = PANEL*2, row_height*6
    image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
    draw = ImageDraw.Draw(image)
    for i, style in enumerate(styles):
        x, y = (i%2)*PANEL, (i//2)*row_height
        name = style.replace('Italic', ' Italic').replace('-', ' ').replace('  ', ' ')
        label(image, x+20, y+7, name, '#475d52')
        draw.rectangle((x*SCALE, (y+123)*SCALE, (x+PANEL)*SCALE-1,
                        (y+row_height)*SCALE-1), fill='#202524')
        path = directory/f'AltertableSans{style}.ttf'
        for words, baseline, size in [
                ('minimum budget · booked rooms', 51, 30),
                ('quick review · staff hours · jazz export', 84, 23),
                ('Please verify the password before your next weekly delivery.', 111, 16),
                ('access status · public queue', 156, 25),
                ('jazz festival · extra pixels · weekly review', 184, 20),
                ('Both managers packed fuzzy velvet jackets for the next trip.', 208, 14)]:
            ink = '#f4f3ef' if baseline > 123 else '#22221f'
            draw_text(image, path, words, x+20, y+baseline, size, ink)
    x, y = PANEL+20, 5*row_height
    label(image, x, y+7, 'Extended Latin in words', '#475d52')
    for words, style, baseline in [
            ('cœur · œuvre · smørrebrød · Straße', 'Regular', 56),
            ('façade · þing · veður · język · łódź', 'Bold', 102),
            ('hôtel · déjà · coöperatie · žluťoučký', 'MediumItalic', 150),
            ('città · maíz · ação · café · île', 'Light', 197)]:
        draw_text(image, directory/f'AltertableSansText-{style}.ttf', words, x, y+baseline, 26)
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


def glyph_sheet(path, output):
    """Render by glyph ID so spaces, marks, alternates and .notdef all get cells."""
    cell, row, cols = 56, 55, 18
    with TTFont(path) as font:
        by_name = {name: cp for cp, name in font.getBestCmap().items()}
        names = font.getGlyphOrder()
        order = sorted(range(len(names)), key=lambda gid: (by_name.get(names[gid], 0x110000), gid))
        width, height = cell*cols, 36 + row*((len(names)+cols-1)//cols)
        image = Image.new('RGB', (width*SCALE, height*SCALE), '#faf9f5')
        draw = ImageDraw.Draw(image)
        small = ImageFont.load_default(size=9*SCALE)
        label(image, 8, 8, font['name'].getDebugName(4) + '  /  ' + font['name'].getDebugName(5), '#28443c')
        face = freetype.Face(str(path))
        face.set_pixel_sizes(0, 30*SCALE)
        for n, gid in enumerate(order):
            name = names[gid]
            cp = by_name.get(name)
            caption = f'{cp:04X}' if cp is not None else name.removeprefix('uni').replace('.pnum', ' pn').replace('.nodot', ' nd')
            x, y = (n%cols)*cell, 36+(n//cols)*row
            face.load_glyph(gid, freetype.FT_LOAD_RENDER)
            bitmap = face.glyph.bitmap
            if bitmap.width and bitmap.rows:
                mask = Image.frombytes('L', (bitmap.pitch, bitmap.rows), bytes(bitmap.buffer))
                mask = mask.crop((0, 0, bitmap.width, bitmap.rows))
                # Center each specimen on its ink, including zero-advance marks.
                image.paste('#1d2422', (int((x+cell/2)*SCALE-bitmap.width/2),
                                        (y+31)*SCALE-face.glyph.bitmap_top), mask)
            draw.text(((x+cell/2)*SCALE, (y+41)*SCALE), caption, anchor='mt',
                      font=small, fill='#596b61')
    image.resize((width, height), Image.Resampling.LANCZOS).save(output)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fonts', type=Path, default=ROOT/'fonts')
    parser.add_argument('--before', type=Path)
    parser.add_argument('--word-before', type=Path, help='compare word spacing with an intermediate proof')
    parser.add_argument('--etage-before', type=Path, help='compare Étage with the preceding drawing')
    parser.add_argument('--lowercase-before', type=Path, help='compare words with the preceding lowercase')
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--atlas', action='store_true', help='also render every glyph in every style')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    directories = [args.before, args.fonts] if args.before else [args.fonts]
    comparison(directories, args.out/'interface.png')
    details(directories, args.out/'details.png')
    word_spacing([args.word_before, args.fonts] if args.word_before else directories, args.out/'word-spacing.png')
    etage([args.etage_before, args.fonts] if args.etage_before else directories, args.out/'etage.png')
    lowercase_comparison([args.lowercase_before, args.fonts] if args.lowercase_before else directories,
                         args.out/'lowercase.png')
    lowercase_family(args.fonts, args.out/'lowercase-words.png')
    if args.atlas:
        atlas = args.out/'glyphs'
        atlas.mkdir(exist_ok=True)
        for path in sorted(args.fonts.glob('*.ttf')):
            glyph_sheet(path, atlas/(path.stem+'.png'))
