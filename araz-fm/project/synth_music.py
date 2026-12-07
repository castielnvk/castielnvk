"""Synthesize an emotional cinematic score + sound design for the Araz FM video.
Outputs music.wav and fx.wav (48 kHz stereo) aligned to the edit timeline."""
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
TOTAL = 51.0
N = int(SR * TOTAL)
rng = np.random.default_rng(7)

def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
def env_adsr(n, a, r, sustain_len):
    t = np.arange(n) / SR
    e = np.ones(n)
    ai = int(a * SR); e[:ai] = np.linspace(0, 1, ai) ** 1.5 if ai else 1
    rs = int(sustain_len * SR)
    if rs < n:
        rel = np.exp(-(t[rs:] - t[rs]) / max(r / 4, 1e-3))
        e[rs:] *= rel
    return e

def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)

L = np.zeros(N); R = np.zeros(N)
strL = np.zeros(N); strR = np.zeros(N)

def add(buf_l, buf_r, sig, start, pan=0.0, gain=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i: return
    gl = np.cos((pan + 1) * np.pi / 4) * gain; gr = np.sin((pan + 1) * np.pi / 4) * gain
    buf_l[i:j] += sig[:j - i] * gl; buf_r[i:j] += sig[:j - i] * gr

# ---------- strings pad (additive band-limited saw, detuned, vibrato) ----------
def string_note(m, dur, amp, attack=1.4, release=1.8, bright=1.0):
    n = int((dur + release) * SR); t = np.arange(n) / SR
    f0 = mtof(m)
    out = np.zeros(n)
    for det in (-7, 0, 6):
        f = f0 * 2 ** (det / 1200)
        vib = 1 + 0.0025 * np.sin(2 * np.pi * (5.1 + det * 0.03) * t + rng.uniform(0, 6))
        phase = 2 * np.pi * np.cumsum(f * vib) / SR
        kmax = int(min(18, 3800 * bright / f))
        for k in range(1, max(kmax, 1) + 1):
            out += np.sin(k * phase + rng.uniform(0, 6)) * (1 / k ** 1.25)
    out /= 3
    return out * env_adsr(n, attack, release, dur) * amp

# ---------- piano (inharmonic additive, decaying) ----------
def piano_note(m, vel=0.5, length=4.5):
    n = int(length * SR); t = np.arange(n) / SR
    f0 = mtof(m); B = 0.0003
    out = np.zeros(n)
    for k in range(1, 12):
        fk = k * f0 * np.sqrt(1 + B * k * k)
        if fk > 9000: break
        decay = (1.2 + 3.0 * (60 / m)) / (1 + 0.35 * (k - 1))
        out += np.sin(2 * np.pi * fk * t) * (1 / k ** 1.6) * np.exp(-t / decay)
    atk = int(0.004 * SR); out[:atk] *= np.linspace(0, 1, atk)
    # gentle hammer noise
    hn = lp(rng.standard_normal(int(0.03 * SR)), 2500) * np.exp(-np.arange(int(0.03 * SR)) / (0.006 * SR)) * 0.05
    out[:len(hn)] += hn
    out *= np.exp(-np.maximum(t - (length - 0.6), 0) / 0.15)  # tail fade
    return out * vel

def bass_note(m, dur, amp):
    n = int((dur + 1.5) * SR); t = np.arange(n) / SR; f = mtof(m)
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    return s * env_adsr(n, 0.8, 1.5, dur) * amp

C = {  # voicings
    'Dm': [50, 53, 57, 62], 'Bb': [46, 50, 53, 58], 'F': [48, 53, 57, 60],
    'C': [48, 52, 55, 60], 'D': [50, 54, 57, 62], 'Csus': [48, 53, 55, 60],
}
BASS = {'Dm': 38, 'Bb': 34, 'F': 41, 'C': 36, 'D': 38, 'Csus': 36}

# (start, end, chord, amp, high_octave)
prog = [
    (0.0, 4.9, 'Dm', 0.10, False),
    (4.9, 8.0, 'Dm', 0.16, False), (8.0, 11.0, 'Bb', 0.18, False),
    (11.0, 14.4, 'Dm', 0.22, False), (14.4, 17.8, 'Bb', 0.25, False),
    (17.8, 21.1, 'F', 0.29, False), (21.1, 24.5, 'C', 0.33, False),
    (24.5, 28.2, 'Bb', 0.42, True), (28.2, 30.05, 'F', 0.45, True), (30.05, 31.9, 'Csus', 0.47, True),
    (31.9, 33.6, 'F', 0.34, False), (33.6, 35.4, 'C', 0.36, False),
    (35.4, 37.1, 'Dm', 0.38, False), (37.1, 38.8, 'Bb', 0.40, True),
    (38.8, 40.2, 'Bb', 0.46, True), (40.2, 41.5, 'C', 0.55, True),
    (41.5, 46.0, 'D', 0.55, True), (46.0, 49.5, 'D', 0.30, False),
]
for i, (s, e, ch, a, hi) in enumerate(prog):
    dur = e - s + 0.35
    for j, m in enumerate(C[ch]):
        add(strL, strR, string_note(m, dur, a * 0.22, attack=1.0 if s > 0 else 2.5), s, pan=-0.5 + j * 0.33)
        if hi:
            add(strL, strR, string_note(m + 12, dur, a * 0.10, attack=1.2, bright=0.8), s, pan=0.6 - j * 0.4)
    add(L, R, bass_note(BASS[ch], dur, a * 0.55), s, 0.0)
# low drone through 1989 section
dr = string_note(26, 31.0, 0.05, attack=3.0, release=2.0, bright=0.4)
add(strL, strR, dr, 0.0, 0.0)

# piano melody / arpeggios
pn = [(1.2, 74, .25), (3.0, 69, .22),
      (5.0, 62, .30), (6.2, 65, .28), (7.4, 69, .30), (8.3, 70, .30), (9.5, 69, .26), (10.4, 65, .24)]
for s, e, ch, a, hi in prog[3:7]:
    tones = [x + 12 for x in C[ch]]
    for k, m in enumerate(tones):
        pn.append((s + k * 0.85, m, 0.20 + a * 0.3))
pn += [(24.6, 74, .45), (25.5, 72, .40), (26.4, 72, .42), (27.3, 69, .40), (28.3, 67, .40),
       (29.2, 72, .42), (30.1, 69, .40), (31.0, 74, .38)]
for s, e, ch, a, hi in prog[10:14]:
    tones = [x + 12 for x in C[ch]]
    patt = [0, 1, 2, 3, 2, 1, 0, 2]
    t = s
    for p in patt:
        if t >= e - 0.05: break
        pn.append((t, tones[p], 0.26)); t += 0.425
pn += [(41.5, m, .30) for m in [50, 54, 57, 62, 66, 69, 74]]
pn += [(43.0, 78, .32), (44.2, 76, .30), (45.4, 74, .32), (47.0, 69, .26), (48.5, 74, .22)]
for s, m, v in pn:
    add(L, R, piano_note(m, v), s, pan=(m - 64) / 40)

# ---------- reverb ----------
def make_ir(sec, seed):
    r = np.random.default_rng(seed); n = int(sec * SR); t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-t / (sec / 6.5))
    ir = lp(ir, 6000); ir[:int(0.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
    return ir
irL, irR = make_ir(3.2, 1), make_ir(3.2, 2)
def verb(x, ir, wet):
    w = fftconvolve(x, ir)[:N]
    return x * (1 - wet) + w * wet * 1.0
mL = verb(L, irL, 0.35) + verb(strL, irL, 0.55)
mR = verb(R, irR, 0.35) + verb(strR, irR, 0.55)
mus = np.stack([mL, mR], 1)
# fade in / out
t = np.arange(N) / SR
mus *= np.clip(t / 1.5, 0, 1)[:, None]
mus *= np.clip((TOTAL - t) / 3.0, 0, 1)[:, None]
mus /= np.max(np.abs(mus)) + 1e-9
mus *= 0.8
sf.write('music.wav', mus.astype(np.float32), SR)

# ---------- sound design ----------
fx = np.zeros((N, 2))
def addfx(sig, start, gain=1.0, stereo_jit=False):
    i = int(start * SR); j = min(N, i + len(sig))
    if sig.ndim == 1: sig = np.stack([sig, sig], 1)
    fx[i:j] += sig[:j - i] * gain

# VHS hiss over the 1989 parts (0-31.9 and 38.8-42.6)
hiss = hp(rng.standard_normal(N), 3000) * 0.010
mask = ((t < 31.9) | ((t > 38.8) & (t < 42.6))).astype(float)
mask = np.convolve(mask, np.ones(int(0.2 * SR)) / int(0.2 * SR), 'same')
fx += np.stack([hiss * mask, hp(rng.standard_normal(N), 3000) * 0.010 * mask], 1)
# wind in the snow scenes
wl = bp(np.cumsum(rng.standard_normal(N)) * 0.002, 150, 900)
lfo = 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t) * np.sin(2 * np.pi * 0.037 * t + 1)
wmask = np.clip(np.minimum(t / 1.0, (31.9 - t) / 1.0), 0, 1)
wind = wl / (np.max(np.abs(wl)) + 1e-9) * 0.06 * lfo * wmask
fx += np.stack([wind, np.roll(wind, 2400)], 1)
# VHS static burst at start
n0 = int(0.7 * SR)
st = hp(rng.standard_normal(n0), 800) * np.exp(-np.arange(n0) / (0.25 * SR)) * 0.22
addfx(st, 0.0)

def boom(gain, length=2.2, f1=70, f2=32):
    n = int(length * SR); tt = np.arange(n) / SR
    f = f2 + (f1 - f2) * np.exp(-tt / 0.15)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.7)
    s += lp(rng.standard_normal(n), 400) * np.exp(-tt / 0.08) * 0.5
    return s * gain
addfx(boom(0.35), 4.9)            # cut to 1989
addfx(boom(0.55, f1=90), 22.8)    # fence post hits the ground
th = lp(rng.standard_normal(int(0.25 * SR)), 1800) * np.exp(-np.arange(int(0.25 * SR)) / (0.04 * SR)) * 0.35
addfx(th, 22.8)
addfx(boom(0.75, 3.0), 41.5)      # "qovuşdurdu"
# riser into the 1989 -> today transition, then tape-glitch
rn = int(2.0 * SR); rt = np.arange(rn) / SR
riser = bp(rng.standard_normal(rn), 400, 6000) * (rt / 2.0) ** 2.5 * 0.18
addfx(riser, 29.9)
gl = hp(rng.standard_normal(int(0.25 * SR)), 1500) * 0.25 * (rng.random(int(0.25 * SR)) > 0.5)
addfx(gl, 31.85)
addfx(boom(0.4), 31.9)
fx = verb(fx[:, 0], irL, 0.2)[:, None] * [1, 0] + verb(fx[:, 1], irR, 0.2)[:, None] * [0, 1]
fx = np.clip(fx, -1, 1)
sf.write('fx.wav', fx.astype(np.float32), SR)
print('ok', mus.shape, np.max(np.abs(fx)))
