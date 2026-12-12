#!/usr/bin/env python3
"""Text-message story Reel generator (1080x1920, 60 fps).

    python3 chatstory.py stories/01-dont-open-the-door.json      -> out/01-dont-open-the-door.mp4

The chat UI is an original, generic dark messenger design (no real app's branding).
Stories are fiction; never present them as real.
"""
import json, math, os, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from scipy.signal import lfilter, butter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
F_REG = "/usr/share/fonts/opentype/inter/Inter-Regular.otf"
F_MED = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
F_XB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

W, H, FPS = 1080, 1920, 60
VIEW_TOP, VIEW_BOTTOM = 300, 1530
INPUT_Y = 1560
TXT, LINE_H, MAXW = 54, 70, 740
PADX, PADY, RAD = 40, 26, 46
SIDE = 44


# ----------------------------------------------------------------------------- timeline
def build_timeline(story):
    msgs = story["messages"]
    t = 0.2
    tl, sfx, fx = [], [], []
    prev = None
    for k, m in enumerate(msgs):
        n = len(m["text"])
        if k > 0:
            t += m.get("pause", min(1.4, max(0.5, 0.3 + 0.026 * len(prev["text"]))))
        if m["from"] == "them":
            typ = m.get("typing", min(1.05, max(0.6, 0.45 + 0.012 * n)))
            ev = dict(kind="them", text=m["text"], t_start=t, t=t + typ)
            t += typ
            sfx.append(("recv", t))
        else:
            typ = min(1.2, max(0.4, n / 42))
            ev = dict(kind="me", text=m["text"], t_start=t, t=t + typ + 0.12)
            for c in range(n):
                sfx.append(("tick", t + typ * c / n))
            t += typ + 0.12
            sfx.append(("send", t))
        tl.append(ev)
        if "sfx" in m:
            sfx.append((m["sfx"], 0.0 if k == 0 else t))
        if "fx" in m:
            fx.append((m["fx"], t))
        if m.get("mood") == "tense":
            fx.append(("tense", t))
        if "after_sfx" in m:
            t += 0.7
            sfx.append((m["after_sfx"], t))
            if "after_fx" in m:
                fx.append((m["after_fx"], t))
            t += 0.5
        prev = m
    end = story["ending"]
    t_seen = t + 0.9
    t_typ0 = t_seen + 0.7
    t_typ1 = t_typ0 + 1.7
    t_card = t_typ1 + 0.8
    total = t_card + 3.0
    sfx.append(("card", t_card))
    return dict(events=tl, sfx=sfx, fx=fx, t_seen=t_seen if end.get("seen") else None,
                typ_end=(t_typ0, t_typ1) if end.get("typing_then_stop") else None,
                t_card=t_card, total=total)


# ----------------------------------------------------------------------------- audio
SR = 48000


def env_exp(n, decay):
    return np.exp(-decay * np.arange(n) / SR)


def lp(x, fc):
    b, a = butter(2, fc / (SR / 2))
    return lfilter(b, a, x)


def hp(x, fc):
    b, a = butter(2, fc / (SR / 2), "high")
    return lfilter(b, a, x)


def make_audio(tl, path):
    rng = np.random.default_rng(1)
    N = int((tl["total"] + 0.5) * SR)
    mix = np.zeros(N)

    def add(sig, t, g):
        i = int(t * SR)
        if 0 <= i < N:
            s = sig[: N - i]
            mix[i:i + len(s)] += g * s

    def knock(loud=1.0):
        n = int(0.35 * SR)
        tt = np.arange(n) / SR
        body = np.sin(2 * np.pi * (140 - 60 * tt) * tt) * np.exp(-28 * tt)
        noise = lp(rng.normal(0, 1, n), 900) * np.exp(-45 * tt)
        return (body + 0.9 * noise) * loud

    def boom(dur=2.2, f0=58):
        n = int(dur * SR)
        tt = np.arange(n) / SR
        s = np.sin(2 * np.pi * (f0 - 18 * tt) * tt) * np.exp(-2.2 * tt)
        s += 0.4 * lp(rng.normal(0, 1, n), 400) * np.exp(-5 * tt)
        return s

    for kind, t in tl["sfx"]:
        if kind == "tick":
            n = int(0.02 * SR)
            add(hp(rng.normal(0, 1, n), 2500) * env_exp(n, 300), t, 0.05)
        elif kind == "send":
            n = int(0.16 * SR)
            tt = np.arange(n) / SR
            add(hp(rng.normal(0, 1, n), 1500) * np.sin(np.pi * tt / tt[-1]) ** 2, t, 0.07)
        elif kind == "recv":
            n = int(0.25 * SR)
            tt = np.arange(n) / SR
            f = 880 + 500 * np.minimum(1, tt / 0.05)
            add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-18 * tt), t, 0.16)
        elif kind == "knock":
            for k in range(3):
                add(knock(), t + 0.2 * k, 0.55)
        elif kind == "knock_hard":
            for k in range(5):
                add(knock(1.3), t + 0.15 * k, 0.6)
        elif kind == "creak":
            n = int(1.4 * SR)
            tt = np.arange(n) / SR
            f = 150 + 45 * np.sin(2 * np.pi * 0.9 * tt) + 12 * np.sin(2 * np.pi * 7 * tt)
            ph = np.cumsum(f) / SR
            saw = 2 * (ph % 1) - 1
            stick = 0.6 + 0.4 * (np.sin(2 * np.pi * 11 * tt) > 0)
            b, a = butter(2, [500 / (SR / 2), 2600 / (SR / 2)], "band")
            env = np.minimum(1, tt / 0.15) * np.minimum(1, (tt[-1] - tt) / 0.3)
            add(lfilter(b, a, saw * stick) * env, t, 0.5)
        elif kind == "footsteps":
            for k in range(4):
                add(knock(0.6), t + 0.5 * k, 0.45)
        elif kind == "hit":
            add(boom(1.6, 70), t, 0.6)
        elif kind == "boom":
            add(boom(3.0, 48), t, 0.9)
            n = int(1.5 * SR)
            add(hp(rng.normal(0, 1, n), 3000) * env_exp(n, 3), t, 0.06)
        elif kind == "card":
            add(boom(2.0, 62), t, 0.45)
    # dark drone, louder once things get tense; heartbeat afterwards
    tt = np.arange(N) / SR
    t_tense = next((t for k, t in tl["fx"] if k == "tense"), tl["total"])
    t_red = next((t for k, t in tl["fx"] if k == "red"), tl["total"])
    lvl = 0.035 + 0.045 * np.clip((tt - t_tense) / 3, 0, 1)
    lvl *= np.clip(tt / 1.0, 0, 1)
    drone = (np.sin(2 * np.pi * 55 * tt) + 0.7 * np.sin(2 * np.pi * 55.35 * tt)
             + 0.35 * np.sin(2 * np.pi * 82.4 * tt) + 0.2 * np.sin(2 * np.pi * 110.8 * tt))
    drone *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.17 * tt)
    mix += lvl * drone
    t = t_tense
    while t < tl["t_card"]:
        for off, g in ((0, 1.0), (0.16, 0.7)):
            n = int(0.2 * SR)
            s = np.arange(n) / SR
            add(np.sin(2 * np.pi * 52 * s) * np.exp(-22 * s), t + off, 0.5 * g)
        t += 0.62 if t > t_red else 0.85
    mix = np.tanh(mix * 1.2)
    mix /= np.abs(mix).max() / 0.9
    st = np.stack([mix, mix], 1)
    pcm = (st * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ----------------------------------------------------------------------------- render
def is_emoji(ch):
    o = ord(ch)
    return o >= 0x1F000 or 0x2600 <= o <= 0x27BF or o == 0xFE0F or o == 0x200D


class Typo:
    def __init__(self, skia):
        self.skia = skia
        self.tf = {k: skia.Typeface.MakeFromFile(v) for k, v in
                   dict(reg=F_REG, med=F_MED, bold=F_BOLD, xb=F_XB, emo=F_EMO).items()}

    def runs(self, s):
        out, cur, emo = [], "", None
        for ch in s:
            e = is_emoji(ch)
            if emo is None or e == emo:
                cur += ch
            else:
                out.append((cur, emo)); cur = ch
            emo = e
        if cur:
            out.append((cur, emo))
        return out

    def measure(self, s, size, face="reg"):
        w = 0
        for txt, e in self.runs(s):
            if e:
                txt = txt.replace("️", "")
                w += self.skia.Font(self.tf["emo"], size * 0.9).measureText(txt)
            else:
                w += self.skia.Font(self.tf[face], size).measureText(txt)
        return w

    def draw(self, cv, s, x, y, size, paint, face="reg"):
        for txt, e in self.runs(s):
            if e:
                txt = txt.replace("️", "")
                f = self.skia.Font(self.tf["emo"], size * 0.9)
                cv.drawString(txt, x, y + size * 0.04, f, self.skia.Paint(AntiAlias=True))
            else:
                f = self.skia.Font(self.tf[face], size)
                cv.drawString(txt, x, y, f, paint)
            x += self.measure(txt, size, face)

    def wrap(self, s, size, maxw):
        lines, cur = [], ""
        for word in s.split(" "):
            test = (cur + " " + word).strip()
            if self.measure(test, size) <= maxw or not cur:
                cur = test
            else:
                lines.append(cur); cur = word
        lines.append(cur)
        return lines


def layout(tl, ty):
    """Absolute content-space y for each item (before scrolling)."""
    y = VIEW_TOP + 20
    items = [dict(kind="day", y=y, h=50)]
    y += 50 + 20
    prev = None
    for ev in tl["events"]:
        lines = ty.wrap(ev["text"], TXT, MAXW)
        w = max(ty.measure(l, TXT) for l in lines) + 2 * PADX
        h = len(lines) * LINE_H + 2 * PADY - (LINE_H - TXT) + 6
        y += 10 if prev == ev["kind"] else 28
        items.append(dict(kind=ev["kind"], lines=lines, w=w, h=h, y=y, t=ev["t"], t_start=ev["t_start"]))
        y += h
        prev = ev["kind"]
    return items


def scroll_track(tl, items):
    n = int(tl["total"] * FPS) + 1
    off, out = 0.0, []
    for f in range(n):
        t = f / FPS
        bottom = VIEW_TOP + 100
        for it in items[1:]:
            if t >= it["t"]:
                bottom = it["y"] + it["h"]
        # incoming typing indicator also takes space
        for it in items[1:]:
            if it["kind"] == "them" and it["t_start"] <= t < it["t"]:
                bottom = max(bottom, it["y"] + 110)
        if tl["t_seen"] and t >= tl["t_seen"]:
            bottom += 44
        if tl["typ_end"] and tl["typ_end"][0] <= t < tl["typ_end"][1]:
            bottom += 28 + 110
        target = max(0.0, bottom - VIEW_BOTTOM)
        off += (target - off) * 0.22
        out.append(off)
    return out


def _render(args):
    story_path, f0, f1, outp = args
    import skia
    story = json.load(open(story_path))
    tl = build_timeline(story)
    ty = Typo(skia)
    items = layout(tl, ty)
    scroll = scroll_track(tl, items)
    info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    surf = skia.Surface.MakeRaster(info)
    cv = surf.getCanvas()

    def C(r, g, b, a=255):
        return skia.ColorSetARGB(int(max(0, min(255, a))), int(r), int(g), int(b))

    def P(color, **kw):
        return skia.Paint(AntiAlias=True, Color=color, **kw)

    def text(s, x, y, size, color, face="reg", align="l", alpha=1.0):
        w = ty.measure(s, size, face)
        if align == "c":
            x -= w / 2
        elif align == "r":
            x -= w
        p = P(color); p.setAlphaf(alpha)
        ty.draw(cv, s, x, y, size, p, face)

    def ease_back(u):
        u = min(max(u, 0), 1); c = 1.6
        return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

    me_grad = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(W, 0)],
                                             [C(140, 92, 255), C(72, 120, 255)])

    def bubble(it, y, t):
        age = t - it["t"]
        s = ease_back(age / 0.28)
        a = min(1, age / 0.12)
        me = it["kind"] == "me"
        x0 = W - SIDE - it["w"] if me else SIDE
        cv.save()
        ax = x0 + it["w"] if me else x0
        ay = y + it["h"]
        cv.translate(ax, ay); cv.scale(s, s); cv.translate(-ax, -ay)
        rect = skia.Rect(x0, y, x0 + it["w"], y + it["h"])
        rr = skia.RRect()
        small = 12
        radii = [skia.Point(RAD, RAD)] * 4
        if me:
            radii[2] = skia.Point(small, small)   # bottom-right
        else:
            radii[3] = skia.Point(small, small)   # bottom-left
        rr.setRectRadii(rect, radii)
        p = skia.Paint(AntiAlias=True)
        if me:
            p.setShader(me_grad)
        else:
            p.setColor(C(42, 43, 50))
        p.setAlphaf(a)
        cv.drawRRect(rr, p)
        for k, line in enumerate(it["lines"]):
            text(line, x0 + PADX, y + PADY + TXT * 0.86 + k * LINE_H, TXT, C(255, 255, 255), alpha=a)
        cv.restore()

    def typing_bubble(y, t):
        w, h = 160, 106
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(SIDE, y, SIDE + w, y + h), RAD, RAD), P(C(42, 43, 50)))
        for k in range(3):
            ph = (t * 4.2 - k * 0.35) % 2.0
            lift = 9 * max(0, math.sin(math.pi * min(ph, 1)))
            al = 0.45 + 0.55 * (lift / 9)
            cv.drawCircle(SIDE + 42 + k * 33, y + h / 2 - lift, 10, P(C(170, 172, 182, 255 * al)))

    fx = tl["fx"]
    t_red = next((t for k, t in fx if k == "red"), None)
    vign = skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1150,
                                          [C(0, 0, 0, 0), C(0, 0, 0, 0), C(200, 0, 20, 255)], [0, 0.45, 1])

    enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba",
                            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                            "-crf", "17", "-pix_fmt", "yuv420p", outp], stdin=subprocess.PIPE)
    rng = np.random.default_rng(0)
    for fi in range(f0, f1):
        t = fi / FPS
        cv.clear(C(12, 13, 17))
        cv.save()
        # camera: slow push-in, shakes, punch
        z = 1 + 0.035 * t / tl["total"]
        dx = dy = 0.0
        for kind, te in fx:
            age = t - te
            if kind == "shake" and 0 <= age < 0.5:
                amp = 16 * (1 - age / 0.5)
                dx += amp * math.sin(age * 90); dy += amp * math.cos(age * 73)
            if kind == "punch" and 0 <= age < 0.6:
                z += 0.06 * math.sin(math.pi * age / 0.6)
            if kind == "red" and 0 <= age < 0.6:
                amp = 22 * (1 - age / 0.6)
                dx += amp * math.sin(age * 85); dy += amp * math.cos(age * 61)
        cv.translate(W / 2 + dx, 900 + dy); cv.scale(z, z); cv.translate(-W / 2, -900)

        # --- chat content (clipped)
        cv.save()
        cv.clipRect(skia.Rect(0, VIEW_TOP - 10, W, INPUT_Y - 12))
        off = scroll[fi]
        day = items[0]
        text(story["day_label"], W / 2, day["y"] - off + 36, 30, C(130, 133, 142), "med", "c")
        last_me = None
        for it in items[1:]:
            y = it["y"] - off
            if it["kind"] == "them" and it["t_start"] <= t < it["t"]:
                typing_bubble(y, t)
            if t >= it["t"]:
                bubble(it, y, t)
                if it["kind"] == "me":
                    last_me = it
                bottom = it["y"] + it["h"] - off
        if tl["t_seen"] and t >= tl["t_seen"] and last_me is not None:
            a = min(1, (t - tl["t_seen"]) / 0.25)
            text("Seen", W - SIDE - 4, last_me["y"] + last_me["h"] - off + 38, 28, C(130, 133, 142), "med", "r", a)
        if tl["typ_end"] and tl["typ_end"][0] <= t < tl["typ_end"][1]:
            typing_bubble(bottom + 28 + (44 if tl["t_seen"] else 0), t)
        cv.restore()

        # --- status bar + header
        cv.drawRect(skia.Rect(0, 0, W, VIEW_TOP - 10), P(C(20, 21, 26)))
        cv.drawRect(skia.Rect(0, VIEW_TOP - 11, W, VIEW_TOP - 10), P(C(44, 45, 52)))
        text(story["clock"], 70, 92, 40, C(255, 255, 255), "bold")
        for k in range(4):   # signal bars
            h_ = 10 + 7 * k
            cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(830 + k * 15, 90 - h_, 840 + k * 15, 90), 2, 2),
                         P(C(255, 255, 255)))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(910, 64, 978, 94), 8, 8),
                     P(C(255, 255, 255, 140), Style=skia.Paint.kStroke_Style, StrokeWidth=3))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(915, 69, 945, 89), 4, 4), P(C(255, 200, 60)))
        cv.drawRect(skia.Rect(980, 73, 985, 85), P(C(255, 255, 255, 140)))
        text("‹", 40, 232, 90, C(140, 110, 255), "med")
        cv.drawCircle(160, 205, 52, P(C(70, 72, 82)))
        text("?", 160, 225, 56, C(220, 222, 230), "bold", "c")
        text(story["contact"], 236, 198, 44, C(255, 255, 255), "bold")
        typing_now = any(it["kind"] == "them" and it["t_start"] <= t < it["t"] for it in items[1:]) or \
            (tl["typ_end"] and tl["typ_end"][0] <= t < tl["typ_end"][1])
        text("typing…" if typing_now else "online", 236, 245, 32,
             C(140, 110, 255) if typing_now else C(130, 133, 142), "med")

        # --- input bar (my typing)
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(SIDE, INPUT_Y, 900, INPUT_Y + 96), 48, 48), P(C(30, 31, 37)))
        cv.drawCircle(972, INPUT_Y + 48, 46, P(C(120, 100, 255)))
        cv.save(); cv.translate(972, INPUT_Y + 48)
        arrow = skia.Path(); arrow.moveTo(0, -20); arrow.lineTo(17, 2); arrow.lineTo(6, 2)
        arrow.lineTo(6, 20); arrow.lineTo(-6, 20); arrow.lineTo(-6, 2); arrow.lineTo(-17, 2); arrow.close()
        cv.drawPath(arrow, P(C(255, 255, 255))); cv.restore()
        typed = None
        for it, ev in zip(items[1:], tl["events"]):
            if it["kind"] == "me" and it["t_start"] <= t < it["t"]:
                u = min(1, (t - it["t_start"]) / max(0.01, it["t"] - 0.12 - it["t_start"]))
                typed = ev["text"][: int(round(u * len(ev["text"])))]
        cv.save(); cv.clipRect(skia.Rect(SIDE + 30, INPUT_Y, 880, INPUT_Y + 96))
        if typed is None or typed == "":
            text("Message", SIDE + 40, INPUT_Y + 62, 40, C(110, 112, 122))
        else:
            tw = ty.measure(typed, 40)
            x = SIDE + 40 - max(0, tw - 780)
            text(typed, x, INPUT_Y + 62, 40, C(255, 255, 255))
            if int(t * 3) % 2 == 0:
                cv.drawRect(skia.Rect(x + tw + 4, INPUT_Y + 26, x + tw + 7, INPUT_Y + 72), P(C(140, 110, 255)))
        cv.restore()
        cv.restore()   # camera

        # --- red danger vignette
        if t_red is not None and t >= t_red:
            age = t - t_red
            pulse = 0.55 + 0.25 * math.sin(age * 2 * math.pi / 0.62)
            p = skia.Paint(Shader=vign); p.setAlphaf(min(1, age / 0.3) * pulse)
            cv.drawPaint(p)

        # --- end card
        if t >= tl["t_card"]:
            u = t - tl["t_card"]
            cv.drawPaint(P(C(0, 0, 0, min(238, 700 * u))))
            s = ease_back(u / 0.45)
            cv.save(); cv.translate(W / 2, 880); cv.scale(s, s)
            ttl = story["ending"]["title"]
            tsz = min(170, 170 * 960 / ty.measure(ttl, 170, "xb"))
            text(ttl, 0, 0, tsz, C(255, 255, 255), "xb", "c")
            cv.restore()
            a = min(1, max(0, (u - 0.5) / 0.3))
            text(story["ending"]["sub"], W / 2, 1000, 50, C(160, 140, 255), "bold", "c", a)

        enc.stdin.write(surf.makeImageSnapshot().tobytes())
    enc.stdin.close(); enc.wait()
    return outp


def main():
    story_path = os.path.abspath(sys.argv[1])
    name = os.path.splitext(os.path.basename(story_path))[0]
    os.makedirs(OUT, exist_ok=True)
    story = json.load(open(story_path))
    tl = build_timeline(story)
    wav = os.path.join(OUT, name + ".wav")
    make_audio(tl, wav)
    nf = int(tl["total"] * FPS)
    procs = 4
    ch = math.ceil(nf / procs)
    parts = [(story_path, a, min(nf, a + ch), os.path.join(OUT, f"{name}_p{k}.mp4"))
             for k, a in enumerate(range(0, nf, ch))]
    with Pool(len(parts)) as pool:
        files = pool.map(_render, parts)
    lst = os.path.join(OUT, name + "_parts.txt")
    open(lst, "w").writelines(f"file '{f}'\n" for f in files)
    mp4 = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", mp4],
                   check=True)
    for f in files + [lst, wav]:
        os.remove(f)
    print("done", mp4, f"{tl['total']:.1f}s")


if __name__ == "__main__":
    main()
