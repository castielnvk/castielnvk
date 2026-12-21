"""VISGLOBAL final logo (V monogram) -> raw SVG files with outlined text.

python3 make_svgs.py  -> writes svg-raw/*.svg ; then `node finalize.js` fits viewBoxes and exports SVG/PNG/PDF.
"""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'svg-raw')
os.makedirs(OUT, exist_ok=True)

FONT = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
BLUE, GREEN, MINT = '#123C8C', '#13896F', '#6FE3C2'
PLANE = ('M21 0c0-1.6-1.3-2.6-3-2.6H6L-5-19h-5l5.5 16.4H-12L-16-8h-4l2.5 8-2.5 8h4l4-5.4h7'
         'L-10 19h5L6 2.6h12c1.7 0 3-1 3-2.6z')

FS = 100            # wordmark font size (user units)
TRACK = -0.02 * FS  # letter-spacing used in the approved design
ICON = 2.4 * FS     # icon box height in horizontal lockup (icon viewBox is 200 units)
GAP = 0.28 * FS

tt = TTFont(FONT)
gs = tt.getGlyphSet()
upm = tt['head'].unitsPerEm
blob = hb.Blob.from_file_path(FONT)
hbfont = hb.Font(hb.Face(blob))


def text_paths(parts, x0, baseline):
    """parts: [(text, colour)]. Returns (svg, advance). Kerned with HarfBuzz, tracking applied."""
    s = FS / upm
    full = ''.join(t for t, _ in parts)
    buf = hb.Buffer()
    buf.add_str(full)
    buf.guess_segment_properties()
    hb.shape(hbfont, buf, {})
    colours = [c for t, c in parts for _ in t]
    x = x0
    out = []
    for info, pos, col in zip(buf.glyph_infos, buf.glyph_positions, colours):
        name = tt.getGlyphName(info.codepoint)
        pen = SVGPathPen(gs)
        gs[name].draw(TransformPen(pen, (s, 0, 0, -s, x + pos.x_offset * s, baseline - pos.y_offset * s)))
        d = pen.getCommands()
        if d:
            out.append(f'<path d="{d}" fill="{col}"/>')
        x += pos.x_advance * s + TRACK
    return '\n'.join(out), x - x0 - TRACK


def icon(cols, uid):
    """V monogram in its own 200x200 space centred on 0,0. Cut-outs are masks, so the file stays transparent."""
    a, b, lines_op = cols['a'], cols['b'], cols.get('lines_op', '.28')
    paint = f'url(#g{uid})' if a != b else a
    grad = (f'<linearGradient id="g{uid}" gradientUnits="userSpaceOnUse" x1="-60" y1="-60" x2="70" y2="60">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>') if a != b else ''
    return f'''<defs>{grad}
  <mask id="mg{uid}" maskUnits="userSpaceOnUse" x="-110" y="-110" width="220" height="220">
    <rect x="-110" y="-110" width="220" height="220" fill="#fff"/>
    <line x1="-50" y1="-50" x2="-6" y2="50" stroke="#000" stroke-width="34" stroke-linecap="round"/>
    <path d="M-6 50Q18-14 46-40" fill="none" stroke="#000" stroke-width="28" stroke-linecap="round"/>
    <path d="{PLANE}" transform="translate(62 -55) rotate(-43) scale(1.2)" fill="#000" stroke="#000" stroke-width="8"/>
  </mask>
  <mask id="mv{uid}" maskUnits="userSpaceOnUse" x="-110" y="-110" width="220" height="220">
    <rect x="-110" y="-110" width="220" height="220" fill="#fff"/>
    <path d="{PLANE}" transform="translate(62 -55) rotate(-43) scale(1.2)" fill="#000" stroke="#000" stroke-width="8"/>
  </mask></defs>
  <g mask="url(#mg{uid})" fill="none" stroke="{paint}" stroke-opacity="{lines_op}" stroke-width="3">
    <circle r="80"/><ellipse rx="36" ry="80"/><line x1="-80" x2="80"/>
  </g>
  <g mask="url(#mv{uid})">
    <line x1="-50" y1="-50" x2="-6" y2="50" stroke="{paint}" stroke-width="24" stroke-linecap="round"/>
    <path d="M-6 50Q18-14 46-40" fill="none" stroke="{paint}" stroke-width="16" stroke-linecap="round"/>
  </g>
  <path d="{PLANE}" transform="translate(62 -55) rotate(-43) scale(1.2)" fill="{b}"/>'''


SCHEMES = {
    'reng':     {'a': BLUE, 'b': GREEN, 't1': BLUE, 't2': GREEN},          # colour, for light backgrounds
    'tund-fon': {'a': '#FFFFFF', 'b': MINT, 't1': '#FFFFFF', 't2': MINT},  # colour, for dark backgrounds
    'ag':       {'a': '#FFFFFF', 'b': '#FFFFFF', 't1': '#FFFFFF', 't2': '#FFFFFF'},
    'qara':     {'a': '#000000', 'b': '#000000', 't1': '#000000', 't2': '#000000'},
}

# Inter line box centre -> baseline offset (line-height 1, as in the approved preview)
BASE_FROM_CENTRE = 0.363 * FS


def write(name, body):
    with open(os.path.join(OUT, name + '.svg'), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-400 -400 2000 1000"><g id="all">{body}</g></svg>')


for key, c in SCHEMES.items():
    parts = [('vis', c['t1']), ('global', c['t2'])]
    k = ICON / 200
    # horizontal: icon left, wordmark right, vertically centred like the preview
    wm, adv = text_paths(parts, ICON / 2 + GAP, BASE_FROM_CENTRE)
    write(f'visglobal-ufuqi-{key}', f'<g transform="scale({k})">{icon(c, "h" + key)}</g>{wm}')
    # vertical: icon above, wordmark centred below
    _, adv = text_paths(parts, 0, 0)
    vk = 2.0 * FS / 200
    wm, _ = text_paths(parts, -adv / 2, 1.0 * FS + 0.36 * FS + 0.73 * FS)
    write(f'visglobal-saquli-{key}', f'<g transform="scale({vk})">{icon(c, "v" + key)}</g>{wm}')
    # icon only
    write(f'visglobal-ikon-{key}', icon(c, 'i' + key))
    # wordmark only
    wm, _ = text_paths(parts, 0, 0)
    write(f'visglobal-yazi-{key}', wm)

print(sorted(os.listdir(OUT)))
