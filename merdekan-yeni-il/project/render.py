"""Frame renderer: composites the 1080x1920 Reel and pipes raw frames to ffmpeg.
usage: python3 render.py OUT.mp4 [t0 t1]   (optional range for previews)"""
import sys, os, subprocess, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
from timeline import SHOTS, SRC, DUR

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, "fonts")
WD, HT, FPS = 1080, 1920, 30
NAVY = np.array([12, 20, 52], np.float32)
NAVY2 = np.array([30, 16, 58], np.float32)
GOLD = (236, 197, 105)
RED = (206, 32, 57)
WHITE = (255, 255, 255)

LAYOUT = {
    "single": [(40, 300, 1000, 1000)],
    "stacked": [(40, 285, 1000, 600), (40, 915, 1000, 600)],
    "tall": [(130, 290, 820, 1025)],
    "end": [(160, 330, 760, 760)],
    "big": [(40, 290, 1000, 1250)],
    "stacked_full": [(40, 285, 1000, 680), (40, 995, 1000, 680)],
}
TEXT_Y = {"big": 1600, "stacked_full": 1700, "single": 1345, "stacked": 1560, "tall": 1370, "end": 1250}

def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

def ease_out(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def ease_io(x):
    x = min(max(x, 0.0), 1.0); return 3 * x * x - 2 * x * x * x

# ---------------------------------------------------------------- text sprites
def text_sprite(txt, fnt, color, tracking=0, shadow=10, maxw=980):
    size = fnt.size
    while True:
        # measure with tracking
        widths = [fnt.getlength(c) for c in txt]
        tw = sum(widths) + tracking * (len(txt) - 1)
        if tw <= maxw or size < 30: break
        size = int(size * 0.94); fnt = ImageFont.truetype(fnt.path, size)
    asc, desc = fnt.getmetrics()
    pad = 30
    im = Image.new("RGBA", (int(tw) + 2 * pad, asc + desc + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pad
    for c, w in zip(txt, widths):
        d.text((x, pad), c, font=fnt, fill=color + (255,))
        x += w + tracking
    a = np.array(im).astype(np.float32) / 255.0
    if shadow:
        al = a[..., 3]
        sh = cv2.GaussianBlur(al, (0, 0), shadow) * 0.55
        sh = np.roll(sh, 6, axis=0)
        out = np.zeros_like(a)
        out[..., :3] = a[..., :3] * al[..., None]
        outa = al + sh * (1 - al)
        out[..., :3] = a[..., :3] * (al / np.maximum(outa, 1e-6))[..., None]
        out[..., 3] = outa
        a = out
    return a  # float RGBA, straight alpha

def blit(canvas, spr, cx, cy, alpha=1.0, scale=1.0):
    """canvas float32 HxWx3 (0-255). spr float RGBA. centered at (cx, cy)."""
    if alpha <= 0.003: return
    if abs(scale - 1) > 1e-3:
        spr = cv2.resize(spr, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = spr.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(WD, x0 + w), min(HT, y0 + h)
    if xa >= xb or ya >= yb: return
    s = spr[ya - y0:yb - y0, xa - x0:xb - x0]
    al = s[..., 3:4] * alpha
    reg = canvas[ya:yb, xa:xb]
    reg[:] = reg * (1 - al) + s[..., :3] * 255.0 * al

def star_points(cx, cy, r_out, r_in, rot=0.0, n=5):
    pts = []
    for k in range(2 * n):
        r = r_out if k % 2 == 0 else r_in
        a = -math.pi / 2 + rot + k * math.pi / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return np.array(pts, np.float32)

# ---------------------------------------------------------------- static assets
def make_bg():
    y = np.linspace(0, 1, HT, dtype=np.float32)[:, None, None]
    bg = NAVY[None, None] * (1 - y) + NAVY2[None, None] * y
    bg = np.repeat(bg, WD, axis=1)
    return bg

BG = make_bg()
yy, xx = np.mgrid[0:HT, 0:WD].astype(np.float32)
VIGN = (1 - 0.35 * (((xx - WD / 2) / (WD * 0.75)) ** 2 + ((yy - HT / 2) / (HT * 0.7)) ** 2)).clip(0.55, 1)[..., None]
del yy, xx

def glow_sprite(r, color, strength):
    s = 2 * r
    g = np.zeros((s, s, 4), np.float32)
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    d = np.sqrt((xx - r) ** 2 + (yy - r) ** 2) / r
    g[..., 3] = np.clip(1 - d, 0, 1) ** 2 * strength
    g[..., :3] = np.array(color, np.float32) / 255
    return g
GLOW_G = glow_sprite(520, GOLD, 0.22)
GLOW_R = glow_sprite(560, RED, 0.20)

def star_outline_sprite(R, width, color, alpha):
    s = int(R * 2.3)
    im = np.zeros((s, s), np.uint8)
    pts = star_points(s / 2, s / 2, R, R * 0.45)
    cv2.polylines(im, [np.round(pts * 4).astype(np.int32)], True, 255, width, cv2.LINE_AA, shift=2)
    spr = np.zeros((s, s, 4), np.float32)
    spr[..., :3] = np.array(color, np.float32) / 255
    spr[..., 3] = im.astype(np.float32) / 255 * alpha
    return spr
BIGSTARS = [  # sprite, x, y, base rot, spin deg/s
    (star_outline_sprite(300, 5, GOLD, 0.16), 960, 120, 10, 4),
    (star_outline_sprite(230, 4, GOLD, 0.12), 90, 1700, -8, -5),
    (star_outline_sprite(140, 4, RED, 0.20), 1010, 1610, 20, 7),
]

def small_star(R, color):
    s = int(R * 2.4)
    im = np.zeros((s * 4, s * 4), np.uint8)
    pts = star_points(s * 2, s * 2, R * 4, R * 4 * 0.45)
    cv2.fillPoly(im, [np.round(pts).astype(np.int32)], 255, cv2.LINE_AA)
    im = cv2.resize(im, (s, s), interpolation=cv2.INTER_AREA)
    spr = np.zeros((s, s, 4), np.float32)
    spr[..., :3] = np.array(color, np.float32) / 255
    spr[..., 3] = im / 255.0
    return spr
SSTAR = small_star(16, GOLD)

NAME_TOP = "Valideyn himayəsindən məhrum olmuş uşaqlar üçün"
NAME_MAIN = "2 NÖMRƏLİ ÜMUMİ ORTA İNTERNAT MƏKTƏBİ"
HEADER_TOP = text_sprite(NAME_TOP, font("Montserrat_600SemiBold.ttf", 29), (238, 232, 245), tracking=1, shadow=5, maxw=900)
HEADER = text_sprite(NAME_MAIN, font("Montserrat_800ExtraBold.ttf", 36), GOLD, tracking=4, shadow=6, maxw=900)
HEADER_Y = 205

# ---------------------------------------------------------------- footage
class Clip:
    cache = {}
    @staticmethod
    def frames(clip, start, dur):
        key = (clip, round(start, 3), round(dur, 3))
        if key in Clip.cache: return Clip.cache[key]
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", SRC[clip], "-t", f"{dur + 0.2:.3f}",
                              "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             capture_output=True).stdout
        arr = np.frombuffer(raw, np.uint8).reshape(-1, 464, 832, 3)
        Clip.cache = {key: arr}  # keep only the latest few
        return arr

def grade(img):
    f = img.astype(np.float32)
    lum = f.mean(axis=2, keepdims=True)
    f = lum + (f - lum) * 1.07           # gentle saturation
    f = (f - 128) * 1.05 + 126           # gentle contrast
    return np.clip(f, 0, 255)

def interp_keys(keys, u):
    if u <= keys[0][0]: return keys[0][1:]
    for a, b in zip(keys, keys[1:]):
        if u <= b[0]:
            p = (u - a[0]) / (b[0] - a[0])
            return tuple(a[i] + (b[i] - a[i]) * p for i in range(1, 4))
    return keys[-1][1:]

def crop_content(frame, cx, cy, h, w_out, h_out, zoom=1.0):
    h = h / zoom
    w = h * w_out / h_out
    if w > 832:
        w = 832; h = w * h_out / w_out
    cx = min(max(cx, w / 2), 832 - w / 2)
    cy = min(max(cy, h / 2), 464 - h / 2)
    M = np.array([[w_out / w, 0, -(cx - w / 2) * w_out / w], [0, h_out / h, -(cy - h / 2) * h_out / h]], np.float32)
    out = cv2.warpAffine(frame, M, (w_out, h_out), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT)
    out = grade(out)
    bl = cv2.GaussianBlur(out, (0, 0), 1.4)
    out = np.clip(out + (out - bl) * 0.45, 0, 255)
    return out

# ---------------------------------------------------------------- text blocks
def build_text_blocks():
    blocks = []
    for i, s in enumerate(SHOTS):
        if "text" in s:
            end = s["T"][1]
            j = i + 1
            while j < len(SHOTS) and SHOTS[j].get("keep_text"):
                end = SHOTS[j]["T"][1]; j += 1
            blocks.append(dict(start=s["T"][0], end=end, layout=s["layout"], spec=s["text"]))
    PF = "PlayfairDisplay_900Black_Italic.ttf"
    for b in blocks:
        sp = b["spec"]; k = sp["kind"]
        lines = []
        if k == "title":
            lines.append(("big", text_sprite(sp["big"], font(PF, 165), WHITE, shadow=12)))
            lines.append(("gold", text_sprite(sp["gold"], font(PF, 125), GOLD, shadow=12)))
        elif k == "label":
            lines.append(("label", text_sprite(sp["small"], font("Montserrat_800ExtraBold.ttf", 34), WHITE, tracking=8, shadow=0)))
            lines.append(("big", text_sprite(sp["big"], font(PF, 120), WHITE, shadow=10)))
        elif k == "line":
            lines.append(("big", text_sprite(sp["big"], font(PF, 96), WHITE, shadow=10)))
            lines.append(("gold", text_sprite(sp["gold"], font(PF, 104), GOLD, shadow=10)))
        elif k == "end":
            lines.append(("big", text_sprite(sp["big"], font(PF, 140), WHITE, shadow=12)))
            lines.append(("gold", text_sprite(sp["gold"], font(PF, 160), GOLD, shadow=12)))
            lines.append(("small", text_sprite(NAME_TOP, font("Montserrat_600SemiBold.ttf", 31), WHITE, tracking=1, shadow=6, maxw=940)))
            lines.append(("small2", text_sprite(NAME_MAIN, font("Montserrat_800ExtraBold.ttf", 38), GOLD, tracking=4, shadow=6, maxw=940)))
        b["lines"] = lines
    return blocks
BLOCKS = build_text_blocks()

def draw_text(canvas, T):
    for b in BLOCKS:
        if not (b["start"] <= T < b["end"]): continue
        u = T - b["start"] - (0.12 if b["spec"]["kind"] != "end" else 0.9)
        out_a = 1.0 if b["end"] >= DUR - 0.01 else ease_io((b["end"] - T) / 0.22)
        y = TEXT_Y[b["layout"]]
        for idx, (role, spr) in enumerate(b["lines"]):
            v = u - idx * 0.14
            p = ease_out(v / 0.42)
            if v <= 0: y += spr.shape[0] - 50; continue
            h = spr.shape[0]
            cy = y + h / 2 - 30
            if role == "label":
                # red bar behind the small label
                bw, bh = spr.shape[1] - 30, 58
                wgrow = ease_out(v / 0.3)
                x0 = int(WD / 2 - bw / 2 * wgrow); x1 = int(WD / 2 + bw / 2 * wgrow)
                y0 = int(cy - bh / 2 + 2); y1 = y0 + bh
                if x1 > x0:
                    reg = canvas[y0:y1, x0:x1]
                    reg[:] = reg * (1 - 0.95 * out_a) + np.array(RED, np.float32) * 0.95 * out_a
                blit(canvas, spr, WD / 2, cy + (1 - p) * 20, alpha=p * out_a)
                y += bh + 26
                continue
            if role in ("small", "small2"): cy += 45
            sc = 1.0
            if b["spec"]["kind"] == "title": sc = 1.18 - 0.18 * p
            blit(canvas, spr, WD / 2, cy + (1 - p) * 46, alpha=p * out_a, scale=sc)
            if role == "gold" and b["spec"]["kind"] in ("line", "title", "end"):
                # gold rule drawing out under the gold line
                q = ease_out((v - 0.25) / 0.45)
                if q > 0:
                    lw = int((spr.shape[1] - 120) * q * 0.6)
                    ly = int(cy + h / 2 - 34)
                    if lw > 2:
                        x0 = WD // 2 - lw // 2
                        reg = canvas[ly:ly + 5, x0:x0 + lw]
                        reg[:] = reg * (1 - out_a) + np.array(GOLD, np.float32) * out_a
                        blit(canvas, SSTAR, x0 - 22, ly + 2, alpha=out_a * q, scale=0.6)
                        blit(canvas, SSTAR, x0 + lw + 22, ly + 2, alpha=out_a * q, scale=0.6)
            y += h - (40 if role == "small" else 85 if b["spec"]["kind"] in ("title", "end") else 48)

# ---------------------------------------------------------------- frame
def shot_at(T):
    for i, s in enumerate(SHOTS):
        if s["T"][0] <= T < s["T"][1]: return i
    return len(SHOTS) - 1

def window_frame(canvas, rect, alpha=1.0):
    x, y, w, h = rect
    # soft shadow
    pad = 40
    sh = np.zeros((h + 2 * pad, w + 2 * pad), np.float32)
    sh[pad + 14:pad + h + 14, pad:pad + w] = 1
    sh = cv2.GaussianBlur(sh, (0, 0), 18) * 0.6 * alpha
    ya, yb = max(0, y - pad), min(HT, y + h + pad)
    xa, xb = max(0, x - pad), min(WD, x + w + pad)
    if xb <= xa or yb <= ya: return
    s = sh[ya - (y - pad):yb - (y - pad), xa - (x - pad):xb - (x - pad)][..., None]
    canvas[ya:yb, xa:xb] *= (1 - s)
    # outer thin gold line (double frame)
    g = np.array(GOLD, np.float32)
    o = 14
    for (a0, a1, b0, b1) in ((y - o, y - o + 2, x - o, x + w + o), (y + h + o - 2, y + h + o, x - o, x + w + o),
                             (y - o, y + h + o, x - o, x - o + 2), (y - o, y + h + o, x + w + o - 2, x + w + o)):
        a0, a1, b0, b1 = max(0, a0), min(HT, a1), max(0, b0), min(WD, b1)
        if a1 <= a0 or b1 <= b0: continue
        canvas[a0:a1, b0:b1] = canvas[a0:a1, b0:b1] * (1 - 0.55 * alpha) + g * 0.55 * alpha

def put(canvas, img, x, y, alpha=1.0, mask=None):
    h, w = img.shape[:2]
    xa, ya, xb, yb = max(0, x), max(0, y), min(WD, x + w), min(HT, y + h)
    if xa >= xb or ya >= yb: return
    sub = img[ya - y:yb - y, xa - x:xb - x]
    if mask is None and alpha >= 0.999:
        canvas[ya:yb, xa:xb] = sub; return
    a = alpha if mask is None else (mask[ya - y:yb - y, xa - x:xb - x][..., None] * alpha)
    canvas[ya:yb, xa:xb] = canvas[ya:yb, xa:xb] * (1 - a) + sub * a

def gold_border(canvas, rect, t=5, alpha=1.0):
    x, y, w, h = rect
    g = np.array(GOLD, np.float32)
    for (a0, a1, b0, b1) in ((y - t, y, x - t, x + w + t), (y + h, y + h + t, x - t, x + w + t),
                             (y, y + h, x - t, x), (y, y + h, x + w, x + w + t)):
        a0, a1, b0, b1 = max(0, a0), min(HT, a1), max(0, b0), min(WD, b1)
        if a1 <= a0 or b1 <= b0: continue
        canvas[a0:a1, b0:b1] = canvas[a0:a1, b0:b1] * (1 - alpha) + g * alpha

LAST = {}  # shot index -> list of last content images

def render_frame(T, frames_by_win):
    si = shot_at(T); s = SHOTS[si]
    u = T - s["T"][0]
    dur = s["T"][1] - s["T"][0]
    canvas = BG.copy()
    lay = s["layout"]
    rects = LAYOUT[lay]

    # content images
    contents = []
    for wi, win in enumerate(s["wins"]):
        x, y, w, h = rects[wi]
        arr = frames_by_win[wi]
        uu = u
        if lay == "end":
            uu = min(u, 0.55)
        fi = min(len(arr) - 1, int(round(uu * FPS)))
        cx, cy, ch = interp_keys(win["keys"], uu)
        zoom = 1.0
        if s["trans"] == "zoom" and u < 0.35:
            zoom = 1.0 + 0.16 * (1 - ease_out(u / 0.35))
        if s.get("kb"):
            zoom *= 1 + s["kb"] * u / dur
        contents.append(crop_content(arr[fi], cx, cy, ch, w, h, zoom))

    # background: blurred tinted footage from window 0 + glows + big stars
    small = cv2.resize(contents[0], (27, 48), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), 3)
    bgf = cv2.resize(small, (WD, HT), interpolation=cv2.INTER_CUBIC)
    canvas = canvas * 0.72 + (bgf * 0.55 + NAVY * 0.45) * 0.28
    blit(canvas, GLOW_G, 900 + 60 * math.sin(T * 0.4), 260 + 40 * math.cos(T * 0.3))
    blit(canvas, GLOW_R, 150 + 50 * math.cos(T * 0.35), 1650 + 40 * math.sin(T * 0.25))
    for spr, sx, sy, r0, spin in BIGSTARS:
        ang = r0 + spin * T
        M = cv2.getRotationMatrix2D((spr.shape[1] / 2, spr.shape[0] / 2), ang, 1.0)
        rs = cv2.warpAffine(spr, M, (spr.shape[1], spr.shape[0]), flags=cv2.INTER_LINEAR)
        blit(canvas, rs, sx, sy)
    canvas *= VIGN

    # header
    hdr_a = 1.0
    if lay == "end": hdr_a = 1 - ease_io(u / 0.4)
    if T < 0.5: hdr_a = ease_out(T / 0.5)
    blit(canvas, HEADER_TOP, WD / 2, HEADER_Y - 46, alpha=hdr_a)
    blit(canvas, HEADER, WD / 2, HEADER_Y, alpha=hdr_a)
    if hdr_a > 0:
        hw = HEADER.shape[1] / 2 + 10
        blit(canvas, SSTAR, WD / 2 - hw, HEADER_Y - 2, alpha=hdr_a, scale=0.75)
        blit(canvas, SSTAR, WD / 2 + hw, HEADER_Y - 2, alpha=hdr_a, scale=0.75)

    if lay == "end":
        render_end(canvas, s, u, contents[0])
    else:
        prev = LAST.get(si - 1)
        prev_rects = LAYOUT[SHOTS[si - 1]["layout"]] if si > 0 else []
        for wi, img in enumerate(contents):
            x, y, w, h = rects[wi]
            tr = s["trans"]
            if tr == "slide" and u < 0.4:
                p = ease_out(u / 0.4)
                dx = int((1 - p) * (WD + 60) * (-1 if wi == 0 else 1))
                window_frame(canvas, (x + dx, y, w, h))
                put(canvas, img, x + dx, y)
                gold_border(canvas, (x + dx, y, w, h))
            elif tr == "push" and u < 0.28 and prev is not None and prev_rects and tuple(prev_rects[0][2:]) == (w, h):
                p = ease_io(u / 0.28)
                off = int(p * w)
                window_frame(canvas, rects[wi])
                old = prev[0]
                comp = np.concatenate([old, img], axis=1)[:, off:off + w]
                k = int(1 + 60 * math.sin(math.pi * p))
                if k > 2: comp = cv2.blur(comp, (k, 1))
                put(canvas, comp, x, y)
                gold_border(canvas, rects[wi])
            elif tr == "star" and u < 0.55:
                p = ease_out(u / 0.55)
                R = 40 + p * 1.25 * math.hypot(w, h)
                mask = np.zeros((h, w), np.uint8)
                pts = star_points(w / 2, h / 2, R, R * 0.48, rot=math.radians(60 * (1 - p)))
                cv2.fillPoly(mask, [np.round(pts * 4).astype(np.int32)], 255, cv2.LINE_AA, shift=2)
                m = mask.astype(np.float32) / 255
                window_frame(canvas, rects[wi], alpha=p)
                put(canvas, img, x, y, mask=m)
                rim = np.zeros((h, w), np.uint8)
                cv2.polylines(rim, [np.round(pts * 4).astype(np.int32)], True, 255, 7, cv2.LINE_AA, shift=2)
                put(canvas, np.broadcast_to(np.array(GOLD, np.float32), (h, w, 3)), x, y, mask=rim.astype(np.float32) / 255)
                gold_border(canvas, rects[wi], alpha=p)
            else:
                window_frame(canvas, rects[wi])
                put(canvas, img, x, y)
                gold_border(canvas, rects[wi])
    LAST[si] = contents

    draw_text(canvas, T)

    # flash
    tr = s["trans"]
    if tr in ("flash", "slide") and u < 0.2:
        a = 0.75 * (1 - u / 0.2) ** 2
        canvas = canvas * (1 - a) + 255 * a
    if lay == "end" and 0.55 <= u < 0.8:
        a = 0.9 * (1 - (u - 0.55) / 0.25) ** 2
        canvas = canvas * (1 - a) + 255 * a
    if T < 0.25:  # open from black on frame 0? keep it short so the first frame is not empty
        pass
    return np.clip(canvas, 0, 255).astype(np.uint8)

def render_end(canvas, s, u, img):
    # photo print: live then freeze + tilt
    x, y, w, h = LAYOUT["end"][0]
    border, bottom = 26, 26
    fr = 0.55
    q = ease_out((u - fr) / 0.7) if u > fr else 0.0
    ang = -4.5 * q
    sc = 1.0 - 0.06 * q
    pw, ph = w + 2 * border, h + border + bottom
    photo = np.full((ph, pw, 3), 250, np.float32)
    photo[border:border + h, border:border + w] = img
    # rotate photo with alpha
    rgba = np.dstack([photo, np.ones((ph, pw), np.float32) * 255])
    big = int(math.hypot(pw, ph)) + 20
    M = cv2.getRotationMatrix2D((pw / 2, ph / 2), ang, sc)
    M[0, 2] += (big - pw) / 2; M[1, 2] += (big - ph) / 2
    rot = cv2.warpAffine(rgba, M, (big, big), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = rot[..., 3] / 255
    # shadow
    sh = cv2.GaussianBlur(al, (0, 0), 22) * 0.6
    cx, cy = x + w / 2, y + h / 2 + 20
    X0, Y0 = int(cx - big / 2), int(cy - big / 2)
    shs = np.zeros((big, big), np.float32); shs[24:, 10:] = sh[:-24, :-10]
    put(canvas, np.zeros((big, big, 3), np.float32), X0, Y0, mask=shs)
    put(canvas, rot[..., :3], X0, Y0, mask=al)

def main():
    out = sys.argv[1]
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    t1 = float(sys.argv[3]) if len(sys.argv) > 3 else DUR
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{WD}x{HT}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                            "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    nf = int(round((t1 - t0) * FPS))
    cur = None; fbw = None
    for n in range(nf):
        T = t0 + n / FPS
        si = shot_at(T)
        if si != cur:
            s = SHOTS[si]; dur = s["T"][1] - s["T"][0]
            fbw = []
            for win in s["wins"]:
                key = (win["clip"], win["src"])
                raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{win['src']:.3f}", "-i", SRC[win["clip"]],
                                      "-t", f"{dur + 0.3:.3f}", "-vf", f"fps={FPS}", "-f", "rawvideo",
                                      "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
                fbw.append(np.frombuffer(raw, np.uint8).reshape(-1, 464, 832, 3))
            if cur is not None and si - 1 not in LAST and si > 0:
                pass
            cur = si
            print(f"shot {si} T={s['T']} frames={[len(a) for a in fbw]}", flush=True)
        enc.stdin.write(render_frame(T, fbw).tobytes())
    enc.stdin.close(); enc.wait()
    print("done", out)

if __name__ == "__main__":
    main()
