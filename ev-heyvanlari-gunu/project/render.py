# Ev Heyvanları Günü — 9:16 story renderer (PIL frames -> ffmpeg)
import json, math, sys, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = "/tmp/claude-0/-workspace-castielnvk/35e88fc5-69e6-5874-b174-af2959b3b0c7/scratchpad/"
FD = S + "fonts/t/"
W, H, FPS = 1080, 1920, 30
F = lambda n, s: ImageFont.truetype(FD + n, s)
SERIF = "Fraunces_700Bold.ttf"; SERIF_I = "Fraunces_600SemiBold_Italic.ttf"
SANS = "Inter_600SemiBold.ttf"; SANS_B = "Inter_800ExtraBold.ttf"

# palette (temporary: Araz studio teal from the wall lettering + warm accents)
BG1 = (9, 44, 42); BG2 = (16, 72, 66); CREAM = (247, 238, 222); AMBER = (244, 168, 86)
TEAL = (98, 190, 172); INK = (8, 30, 29)

KEEP = json.load(open(S + "work/keep.json"))
SPEECH = sum(b - a for a, b in KEEP)
DUR = SPEECH + 0.9  # hold last frame so the line lands
END_CARD = 3.0
TOTAL = DUR + END_CARD

def src_time(t):
    acc = 0
    for a, b in KEEP:
        if t < acc + (b - a): return a + (t - acc)
        acc += b - a
    return KEEP[-1][1]

# ---------- words / captions ----------
FIX = {"təqdimə": "təqvimə", "ümumiyyətlə": "ümumdünya", "doyuzdurmaq": "doyurmaq", "yuvaq": "yuva", "sağlamlının": "sağlamlığın",
       "keşində": "keşiyində", "canlara": "canlılara", "ayağlı": "ayaqlı", "candı": "candır",
       "dünyamızı": "dünyamıza", "his": "hiss"}
raw = json.load(open(S + "work/cutwords.json"))
WORDS = []
for a, b, w in raw:
    w = w.strip()
    core = w.rstrip(".,"); tail = w[len(core):]
    if core == "sənə" and WORDS and WORDS[-1][2].startswith("düşünürük"):
        WORDS[-1][2] = "düşünürüksə,"; WORDS[-1][1] = b; continue
    WORDS.append([a, b, FIX.get(core, core) + tail])

def chunks():
    out, cur = [], []
    for wd in WORDS:
        cur.append(wd)
        txt = " ".join(x[2] for x in cur)
        if wd[2][-1] in ".,!?" and len(txt) > 12 or len(txt) > 30:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
CHUNKS = chunks()

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def find(word, after=0):
    for a, b, w in WORDS:
        if a >= after and w.lower().startswith(word): return a, b
    raise KeyError(word)

# key beats (cut timeline), synced to speech
T_SEVMEK = find("sevmək", 20)[0]            # "Sevmək yalnız insana..."
T_CHIPS = [find(w, 40)[0] for w in ("mərhəmət", "qayğı", "diqqət", "sevgi")]
T_PAW = find("dörd", 55)[0]
T_OUR = find("bizim", 72)[0]; T_THEIR = find("amma", 70)[0]; T_ONLY = find("bizdən", 75)
T_WORLD_END = find("deməli", 80)[0] + 0.4
T_EMANET = find("əmanətdir", 95)
T_FINAL = find("bizə", 95)[0]

# ---------- assets ----------
logo = Image.open(S + "proj/araz-radio_white.png").convert("RGBA")
logo_s = logo.resize((210, int(210 * logo.height / logo.width)), Image.LANCZOS)
logo_b = logo.resize((420, int(420 * logo.height / logo.width)), Image.LANCZOS)

yy = np.linspace(0, 1, H)[:, None, None]
bg_base = (np.array(BG1) * (1 - yy) + np.array(BG2) * yy) * np.ones((1, W, 1))
gx, gy = np.meshgrid(np.arange(W), np.arange(H))
def bg(t):
    cx = 540 + 220 * math.sin(t * 0.21); cy = 950 + 260 * math.cos(t * 0.17)
    g = np.exp(-(((gx - cx) / 520) ** 2 + ((gy - cy) / 620) ** 2))[..., None]
    img = bg_base * (1 - 0.18 * g) + np.array(AMBER) * 0.18 * g
    return img

# face track -> smooth crop centre (source px)
fa = np.array(json.load(open(S + "work/face.json")))
def crop_x(st):
    k = np.exp(-((fa[:, 0] - st) / 1.6) ** 2)
    return float((fa[:, 1] * k).sum() / k.sum())

PX, PY, PW, PH = 110, 478, 860, 960  # video panel
CW, CHh = 494, 552

def paw(d, x, y, s, col, rot=0):
    def P(dx, dy):
        c, si = math.cos(rot), math.sin(rot); return x + (dx * c - dy * si) * s, y + (dx * si + dy * c) * s
    cx, cy = P(0, 0.35); d.ellipse([cx - .55 * s, cy - .45 * s, cx + .55 * s, cy + .45 * s], fill=col)
    for dx, dy in ((-.62, -.32), (-.22, -.72), (.22, -.72), (.62, -.32)):
        cx, cy = P(dx, dy); d.ellipse([cx - .2 * s, cy - .26 * s, cx + .2 * s, cy + .26 * s], fill=col)

def text_c(d, y, txt, font, fill, x=W // 2, anchor="ma", **kw):
    d.text((x, y), txt, font=font, fill=fill, anchor=anchor, **kw)

def wrap(txt, font, maxw, d):
    lines, cur = [], ""
    for w in txt.split():
        tr = (cur + " " + w).strip()
        if d.textlength(tr, font=font) > maxw and cur: lines.append(cur); cur = w
        else: cur = tr
    return lines + [cur]

def render(t, frame):
    img = Image.fromarray(bg(t).astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(ov)
    end = t >= DUR
    if not end:
        # ---- video panel with shadow + frame
        sh = Image.new("RGBA", (W, H)); ImageDraw.Draw(sh).rounded_rectangle([PX + 6, PY + 18, PX + PW + 6, PY + PH + 18], 14, fill=(0, 0, 0, 150))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
        st = src_time(t); cx = crop_x(st)
        x0 = int(np.clip(cx - CW / 2, 0, 1206 - CW))
        cr = frame[:, x0:x0 + CW]
        cr = cv2.resize(cr, (PW, PH), interpolation=cv2.INTER_LANCZOS4)
        bl = cv2.GaussianBlur(cr, (0, 0), 1.2); cr = cv2.addWeighted(cr, 1.35, bl, -0.35, 0)
        pv = Image.fromarray(cv2.cvtColor(cr, cv2.COLOR_BGR2RGB)).convert("RGBA")
        m = Image.new("L", (PW, PH)); ImageDraw.Draw(m).rounded_rectangle([0, 0, PW - 1, PH - 1], 12, fill=255)
        img.paste(pv, (PX, PY), m)
        d.rounded_rectangle([PX - 1, PY - 1, PX + PW, PY + PH], 13, outline=CREAM + (200,), width=3)
        # gentle bottom scrim on panel
        sc = np.zeros((PH, PW, 4), np.uint8); a = np.clip((np.arange(PH) - PH * 0.62) / (PH * 0.38), 0, 1) ** 1.6
        sc[..., 3] = (a[:, None] * 170).astype(np.uint8); sc[..., :3] = INK
        smask = Image.new("RGBA", (W, H)); smask.paste(Image.fromarray(sc), (PX, PY), m); img.alpha_composite(smask)

    # ---- header: logo + kicker + headline
    if not end:
        f_k = F(SANS, 27)
        d.text((60, 250), "30 NOYABR", font=F(SANS_B, 28), fill=AMBER)
        d.text((232, 251), "· EV HEYVANLARI GÜNÜ", font=f_k, fill=CREAM + (210,))
        head(d, t)
    # ---- editorial layers on the panel
    if not end:
        world(img, d, t)
        paws(d, t)
        captions(d, t)
    else:
        endcard(img, d, t - DUR)
    img.alpha_composite(ov)
    return img.convert("RGB")

def head(d, t):
    # headline zone y 220..410 — changes with the story beats
    if t < T_SEVMEK - 0.3:
        k = ease((t - 0.2) / 0.6)
        txt, sub = "Sevmək belə şeydir", None
    elif t < T_CHIPS[0] - 0.3:
        k = ease((t - T_SEVMEK) / 0.6); txt, sub = "Sevmək yalnız insana", "duyduğumuz hiss deyil"
        if t < find("deyil", T_SEVMEK)[0]: sub = None if t < find("insana", T_SEVMEK)[1] else sub
    elif t < T_PAW - 0.3:
        return chips(d, t)
    elif t < T_FINAL:
        k = ease((t - T_PAW) / 0.6); txt, sub = "Onlar bizim", "can dostlarımızdır"
        if t < find("can", T_PAW)[0]: sub = None
    else:
        k = ease((t - T_FINAL) / 0.5); txt, sub = "O can bizə", "əmanətdir"
        if t < T_EMANET[0]: sub = None
    a = int(255 * k); dy = int(30 * (1 - k))
    d.text((60, 300 + dy), txt, font=F(SERIF, 64), fill=CREAM + (a,))
    if sub: d.text((60, 376 + dy), sub, font=F(SERIF_I, 56), fill=AMBER + (a,))

def chips(d, t):
    d.text((60, 300), "Sevgi deyəndə", font=F(SERIF, 64), fill=CREAM)
    x = 60
    for i, (w, tc) in enumerate(zip(("mərhəmət", "qayğı", "diqqət", "sevgi"), T_CHIPS)):
        k = ease((t - tc + 0.05) / 0.35)
        f = F(SANS_B, 34); tw = d.textlength(w, font=f)
        if k > 0:
            y = 386 + int(20 * (1 - k)); col = AMBER if i == 3 else TEAL
            d.rounded_rectangle([x, y, x + tw + 36, y + 58], 29, fill=col + (int(255 * k),))
            d.text((x + 18, y + 9), w, font=f, fill=INK + (int(255 * k),))
        x += tw + 50

def paws(d, t):
    s = t - T_PAW
    if not (0 <= s < 3.2): return
    fade = 1 - ease((s - 2.6) / 0.6)
    for i in range(7):
        ti = i * 0.22
        if s < ti: break
        k = ease((s - ti) / 0.25) * fade
        x = PX + 70 + i * 120; y = PY + PH - 70 - (30 if i % 2 else 0)
        paw(d, x, y, 34, CREAM + (int(220 * k),), rot=math.radians(90))

def world(img, d, t):
    if not (T_OUR - 0.2 <= t < T_WORLD_END + 0.6): return
    fade = ease((t - T_OUR + 0.2) / 0.5) * (1 - ease((t - T_WORLD_END) / 0.6))
    # dark plate over upper part of panel (face stays visible below)
    y0 = PY + 16; y1 = PY + 380
    d.rounded_rectangle([PX + 16, y0, PX + PW - 16, y1], 12, fill=INK + (int(200 * fade),))
    a = int(255 * fade)
    # our world: big circle full of dots
    k1 = ease((t - T_OUR) / 0.8)
    cx, cy, r = PX + 230, y0 + 180, 120 * k1 + 1
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL + (a,), width=4)
    rng = np.random.default_rng(3)
    for j in range(int(26 * ease((t - T_OUR - 0.3) / 1.4))):
        ang = rng.uniform(0, 6.28); rr = rng.uniform(0, 95) * k1; sz = rng.uniform(7, 16)
        px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        d.ellipse([px - sz, py - sz, px + sz, py + sz], fill=(TEAL if j % 3 else AMBER) + (int(a * .85),))
    text_c(d, y1 - 52, "BİZİM DÜNYAMIZ", F(SANS_B, 26), CREAM + (a,), x=cx)
    # their world: only "us"
    if t >= T_THEIR:
        k2 = ease((t - T_THEIR) / 0.8); a2 = int(a * k2)
        cx2 = PX + PW - 230; r2 = 78 * k2 + 1
        d.ellipse([cx2 - r2, cy - r2, cx2 + r2, cy + r2], outline=AMBER + (a2,), width=4)
        text_c(d, y1 - 52, "ONLARIN DÜNYASI", F(SANS_B, 26), CREAM + (a2,), x=cx2)
        if t >= T_ONLY[0]:
            k3 = ease((t - T_ONLY[0]) / 0.4); a3 = int(a * k3)
            d.ellipse([cx2 - 52 * k3, cy - 52 * k3, cx2 + 52 * k3, cy + 52 * k3], fill=AMBER + (a3,))
            text_c(d, cy - 20, "BİZ", F(SANS_B, 36), INK + (a3,), x=cx2)
        text_c(d, cy - 14, "vs", F(SERIF_I, 40), CREAM + (int(a2 * .7),), x=PX + PW // 2)

def captions(d, t):
    for ch in CHUNKS:
        if ch[0][0] - 0.05 <= t < ch[-1][1] + 0.25:
            f = F(SANS, 54); txt = " ".join(w[2] for w in ch)
            lines = wrap(txt, f, 900, d); y = 1478
            wi = 0
            for ln in lines:
                lw = d.textlength(ln, font=f); x = (W - lw) / 2
                for w in ln.split(" "):
                    a, b, _ = ch[wi]; wi += 1
                    col = AMBER if (a <= t and (wi == len(ch) or t < ch[wi][0])) else (CREAM if t >= a else CREAM + (150,))
                    d.text((x + 3, y + 3), w, font=f, fill=(0, 0, 0, 120))
                    d.text((x, y), w, font=f, fill=col)
                    x += d.textlength(w + " ", font=f)
                y += 72
            return

def endcard(img, d, s):
    k = ease(s / 0.7)
    a = int(255 * k)
    paw(d, W // 2, 700, 70, AMBER + (a,))
    text_c(d, 880, "30 NOYABR", F(SANS_B, 40), AMBER + (a,))
    text_c(d, 940, "Ümumdünya Ev Heyvanları Günü", F(SERIF, 58), CREAM + (a,))
    text_c(d, 1040, "Sevmək hər bir canlıya", F(SERIF_I, 50), CREAM + (int(a * .85),))
    text_c(d, 1102, "göstərdiyimiz qayğıdır.", F(SERIF_I, 50), CREAM + (int(a * .85),))

if __name__ == "__main__":
    mode = sys.argv[1]
    cap = cv2.VideoCapture(S + "src/src.mp4"); sfps = cap.get(5)
    if mode == "stills":
        for t in map(float, sys.argv[2:]):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int(src_time(min(t, SPEECH - .05)) * sfps)); ok, fr = cap.read()
            render(t, fr).save(S + f"proj/mock_{t:06.2f}.png")
    else:
        out = sys.argv[2]; n = int(TOTAL * FPS)
        i0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; i1 = min(n, int(sys.argv[4])) if len(sys.argv) > 4 else n
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        idx = -1; fr = None  # sequential decode from start (exact frames)
        for i in range(i0, i1):
            t = i / FPS
            want = int(round(src_time(min(t, SPEECH - 1 / FPS)) * sfps))
            while idx < want:
                ok, f2 = cap.read()
                if not ok: break
                idx += 1; fr = f2
            p.stdin.write(np.asarray(render(t, fr)).tobytes())
            if i % 300 == 0: print(i, n, flush=True)
        p.stdin.close(); p.wait()
