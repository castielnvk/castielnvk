"""VISGLOBAL business cards as editable PowerPoint files.
python3 vizitka.py -> out/VISGLOBAL-vizitka-A.pptx, -B.pptx
Slide = 96 x 56 mm: 90 x 50 mm card + 3 mm bleed on every side. Text stays at least 6 mm inside the cut line."""
import os
from pptx import Presentation
from pptx.util import Mm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
AS = lambda n: os.path.join(HERE, 'assets', n + '.png')
LG = lambda n: os.path.join(HERE, '..', 'final', 'VISGLOBAL-loqo', 'PNG', n + '.png')

INK, GREY, BLUE, GREEN, MINT, WHITE, PALE = (RGBColor.from_string(c) for c in
                                             ('0E1B3D', '5B6678', '123C8C', '13896F', '6FE3C2', 'FFFFFF', 'C9D6EE'))
B = 3  # bleed, mm

PERSON = ('Ad Soyad', 'Vəzifə')
CONTACTS = [('phone', '+994 __ ___ __ __'), ('mail', 'e-poçt ünvanı'), ('insta', '@visglobal.azerbaijan'),
            ('pin', 'Çinar Park Biznes Mərkəzi, Ziya Bünyadov pr., Bakı')]


def text(slide, x, y, w, h, s, size, color, bold=False, font='Inter', align=PP_ALIGN.LEFT, spacing=None):
    tb = slide.shapes.add_textbox(Mm(x), Mm(y), Mm(w), Mm(h))
    tf = tb.text_frame
    tf.word_wrap = False
    tf.auto_size = None
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = s
    r.font.name, r.font.size, r.font.bold, r.font.color.rgb = font, Pt(size), bold, color
    if spacing is not None:
        r.font._element.set('spc', str(spacing))
    return tb


def pic(slide, path, x, y, w=None, h=None):
    return slide.shapes.add_picture(path, Mm(x), Mm(y), Mm(w) if w else None, Mm(h) if h else None)


def new_deck():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Mm(90 + 2 * B), Mm(50 + 2 * B)
    return prs


def back_side(s, dark):
    """Name, title and contact rows. Card coordinates (0,0 = top-left of the trimmed card)."""
    X = lambda v: v + B
    name_c, title_c, txt_c = (WHITE, MINT, PALE) if dark else (INK, GREEN, GREY)
    text(s, X(7), X(7), 60, 6, PERSON[0], 12, name_c, bold=True, font='Inter Display')
    text(s, X(7), X(13.2), 60, 4, PERSON[1], 7.5, title_c, bold=True)
    pic(s, LG('visglobal-ikon-tund-fon' if dark else 'visglobal-ikon-reng'), X(72), X(5), w=12)
    y = 24.5
    for icon, value in CONTACTS:
        pic(s, AS(f'ic-{icon}-{"mint" if dark else "blue"}'), X(7), X(y), w=3, h=3)
        text(s, X(12), X(y - .5), 68, 4, value, 7, txt_c)
        y += 4.9


def card_a():
    prs = new_deck()
    blank = prs.slide_layouts[6]
    f = prs.slides.add_slide(blank)  # front: dark, centred logo
    pic(f, AS('card-dark'), 0, 0, 90 + 2 * B, 50 + 2 * B)
    w = 40
    pic(f, LG('visglobal-saquli-tund-fon'), (90 + 2 * B - w) / 2, (50 + 2 * B - w * 2403 / 3000) / 2, w=w)
    b = prs.slides.add_slide(blank)  # back: white, details
    pic(b, AS('card-light'), 0, 0, 90 + 2 * B, 50 + 2 * B)
    back_side(b, dark=False)
    prs.save(os.path.join(OUT, 'VISGLOBAL-vizitka-A.pptx'))


def card_b():
    prs = new_deck()
    blank = prs.slide_layouts[6]
    f = prs.slides.add_slide(blank)  # front: light, horizontal logo + line
    pic(f, AS('card-light-v'), 0, 0, 90 + 2 * B, 50 + 2 * B)
    pic(f, LG('visglobal-ufuqi-reng'), B + 7, B + 13, w=50)
    text(f, B + 8.4, B + 33, 70, 4, 'ABŞ · BÖYÜK BRİTANİYA · ŞENGEN', 6.3, BLUE, bold=True, spacing=120)
    text(f, B + 8.4, B + 37.5, 70, 4, 'Viza müraciətlərinə dəstək', 7, GREY)
    b = prs.slides.add_slide(blank)  # back: dark, details
    pic(b, AS('card-dark-plain'), 0, 0, 90 + 2 * B, 50 + 2 * B)
    back_side(b, dark=True)
    prs.save(os.path.join(OUT, 'VISGLOBAL-vizitka-B.pptx'))


card_a()
card_b()
print('ok')
