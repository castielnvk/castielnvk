from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import sys
S = "/tmp/claude-0/s/327832765798/scratchpad/"
OUT = "/workspace/castielnvk/seher-plaska/"
L = "/workspace/castielnvk/logos/individual/"
W, H = 1920, 1080
F7, F5 = S + "f/Montserrat-700.ttf", S + "f/Montserrat-500.ttf"

orig = Image.open(S + "plaska.png").convert("RGBA")

def icon(x0, x1, y0=164, y1=202):
    box = orig.crop((x0 - 2, y0, x1 + 2, y1))
    g = box.getchannel("G")
    bg = min(v for v, a in zip(g.get_flattened_data(), box.getchannel("A").get_flattened_data()) if a == 255) + 6
    a = g.point(lambda v: max(0, min(255, int((v - bg) * 255 / (255 - bg)))))
    a = ImageChops.multiply(a, box.getchannel("A"))
    out = Image.new("RGBA", box.size, (255, 255, 255, 0)); out.putalpha(a)
    return out.crop(out.getbbox())

def yt_icon(h=96):
    w = round(h * 1.42)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), round(h * 0.28), fill=(255, 255, 255, 255))
    cx, cy, r = w / 2 + h * 0.04, h / 2, h * 0.22
    d.polygon([(cx - r * 0.8, cy - r), (cx - r * 0.8, cy + r), (cx + r, cy)], fill=(0, 0, 0, 0))
    return im

ICONS = [icon(*r) for r in [(253, 280), (482, 507), (722, 745), (891, 910), (1053, 1065)]] + [yt_icon()]
LABELS = ["(099) 301 10 33", "(099) 800 10 33", "arazfm.az", "arazfm.az", "Araz Fm", "@araz-fm"]

def grad(w, h, c0, c1, vertical=False):
    g = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(g)
    n = h if vertical else w
    for i in range(n):
        t = i / max(1, n - 1)
        c = tuple(int(c0[k] + (c1[k] - c0[k]) * t) for k in range(3)) + (255,)
        d.line([(0, i), (w, i)] if vertical else [(i, 0), (i, h)], fill=c)
    return g

def rmask(w, h, r, corners=(True, True, True, True)):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255, corners=corners)
    return m

def place(canvas, img, xy, mask=None):
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    if mask is not None:
        img = img.copy(); img.putalpha(ImageChops.multiply(img.getchannel("A"), mask))
    lay.paste(img, xy)
    canvas.alpha_composite(lay)

# ---- geometry ----
X0, X1 = 186, 1450           # whole plate; right side (to 1824) kept free for the sponsor
TILE_W = 170
BX = X0 + TILE_W + 10        # bar left
BAR_Y, BAR_H = 808, 104   # plate bottom at y=958 so it is not cut off
STR_Y, STR_H = BAR_Y + BAR_H + 6, 40
BOT = STR_Y + STR_H

def build(with_text=None):
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # soft shadow
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((X0 + 8, BAR_Y + 16, X1 - 8, BOT + 12), 26, fill=(25, 0, 70, 120))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    # Araz tile
    tw, th = TILE_W, BOT - BAR_Y
    place(c, grad(tw, th, (138, 80, 255), (84, 14, 230), vertical=True), (X0, BAR_Y), rmask(tw, th, 24))
    lg = Image.open(L + "araz-radio_white.png").convert("RGBA")
    lw = 138; lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
    c.alpha_composite(lg, (X0 + (tw - lw) // 2, BAR_Y + (th - lg.height) // 2))
    # main bar
    bw = X1 - BX
    bar = grad(bw, BAR_H, (98, 20, 255), (140, 78, 255))
    sheen = Image.new("RGBA", (bw, BAR_H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sheen)
    for yy in range(BAR_H // 2):
        sd.line((0, yy, bw, yy), fill=(255, 255, 255, int(22 * (1 - yy / (BAR_H / 2)))))
    for k in range(3):  # subtle diagonal light stripes at right
        x = bw - 560 + k * 70
        sd.polygon([(x, 0), (x + 34, 0), (x - 26, BAR_H), (x - 60, BAR_H)], fill=(255, 255, 255, 14))
    sd.line((0, 1, bw, 1), fill=(255, 255, 255, 70), width=2)
    bar.alpha_composite(sheen)
    place(c, bar, (BX, BAR_Y), rmask(bw, BAR_H, 24, corners=(False, True, False, False)))
    # contact strip
    st = grad(bw, STR_H, (58, 10, 170), (78, 28, 200))
    place(c, st, (BX, STR_Y), rmask(bw, STR_H, 24, corners=(False, False, True, False)))
    d = ImageDraw.Draw(c); f = ImageFont.truetype(F5, 20)
    x = BX + 30
    for ic, lab in zip(ICONS, LABELS):
        ic2 = ic.resize((round(ic.width * 22 / ic.height), 22), Image.LANCZOS)
        c.alpha_composite(ic2, (x, STR_Y + (STR_H - 22) // 2)); x += ic2.width + 8
        bb = d.textbbox((0, 0), lab, font=f)
        d.text((x, STR_Y + (STR_H - (bb[3] - bb[1])) // 2 - bb[1]), lab, font=f, fill=(236, 228, 255))
        x += bb[2] + 24
    global STRIP_END; STRIP_END = x - 24
    # yellow "MÖVZU" tab
    ft = ImageFont.truetype(F7, 20); lab = "MÖVZU"
    bb = d.textbbox((0, 0), lab, font=ft, )
    pw = bb[2] + 36; px, py, ph = BX + 30, BAR_Y - 16, 34
    d.rounded_rectangle((px, py, px + pw, py + ph), 17, fill=(255, 242, 0))
    d.text((px + 18, py + (ph - (bb[3] - bb[1])) // 2 - bb[1]), lab, font=ft, fill=(52, 8, 150))
    # programme logo, popping slightly above the bar
    pl = Image.open(L + "100-seher-sousu.png").convert("RGBA")
    lx, ly = X1 - pl.width - 22, BAR_Y - 22
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); glow.paste((30, 0, 80, 110), (lx, ly + 6), pl)
    c.alpha_composite(glow.filter(ImageFilter.GaussianBlur(8)))
    c.alpha_composite(pl, (lx, ly))
    if with_text:
        fz = ImageFont.truetype(F7, 40)
        bb = d.textbbox((0, 0), with_text, font=fz)
        ty = BAR_Y + 8 + (BAR_H - 8 - (bb[3] - bb[1])) // 2 - bb[1]
        d.text((BX + 32, ty + 3), with_text, font=fz, fill=(30, 0, 80, 130))
        d.text((BX + 30, ty), with_text, font=fz, fill="white")
    return c

plate = build()
plate.save(OUT + "seher_plaska_v4.png")
# preview
bg = Image.new("RGBA", (W, H)); dd = ImageDraw.Draw(bg)
for y in range(H): dd.line([(0, y), (W, y)], fill=(70 + 40 * y // H, 62 + 30 * y // H, 58 + 25 * y // H, 255))
dd.ellipse((560, 120, 1360, 1300), fill=(150, 120, 105, 255)); bg = bg.filter(ImageFilter.GaussianBlur(40))
bg.alpha_composite(build("Sizcə, ən yaxşı hədiyyə nədir?"))
bg.convert("RGB").save(OUT + "seher_plaska_v4_onizleme.png")
print("strip end x:", x) if False else None
print("strip end:", STRIP_END, "text box:", BX + 30, 870, X1 - 190 - (BX + 30), 62)
