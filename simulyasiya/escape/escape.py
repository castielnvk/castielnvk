#!/usr/bin/env python3
""""Which country escapes first?" — ring-escape physics simulation Reel (1080x1920).

Pipeline:  python3 escape.py all --seed N      (sim -> audio -> render -> mux)
           python3 escape.py search            (find seeds whose race length fits the target)

The outcome is never scripted: the physics decides the winner. Seeds are chosen only by race length.
"""
import argparse, json, math, os, pickle, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
FLAGS = os.path.join(HERE, "assets", "flags")
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

W, H, FPS, SUB = 1080, 1920, 60, 10
CX, CY = 540.0, 930.0
R_BALL = 19.0
N_RINGS = 12
RING_R0, RING_STEP, RING_T = 150.0, 30.0, 7.0
GAP_ARC = 50.0            # gap arc length in px (constant -> outer rings feel harder)
GRAV = 1100.0
VMIN, VMAX = 620.0, 1500.0
STALL_WIDEN = 0.012        # rad/s extra gap half-angle while no ring breaks (keeps pace)
AFTER_WIN = 4.6            # seconds of video after the final ring breaks

COUNTRIES = [
    ("br", "BRAZIL"), ("us", "USA"), ("in", "INDIA"), ("id", "INDONESIA"), ("mx", "MEXICO"),
    ("tr", "TÜRKİYE"), ("az", "AZERBAIJAN"), ("de", "GERMANY"), ("fr", "FRANCE"), ("gb", "UK"),
    ("jp", "JAPAN"), ("kr", "KOREA"), ("ar", "ARGENTINA"), ("it", "ITALY"), ("es", "SPAIN"),
    ("ng", "NIGERIA"), ("pk", "PAKISTAN"), ("eg", "EGYPT"), ("ph", "PHILIPPINES"), ("ca", "CANADA"),
]


# ----------------------------------------------------------------------------- simulation
def wrap(a):
    return (a + math.pi) % (2 * math.pi) - math.pi


def simulate(seed, max_t=60.0):
    rng = np.random.default_rng(seed)
    n = len(COUNTRIES)
    radii = RING_R0 + RING_STEP * np.arange(N_RINGS)
    omega = np.array([(0.85 + 0.07 * i) * (1 if i % 2 == 0 else -1) for i in range(N_RINGS)])
    phase0 = rng.uniform(-math.pi, math.pi, N_RINGS)
    # initial positions: non-overlapping inside the first ring
    pos = []
    while len(pos) < n:
        r = math.sqrt(rng.uniform(0, 1)) * (radii[0] - RING_T - R_BALL - 4)
        a = rng.uniform(0, 2 * math.pi)
        p = np.array([CX + r * math.cos(a), CY + r * math.sin(a)])
        if all(np.hypot(*(p - q)) > 2 * R_BALL + 2 for q in pos):
            pos.append(p)
    pos = np.array(pos)
    ang = rng.uniform(0, 2 * math.pi, n)
    vel = np.stack([np.cos(ang), np.sin(ang)], 1) * rng.uniform(500, 800, (n, 1))

    inner = 0                      # index of innermost intact ring
    passing = np.zeros(n, bool)
    last_break = 0.0
    scores = np.zeros(n, int)
    events, frames = [], []
    dt = 1.0 / (FPS * SUB)
    t, win_t, winner = 0.0, None, None
    total_frames = None
    f = 0
    while True:
        widen = STALL_WIDEN * (t - last_break)
        frames.append(dict(pos=pos.copy(), inner=inner, t=t,
                           theta=(phase0 + omega * t).copy(), widen=widen, scores=scores.copy()))
        if total_frames is not None and f >= total_frames:
            break
        if t > max_t:
            return None
        for _ in range(SUB):
            vel[:, 1] += GRAV * dt
            pos += vel * dt
            t += dt
            if inner < N_RINGS:
                # ball-ball elastic collisions
                d = pos[:, None, :] - pos[None, :, :]
                dist = np.hypot(d[..., 0], d[..., 1])
                ii, jj = np.where(np.triu(dist < 2 * R_BALL, 1))
                for i, j in zip(ii, jj):
                    nv = (pos[i] - pos[j]) / max(dist[i, j], 1e-6)
                    overlap = 2 * R_BALL - dist[i, j]
                    pos[i] += nv * overlap / 2
                    pos[j] -= nv * overlap / 2
                    rel = np.dot(vel[i] - vel[j], nv)
                    if rel < 0:
                        vel[i] -= rel * nv
                        vel[j] += rel * nv
                # ring collision (only innermost intact ring matters)
                R = radii[inner]
                th = phase0[inner] + omega[inner] * t
                hg = GAP_ARC / 2 / R + STALL_WIDEN * (t - last_break)
                rel = pos - [CX, CY]
                dd = np.hypot(rel[:, 0], rel[:, 1])
                for i in np.where(dd + R_BALL > R - RING_T / 2)[0]:
                    a = math.atan2(rel[i, 1], rel[i, 0])
                    off = abs(wrap(a - th))
                    if passing[i] or off + 0.8 * R_BALL / R < hg:
                        passing[i] = True
                        if dd[i] > R:              # escaped through the gap -> ring breaks
                            scores[i] += 1
                            events.append(("break", t, inner, int(i), a))
                            inner += 1
                            last_break = t
                            passing[:] = False
                            if inner == N_RINGS:
                                win_t, winner = t, int(i)
                                events.append(("win", t, int(i)))
                                total_frames = f + 1 + int(AFTER_WIN * FPS)
                            break
                        continue
                    nv = rel[i] / dd[i]
                    vn = np.dot(vel[i], nv)
                    pos[i] = [CX, CY] + nv * (R - RING_T / 2 - R_BALL)
                    if vn > 0:
                        vel[i] -= 2 * vn * nv
                        # tiny tangential jitter avoids periodic orbits
                        tang = np.array([-nv[1], nv[0]])
                        vel[i] += tang * rng.normal(0, 40)
                        sp = np.hypot(*vel[i])
                        vel[i] *= min(max(sp, VMIN), VMAX) / sp
                        events.append(("bounce", t, int(i), float(sp)))
                for i in range(n):
                    if dd[i] + R_BALL <= R - RING_T / 2:
                        passing[i] = False
        f += 1
    return dict(seed=seed, frames=frames, events=events, win_t=win_t, winner=winner,
                radii=radii.tolist(), omega=omega.tolist(), phase0=phase0.tolist())


# ----------------------------------------------------------------------------- audio
SR = 48000
NOTE = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}


def midi(name, octv):
    return 12 * (octv + 1) + NOTE[name]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# progression Am - F - C - G, 2 s per chord
CHORDS = [["A", "C", "E"], ["F", "A", "C"], ["C", "E", "G"], ["G", "B", "D"]]


def chord_at(t):
    return CHORDS[int(t / 2.0) % 4]


def arp_notes(chord):
    out = []
    for o in (4, 5, 6):
        out += [midi(n, o) for n in chord]
    return sorted(out)


def pluck(f, dur=0.6, decay=5.5):
    tt = np.arange(int(dur * SR)) / SR
    env = np.exp(-decay * tt) * np.minimum(1, tt / 0.003)
    s = (np.sin(2 * np.pi * f * tt) + 0.45 * np.sin(4 * np.pi * f * tt) * np.exp(-6 * tt)
         + 0.18 * np.sin(6 * np.pi * f * tt) * np.exp(-9 * tt))
    return s * env


def bell(f, dur=1.6):
    tt = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * tt) * np.exp(-2.6 * tt)
            + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-5 * tt)) * np.minimum(1, tt / 0.002)


def noise_burst(dur, decay, rng, hp=True):
    s = rng.normal(0, 1, int(dur * SR)) * np.exp(-decay * np.arange(int(dur * SR)) / SR)
    if hp:
        s = np.diff(s, prepend=0)
    return s


def add(buf, sig, t, gain):
    i = int(t * SR)
    if i >= len(buf):
        return
    sig = sig[: len(buf) - i]
    buf[i:i + len(sig)] += gain * sig


def make_audio(sim, path):
    rng = np.random.default_rng(7)
    total = len(sim["frames"]) / FPS
    L = np.zeros(int((total + 0.5) * SR))
    Rr = np.zeros_like(L)
    last, idx = -1.0, 0
    for ev in sim["events"]:
        if ev[0] == "bounce":
            _, t, i, sp = ev
            if t - last < 0.075:
                continue
            last = t
            notes = arp_notes(chord_at(t))
            m = notes[idx % len(notes)]
            idx += 1
            g = 0.10 + 0.10 * (sp - VMIN) / (VMAX - VMIN)
            pan = 0.5 + 0.35 * math.sin(idx * 1.7)
            s = pluck(hz(m))
            add(L, s, t, g * (1 - pan) * 2)
            add(Rr, s, t, g * pan * 2)
        elif ev[0] == "break":
            _, t, ring, i, a = ev
            nb = noise_burst(0.35, 14, rng)
            add(L, nb, t, 0.10); add(Rr, nb, t, 0.10)
            lift = 12 if ring >= N_RINGS - 3 else 0
            for k, n in enumerate(chord_at(t)):
                b = bell(hz(midi(n, 5) + lift))
                add(L, b, t + 0.012 * k, 0.11); add(Rr, b, t + 0.012 * k, 0.11)
            tt = np.arange(int(0.25 * SR)) / SR
            thump = np.sin(2 * np.pi * (90 - 120 * tt) * tt) * np.exp(-14 * tt)
            add(L, thump, t, 0.35); add(Rr, thump, t, 0.35)
        elif ev[0] == "win":
            _, t, i = ev
            nb = noise_burst(1.8, 2.2, rng)
            add(L, nb, t, 0.12); add(Rr, nb, t, 0.12)
            tt = np.arange(int(1.2 * SR)) / SR
            boom = np.sin(2 * np.pi * (70 - 30 * tt) * tt) * np.exp(-3 * tt)
            add(L, boom, t, 0.55); add(Rr, boom, t, 0.55)
            # triumphant strum: C major over 3 octaves, then held
            for k, m in enumerate([60, 64, 67, 72, 76, 79, 84]):
                s = pluck(hz(m), dur=2.5, decay=1.2) + 0.5 * bell(hz(m + 12), 2.5)
                add(L, s, t + 0.35 + 0.045 * k, 0.07); add(Rr, s, t + 0.35 + 0.045 * k, 0.07)
    # soft pad following the chords until the win, then resolve
    tt = np.arange(len(L)) / SR
    pad = np.zeros_like(L)
    win_t = sim["win_t"]
    for c in range(int(total / 2) + 1):
        t0 = c * 2.0
        if t0 > total:
            break
        chord = CHORDS[c % 4] if t0 < win_t else ["C", "E", "G"]
        seg = (tt >= t0) & (tt < t0 + 2.0)
        local = tt[seg] - t0
        env = np.minimum(1, local / 0.4) * np.minimum(1, (2.0 - local) / 0.4)
        for n in chord:
            f0 = hz(midi(n, 3))
            pad[seg] += env * (np.sin(2 * np.pi * f0 * tt[seg]) + 0.3 * np.sin(2 * np.pi * 2.003 * f0 * tt[seg]))
    L += 0.022 * pad
    Rr += 0.022 * pad
    st = np.stack([L, Rr], 1)
    st = np.tanh(st * 1.4) / 1.4
    st /= max(1e-6, np.abs(st).max()) / 0.89
    pcm = (st * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# ----------------------------------------------------------------------------- render
def _render_chunk(args):
    sim_path, f0, f1, outp = args
    import skia
    with open(sim_path, "rb") as fh:
        sim = pickle.load(fh)
    frames, events = sim["frames"], sim["events"]
    radii = sim["radii"]
    n = len(COUNTRIES)
    info = skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType)
    surf = skia.Surface.MakeRaster(info)
    cv = surf.getCanvas()
    tf, tfb = skia.Typeface.MakeFromFile(FONT), skia.Typeface.MakeFromFile(FONT_B)
    flags = [skia.Image.open(os.path.join(FLAGS, c + ".png")) for c, _ in COUNTRIES]
    samp = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
    breaks = [e for e in events if e[0] == "break"]
    win = next(e for e in events if e[0] == "win")
    win_t, winner = win[1], win[2]

    def col(r, g, b, a=255):
        return skia.ColorSetARGB(int(max(0, min(255, a))), int(r), int(g), int(b))

    def ring_rgb(i):
        # teal -> violet -> hot pink across rings
        k = i / (N_RINGS - 1)
        stops = [(0.0, (40, 230, 210)), (0.5, (130, 110, 255)), (1.0, (255, 70, 160))]
        for (k0, c0), (k1, c1) in zip(stops, stops[1:]):
            if k <= k1:
                u = (k - k0) / (k1 - k0)
                return tuple(c0[j] + (c1[j] - c0[j]) * u for j in range(3))
        return stops[-1][1]

    def text(s, x, y, size, color, face=None, center=True, alpha=255):
        font = skia.Font(face or tf, size)
        w = font.measureText(s)
        p = skia.Paint(AntiAlias=True, Color=color)
        p.setAlphaf(alpha / 255)
        cv.drawString(s, x - (w / 2 if center else 0), y, font, p)
        return w

    def flag_ball(i, x, y, r, alpha=1.0):
        sh = skia.Paint(AntiAlias=True, Color=col(0, 0, 0, 120 * alpha))
        sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r * 0.25))
        cv.drawCircle(x, y + r * 0.18, r, sh)
        cv.save()
        path = skia.Path(); path.addCircle(x, y, r)
        cv.clipPath(path, doAntiAlias=True)
        p = skia.Paint(AntiAlias=True); p.setAlphaf(alpha)
        cv.drawImageRect(flags[i], skia.Rect(x - r, y - r, x + r, y + r), samp, p)
        cv.restore()
        st = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(2.5, r * 0.14),
                        Color=col(255, 255, 255, 255 * alpha))
        cv.drawCircle(x, y, r, st)

    def ease_out_back(u):
        u = min(max(u, 0), 1); c = 1.7
        return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2

    bg = skia.Paint(Shader=skia.GradientShader.MakeRadial(
        skia.Point(CX, CY), 1300, [col(28, 22, 58), col(10, 10, 24), col(4, 4, 10)], [0.0, 0.55, 1.0]))

    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
         "-pix_fmt", "yuv420p", "-profile:v", "high", outp], stdin=subprocess.PIPE)
    conf_rng = np.random.default_rng(3)
    confetti = [(conf_rng.uniform(0, W), conf_rng.uniform(-900, -50), conf_rng.uniform(-80, 80),
                 conf_rng.uniform(250, 520), conf_rng.uniform(0, 6.28), conf_rng.uniform(-8, 8),
                 [(255, 214, 64), (40, 230, 210), (255, 70, 160), (130, 110, 255), (255, 255, 255)][k % 5])
                for k in range(140)]

    for fi in range(f0, f1):
        fr = frames[fi]
        t = fi / FPS
        cv.drawPaint(bg)

        # --- header
        text("WHICH COUNTRY", CX, 205, 92, col(255, 255, 255))
        text("ESCAPES FIRST?", CX, 305, 92, col(255, 214, 64))
        left = N_RINGS - fr["inner"]
        pill = skia.Paint(AntiAlias=True, Color=col(255, 255, 255, 28))
        cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(CX - 150, 345, CX + 150, 405), 30, 30), pill)
        text(f"RINGS LEFT: {left}", CX, 388, 36, col(255, 255, 255), face=tfb)

        # --- rings
        inner = fr["inner"]
        for k in range(inner, N_RINGS):
            R = radii[k]
            hg = GAP_ARC / 2 / R + fr["widen"]
            th = fr["theta"][k]
            r, g, b = ring_rgb(k)
            path = skia.Path()
            path.addArc(skia.Rect(CX - R, CY - R, CX + R, CY + R),
                        math.degrees(th + hg), 360 - 2 * math.degrees(hg))
            glow = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=RING_T * 2.2,
                              Color=col(r, g, b, 150 if k == inner else 70),
                              StrokeCap=skia.Paint.kRound_Cap)
            glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))
            cv.drawPath(path, glow)
            line = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=RING_T,
                              Color=col(r, g, b), StrokeCap=skia.Paint.kRound_Cap)
            cv.drawPath(path, line)

        # --- ring break fragments + shockwave
        for (_, bt, ring, bi, ba) in breaks:
            age = t - bt
            if age < 0 or age > 1.6:
                continue
            R = radii[ring]
            r, g, b = ring_rgb(ring)
            if age < 0.35:
                u = age / 0.35
                sw = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=14 * (1 - u) + 1,
                                Color=col(255, 255, 255, 200 * (1 - u)))
                cv.drawCircle(CX, CY, R + 120 * u, sw)
            fr_rng = np.random.default_rng(ring * 101 + 5)
            segs = 28
            for s in range(segs):
                a0 = 2 * math.pi * s / segs
                sp = fr_rng.uniform(250, 650)
                spin = fr_rng.uniform(-6, 6)
                ox = math.cos(a0) * sp * age
                oy = math.sin(a0) * sp * age + 0.5 * GRAV * age * age
                alpha = 255 * max(0, 1 - age / 1.6)
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=RING_T,
                               Color=col(r, g, b, alpha), StrokeCap=skia.Paint.kRound_Cap)
                path = skia.Path()
                rr = R
                path.addArc(skia.Rect(CX - rr + ox, CY - rr + oy, CX + rr + ox, CY + rr + oy),
                            math.degrees(a0 + spin * age), 360 / segs * 0.7)
                cv.drawPath(path, p)
            # "+1" pop near the escaping ball
            if age < 0.9:
                px = CX + math.cos(ba) * (R + 30)
                py = CY + math.sin(ba) * (R + 30) - 80 * age
                text("+1", px, py, 46, col(255, 214, 64), alpha=255 * (1 - age / 0.9))

        # --- trails + balls
        for back in (6, 4, 2):
            if fi - back < 0:
                continue
            pp = frames[fi - back]["pos"]
            p = skia.Paint(AntiAlias=True, Color=col(255, 255, 255, 14 + (6 - back) * 4))
            for i in range(n):
                cv.drawCircle(pp[i, 0], pp[i, 1], R_BALL * (1 - back * 0.06), p)
        for i in range(n):
            x, y = fr["pos"][i]
            if -60 < x < W + 60 and -60 < y < H + 60:
                rr = R_BALL * (1.25 if i == winner and t >= win_t else 1.0)
                flag_ball(i, x, y, rr)

        # --- leaderboard
        sc = fr["scores"]
        order = sorted(range(n), key=lambda i: (-sc[i], i))[:5]
        top_y = 1470
        text("MOST RINGS BROKEN", CX, top_y, 34, col(255, 255, 255, 170), face=tfb)
        best = max(1, max(sc))
        for row, i in enumerate(order):
            y = top_y + 30 + row * 52
            on = sc[i] > 0
            a = 255 if on else 90
            flag_ball(i, 200, y + 20, 17, alpha=a / 255)
            text(COUNTRIES[i][1], 232, y + 33, 32, col(255, 255, 255, a), face=tfb, center=False)
            bw = 330 * sc[i] / best
            bar = skia.Paint(AntiAlias=True, Color=col(*ring_rgb(min(N_RINGS - 1, row * 2)), a))
            if bw > 0:
                cv.drawRRect(skia.RRect.MakeRectXY(skia.Rect(520, y + 8, 520 + bw, y + 32), 12, 12), bar)
            text(str(sc[i]), 880, y + 33, 34, col(255, 214, 64, a), center=False)

        # --- winner card
        if t >= win_t + 0.5:
            u = (t - win_t - 0.5)
            dim = skia.Paint(Color=col(0, 0, 0, min(170, 400 * u)))
            cv.drawRect(skia.Rect(0, 0, W, H), dim)
            for (x0, y0, vx, vy, a0, sa, c) in confetti:
                x = x0 + vx * u + 30 * math.sin(u * 3 + a0)
                y = y0 + vy * u
                if 0 < y < H:
                    p = skia.Paint(AntiAlias=True, Color=col(*c))
                    cv.save(); cv.translate(x, y); cv.rotate(math.degrees(a0 + sa * u))
                    cv.drawRect(skia.Rect(-9, -5, 9, 5), p); cv.restore()
            s = ease_out_back(u / 0.55)
            gl = skia.Paint(AntiAlias=True, Color=col(255, 214, 64, 120))
            gl.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
            cv.drawCircle(CX, 820, 175 * s, gl)
            flag_ball(winner, CX, 820, 160 * s)
            ua = min(1, max(0, (u - 0.25) / 0.3)) * 255
            text(COUNTRIES[winner][1], CX, 1090, 112 if len(COUNTRIES[winner][1]) < 10 else 96,
                 col(255, 255, 255), alpha=ua)
            text("ESCAPED FIRST!", CX, 1170, 64, col(255, 214, 64), alpha=ua)
            ub = min(1, max(0, (u - 1.4) / 0.3)) * 255
            text("Did your country win?", CX, 1300, 44, col(255, 255, 255), face=tfb, alpha=ub)
            text("Comment who races next ↓", CX, 1365, 44, col(40, 230, 210), face=tfb, alpha=ub)

        enc.stdin.write(surf.makeImageSnapshot().tobytes())
    enc.stdin.close()
    enc.wait()
    return outp


def render(sim_path, nframes, out_mp4, wav, procs=4):
    chunk = math.ceil(nframes / procs)
    parts = [(sim_path, a, min(nframes, a + chunk), os.path.join(OUT, f"part{k}.mp4"))
             for k, a in enumerate(range(0, nframes, chunk))]
    with Pool(len(parts)) as pool:
        files = pool.map(_render_chunk, parts)
    lst = os.path.join(OUT, "parts.txt")
    with open(lst, "w") as fh:
        fh.writelines(f"file '{f}'\n" for f in files)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    for f in files:
        os.remove(f)
    os.remove(lst)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["search", "all"])
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--lo", type=float, default=30)
    ap.add_argument("--hi", type=float, default=38)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    if a.cmd == "search":
        for s in range(1, 40):
            sim = simulate(s)
            if sim is None:
                print(s, "timeout"); continue
            br = [round(e[1], 1) for e in sim["events"] if e[0] == "break"]
            print(s, f"win={sim['win_t']:.1f}s", COUNTRIES[sim["winner"]][1], br, flush=True)
            if a.lo <= sim["win_t"] <= a.hi:
                print("fits:", s)
        return
    sim = simulate(a.seed)
    assert sim, "race did not finish"
    sp = os.path.join(OUT, f"sim_{a.seed}.pkl")
    with open(sp, "wb") as fh:
        pickle.dump(sim, fh)
    wav = os.path.join(OUT, f"audio_{a.seed}.wav")
    make_audio(sim, wav)
    mp4 = os.path.join(OUT, f"escape_seed{a.seed}.mp4")
    render(sp, len(sim["frames"]), mp4, wav)
    with open(os.path.join(OUT, f"result_{a.seed}.json"), "w") as fh:
        json.dump(dict(seed=a.seed, win_t=sim["win_t"], winner=COUNTRIES[sim["winner"]][1],
                       breaks=[(round(e[1], 2), COUNTRIES[e[3]][1]) for e in sim["events"] if e[0] == "break"]),
                  fh, ensure_ascii=False, indent=1)
    print("done", mp4, COUNTRIES[sim["winner"]][1], f"{sim['win_t']:.1f}s")


if __name__ == "__main__":
    main()
