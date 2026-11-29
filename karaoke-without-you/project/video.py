"""9:16 karaoke video: lyrics highlighted word by word over the backing track.
Usage: python3 video.py FONT_DIR AUDIO.wav OUT.mp4
"""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD, AUD, OUT = sys.argv[1:4]
W, H, FPS = 1080, 1920, 30
BAR = 3.25; DUR = 83.0
F_LYR = ImageFont.truetype(f'{FD}/Fraunces-normal-600.ttf', 74)
F_NEXT = ImageFont.truetype(f'{FD}/Fraunces-normal-400.ttf', 52)
F_LBL = ImageFont.truetype(f'{FD}/Fraunces-normal-400.ttf', 34)
F_BIG = ImageFont.truetype(f'{FD}/Fraunces-normal-600.ttf', 300)
F_IT = ImageFont.truetype(f'{FD}/Fraunces-italic-400.ttf', 60)

# word timings, seconds from the start of a verse (taken from the on-screen words in the source video)
VERSE = [
    ([("It's", 1.25), ("the", 1.75), ("way", 2.0), ("that", 2.5), ("you're", 3.0), ("holding", 3.5), ("me", 4.25), ("down", 4.75)], 6.0),
    ([("I…", 6.0), ("I", 8.25), ("don't", 8.75), ("know", 9.0), ("what", 9.25), ("I'd", 9.75), ("do", 10.0), ("without", 10.25), ("you", 11.0)], 12.0),
    ([("You're", 12.0), ("everything", 13.0), ("to", 14.25), ("me,", 14.5), ("yeah,", 15.75), ("yeah", 16.5)], 17.75),
    ([("I", 18.75), ("don't", 19.25), ("know", 19.5), ("what", 19.75), ("I'd", 20.0), ("do", 20.5), ("without", 20.75), ("you", 22.0)], 23.0),
]
LINES = []
for v0 in (4 * BAR, 12 * BAR):
    for words, end in VERSE:
        LINES.append(([(w, v0 + t) for w, t in words], v0 + end))

IVORY = (246, 236, 220); AMBER = (240, 178, 92); DIM = (150, 140, 135)

# background: deep plum -> warm amber glow (taken from the warm tones of the source footage)
yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
base = np.zeros((H // 4, W // 4, 3), np.float32)
top = np.array([18, 14, 26], np.float32); bot = np.array([46, 26, 22], np.float32)
g = (yy / (H // 4))[..., None]
base[:] = top * (1 - g) + bot * g

def background(t, energy):
    cx = W / 8 + 60 * np.sin(t * 0.21); cy = H / 8 * 0.9 + 80 * np.cos(t * 0.17)
    d = ((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * 120.0 ** 2)
    glow = np.exp(-d)[..., None] * np.array([150, 80, 30], np.float32) * (0.35 + 0.35 * energy)
    cx2 = W / 8 + 90 * np.cos(t * 0.13); cy2 = H / 4 * 0.85
    d2 = ((xx - cx2) ** 2 + (yy - cy2) ** 2) / (2 * 90.0 ** 2)
    glow += np.exp(-d2)[..., None] * np.array([70, 40, 90], np.float32) * 0.5
    img = np.clip(base + glow, 0, 255).astype(np.uint8)
    return Image.fromarray(img).resize((W, H), Image.BICUBIC)

def section_energy(t):
    b = t / BAR
    if b < 4: return 0.2 + 0.1 * b / 4
    if b < 12: return 0.45
    if b < 20: return 0.8
    return max(0.0, 0.8 - (b - 20) * 0.2)

def wrap(words, font, maxw=920):
    rows, cur = [], []
    for w in words:
        test = ' '.join(x[0] for x in cur + [w])
        if cur and font.getlength(test) > maxw: rows.append(cur); cur = [w]
        else: cur.append(w)
    rows.append(cur); return rows

def draw_line(d, words, t, y, font, active=True, alpha=255):
    rows = wrap(words, font)
    lh = font.size * 1.3
    for r_i, row in enumerate(rows):
        text = ' '.join(w for w, _ in row)
        x = (W - font.getlength(text)) / 2
        for w, wt in row:
            if active:
                k = np.clip((t - wt + 0.08) / 0.18, 0, 1)
                col = tuple(int(IVORY[i] * (1 - k) + AMBER[i] * k) for i in range(3))
            else:
                col = DIM
            d.text((x, y + r_i * lh), w, font=font, fill=col + (alpha,))
            x += font.getlength(w + ' ')
    return len(rows) * lh

proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                         '-i', '-', '-i', AUD, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                         '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)

for fi in range(int(DUR * FPS)):
    t = fi / FPS
    img = background(t, section_energy(t)).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)

    # header
    lbl = 'KARAOKE  ·  MİNUS'
    d.text(((W - F_LBL.getlength(lbl)) / 2, 230), lbl, font=F_LBL, fill=(240, 178, 92, 220))
    d.line([(W / 2 - 60, 290), (W / 2 + 60, 290)], fill=(240, 178, 92, 160), width=2)

    # beat pulse dots (4 per bar)
    beat = t / (BAR / 4); bi = int(beat) % 4; ph = beat - int(beat)
    for k in range(4):
        r = 9 + (6 * (1 - ph) if k == bi else 0)
        a = 230 if k == bi else 70
        cx = W / 2 - 75 + k * 50
        d.ellipse([cx - r, 1650 - r, cx + r, 1650 + r], fill=(240, 178, 92, a))

    # intro: countdown on the last bar before each verse
    for v0 in (4 * BAR, 12 * BAR):
        if v0 - BAR <= t < v0 + 0.2 and t < v0:
            n = 4 - int((t - (v0 - BAR)) / (BAR / 4))
            k = ((t - (v0 - BAR)) / (BAR / 4)) % 1
            a = int(255 * (1 - k) ** 0.7)
            s = str(n)
            d.text(((W - F_BIG.getlength(s)) / 2, 560), s, font=F_BIG, fill=(240, 178, 92, a))
    if t < 3 * BAR:
        a = int(255 * min(1, t / 1.5) * min(1, (3 * BAR - t) / 1.0))
        s = 'Hazırlaş…'
        d.text(((W - F_IT.getlength(s)) / 2, 860), s, font=F_IT, fill=IVORY + (a,))
    if 4 * BAR - 0.01 > t >= 3 * BAR:
        pass

    # lyrics: current line + next line
    cur = None
    for i, (words, end) in enumerate(LINES):
        if words[0][1] - 1.2 <= t < end + 0.3: cur = i
    if cur is not None:
        words, end = LINES[cur]
        fa = int(255 * min(1, (t - (words[0][1] - 1.2)) / 0.35))
        h = draw_line(d, words, t, 820, F_LYR, True, fa)
        if cur + 1 < len(LINES) and LINES[cur + 1][0][0][1] - LINES[cur][1] < 4:
            draw_line(d, LINES[cur + 1][0], t, 820 + h + 60, F_NEXT, False, 200)

    # verse 2 label / outro
    if 20 * BAR <= t:
        a = int(255 * min(1, (t - 20 * BAR) / 1.5) * min(1, (DUR - 0.5 - t) / 2))
        s = 'Sonluq'
        d.text(((W - F_IT.getlength(s)) / 2, 880), s, font=F_IT, fill=IVORY + (max(a, 0),))

    # progress line
    p = t / DUR
    d.line([(140, 1760), (W - 140, 1760)], fill=(255, 255, 255, 50), width=3)
    d.line([(140, 1760), (140 + (W - 280) * p, 1760)], fill=(240, 178, 92, 220), width=3)

    frame = Image.alpha_composite(img, ov).convert('RGB')
    if fi < 15: frame = Image.blend(Image.new('RGB', (W, H)), frame, fi / 15)
    if fi > DUR * FPS - 30: frame = Image.blend(Image.new('RGB', (W, H)), frame, (DUR * FPS - fi) / 30)
    proc.stdin.write(frame.tobytes())
proc.stdin.close(); proc.wait()
