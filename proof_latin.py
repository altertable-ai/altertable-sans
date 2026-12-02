"""Shape and render the Latin regression corpus in every released style."""
from pathlib import Path
import unicodedata
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw
from proof_render import draw_text
from sources.font_metadata import VERSION

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'proofs' / f'v{VERSION}'
OUT.mkdir(parents=True, exist_ok=True)
SCALE = 2
regular = ROOT / 'fonts' / 'AltertableSansText-Regular.ttf'


def line(image, path, text, y, size, color='#22221f'):
    draw_text(image, path, text, 32, y, size, color, SCALE)


samples = [
    'ď ť ľ Ľ   Ģ ģ Ķ ķ Ļ ļ Ņ ņ Ŗ ŗ   Ș ș Ț ț',
    'Æ æ Œ œ Ø ø Ð ð Þ þ Đ đ Ħ ħ Ł ł Ŋ ŋ Ŧ ŧ ẞ',
    'Ā ā Ă ă Ą ą Ė ė Ę ę Ğ ğ İ ı Ĳ ĳ ĸ Ŀ ŀ ŉ ſ',
    'Ī ī Į į Ő ő Ű ű Ų ų Ż ż   ¥ ¢ ¤ § ¶ † ‡ ‰ µ ¼ ½ ¾ ª º ¡¿',
    'Cœur, œuvre, smørrebrød. Łódź. İstanbul. Þór. Știință.',
    'Café naïve Ångström  |  ' + unicodedata.normalize('NFD', 'Café naïve Ångström'),
    'q\u0301 x\u0308\u0301 i\u0326\u030b j\u0326\u0301 į\u0301 į\u0307\u0301 A\u0304\u0301',
]
image = Image.new('RGB', (1500*SCALE, 1540*SCALE), '#f5f3ed')
y = 38
for style in ['Regular', 'Bold', 'Italic', 'BoldItalic']:
    path = ROOT / 'fonts' / f'AltertableSansText-{style}.ttf'
    line(image, regular, VERSION + ' / ' + style + ' / Latin and mark proof', y, 18, '#66665e'); y += 47
    for sample in samples:
        line(image, path, sample, y, 30); y += 40
    line(image, path, samples[4], y, 13); y += 44
image.resize((1500,1540), Image.Resampling.LANCZOS).save(OUT / 'latin.png')

paths = sorted((ROOT / 'fonts').glob('*.ttf'))
image = Image.new('RGB', (1500*SCALE, (len(paths)*175+30)*SCALE), 'white')
y = 30
for path in paths:
    line(image, regular, path.stem, y, 16, '#66665e'); y += 40
    line(image, path, samples[0], y, 30); y += 40
    line(image, path, samples[4], y, 24); y += 30
    line(image, path, samples[5] + '  q\u0301 x\u0308\u0301 i\u030b j\u030b', y, 13); y += 65
image.resize((1500,len(paths)*175+30), Image.Resampling.LANCZOS).save(OUT / 'all-styles.png')

# Include historical spellings, combining dotless j, and the micro and ordinal signs in context.
# Skolt Sámi headwords come from GiellaLT. The Ngiemboon weekday is from Unicode CLDR.
# https://github.com/giellalt/lang-sms/blob/main/src/fst/morphology/stems/nouns.lexc
# https://github.com/unicode-org/cldr/blob/main/common/main/nnh.xml
words = [
    'public budget · minimum queue · office hours · jazz festival · weekly export',
    'façade · mañana · però · canción · hôtel · ações · schön · smørrebrød',
    'più · música · coût · grün · český · þing · L’Haÿ-les-Roses · ćwiczyć',
    'ĉambro · ċavetta · čaj · loď · đi · eĥo · ħobż · ĳzer · ĵaŭdo · ȷ̂aŭdo',
    'koń · ziņojums · kůň · ŉ huis · Yolŋu · kōrero · Chosŏn · idő · cœur',
    'świat · ŝipo · şeker · škola · ţară · chuť · Ruoŧŧa · cũ · sūris · fűszer',
    'metų · tŷ · źródło · żaba · žema · gǔdiǎn · dǿma · oraș · viață · Lakȟóta · kỳ',
    'blåbær · pâte · amanhã · frère · fête · Noël · così · día · île · naïve · veður',
    'māja · apă · sąd · ēna · bĕnĕ · gėlė · język · město · ĝardeno · dağ · ġurnata',
    'ģimene · nghĩ · rīts · cĭtŏ · įrašas · ışık · ķirsis · ĸajaĸ · stĺp · ceļš · ľudia',
    'coŀlaborar · łódź · vŕba · kaŗš · řeka · ſummer · ǩiâlǥ · naviǧeei · räǯǯ · käʒʒ',
    'mẁg · gẃraidd · dŵr · sẅíŋtè · là · lápiz · café · Straße · vẽ · 25 µm · 1.º lugar · 1.ª planta',
]
with TTFont(regular) as font:
    lowercase = {chr(cp) for cp in font.getBestCmap() if chr(cp).islower()}
    missing = lowercase - set(''.join(words))
    assert not missing, f'Lowercase forms missing from the word proof: {sorted(missing)}'
panel = 50 + len(words)*32
image = Image.new('RGB', (1100*SCALE, 2*panel*SCALE), '#faf9f5')
ImageDraw.Draw(image).rectangle((0, panel*SCALE, image.width, image.height), fill='#202524')
for index, style in enumerate(('Regular', 'Bold')):
    start = index*panel
    ink = '#f4f3ef' if index else '#22221f'
    path = ROOT/'fonts'/f'AltertableSansText-{style}.ttf'
    line(image, regular, f'Extended lowercase · Text {style} · 24 px', start+25, 14, ink)
    for row, text in enumerate(words):
        line(image, path, text, start+62+32*row, 24, ink)
image.resize((1100, 2*panel), Image.Resampling.LANCZOS).save(OUT/'lowercase-latin.png')
print(OUT)
