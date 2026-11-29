# Original cinematic score + SFX for the cat film. Writes score.wav (48k stereo float).
import numpy as np, scipy.signal as ss, scipy.io.wavfile as wf, sys
SR = 48000
T = 28.9
N = int(T * SR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def t_(d): return np.arange(int(d * SR)) / SR
def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR); sig = sig[: max(0, N - i)]
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * gain * l * 1.414; R[i:i + len(sig)] += sig * gain * r * 1.414
def lp(x, fc, o=2): b, a = ss.butter(o, fc / (SR / 2)); return ss.lfilter(b, a, x)
def hp(x, fc, o=2): b, a = ss.butter(o, fc / (SR / 2), 'high'); return ss.lfilter(b, a, x)
def env(n, a, r):
    e = np.ones(n); na = int(a * SR); nr = int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 2
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.5
    return e

def string(m, dur, a=1.5, r=2.0, bright=1800):
    t = t_(dur); x = np.zeros_like(t)
    for det in (-0.07, 0.0, 0.06):
        f = hz(m + det) * (1 + 0.003 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6)))
        ph = 2 * np.pi * np.cumsum(f) / SR
        for k in range(1, 12):
            if f[0] * k > 9000: break
            x += np.sin(k * ph) / k
    x = lp(x, bright, 2) * env(len(t), a, r)
    return x / 6

def piano(m, dur=4.0, vel=1.0):
    t = t_(dur); f = hz(m); x = np.zeros_like(t)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        x += np.sin(2 * np.pi * fk * t) * np.exp(-t * (0.9 + 0.7 * k)) / k ** 1.2
    x *= np.minimum(1, t / 0.004)
    x = lp(x, 2600 + 1400 * vel)
    x[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))
    return x * 0.35 * vel

def boom(dur=4.0):
    t = t_(dur); f = 55 * np.exp(-t * 1.6) + 30
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.1)
    n = lp(rng.standard_normal(len(t)), 300, 4) * np.exp(-t * 7) * 0.8
    return np.tanh(1.6 * (x + n)) * 0.9

def riser(dur):
    t = t_(dur); n = rng.standard_normal(len(t)); y = np.zeros_like(t)
    seg = 2400
    for i in range(0, len(t), seg):
        fc = 300 + 5000 * (i / len(t)) ** 2
        b, a = ss.butter(2, [fc / (SR / 2) * 0.7, min(0.99, fc / (SR / 2) * 1.3)], 'band')
        y[i:i + seg] = ss.lfilter(b, a, n[i:i + seg])
    return y * (t / dur) ** 2.5 * 0.5

def whoosh(dur=0.9):
    t = t_(dur); n = rng.standard_normal(len(t)); y = np.zeros_like(t); seg = 1200
    for i in range(0, len(t), seg):
        p = i / len(t); fc = 400 + 2500 * np.sin(np.pi * p)
        b, a = ss.butter(2, [fc * 0.6 / (SR / 2), fc * 1.4 / (SR / 2)], 'band')
        y[i:i + seg] = ss.lfilter(b, a, n[i:i + seg])
    return y * np.sin(np.pi * t / dur) ** 2 * 0.45

def heartbeat():
    t = t_(0.5); f = 60 * np.exp(-t * 6) + 38
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.6

# ---- timeline (seconds) ----
TITLE, S3, S5, S6, S7, END = 7.55, 9.95, 19.34, 20.24, 22.49, 27.37
D2, A2, D3, F3, A3, Bb2, C3, G3 = 38, 45, 50, 53, 57, 46, 48, 55

# Act 1 — morning: low drone + sparse piano
add(string(D2, TITLE + 0.05, a=3.0, r=0.05, bright=700), 0.0, 0, 0.9)
add(string(A2, TITLE - 2 + 0.05, a=2.5, r=0.05, bright=900), 2.0, -0.3, 0.45)
add(string(D3 + 12, TITLE - 3.5 + 0.05, a=3.0, r=0.05, bright=2500), 3.5, 0.3, 0.18)
for st, m, v in [(0.6, 69, 0.7), (2.0, 65, 0.6), (3.2, 62, 0.65), (4.75, 74, 0.8), (5.9, 72, 0.6), (6.6, 69, 0.55)]:
    add(piano(m, 4.0, v), st, rng.uniform(-0.4, 0.4))
add(riser(1.6), TITLE - 1.6, 0, 0.9)

# Title hit
add(boom(4.5), TITLE, 0, 1.3)
for m, p in [(D2, 0), (A2, -0.2), (D3, 0.2), (F3, -0.4), (A3, 0.4)]:
    add(string(m, 3.0, a=0.02, r=2.6, bright=1200), TITLE, p, 0.5)

# Act 2 — the approach: heartbeat pulse + chords Dm Bb F C
for i, (st, ch) in enumerate([(S3, [D2, D3, F3, A3]), (S3 + 2.4, [Bb2 - 12, Bb2, D3, F3]),
                              (S3 + 4.8, [41, F3, A3, C3 + 12]), (S3 + 7.2, [36, G3, C3 + 12, 64])]):
    dur = 2.4 + 2.0 if i < 3 else (S5 - st) + 0.3
    for m in ch:
        add(string(m, dur, a=0.9, r=1.8, bright=1500 + 300 * i), st, rng.uniform(-0.5, 0.5), 0.42)
bt = S3
while bt < S5 - 0.2:
    add(heartbeat(), bt, 0, 0.9); add(heartbeat() * 0.5, bt + 0.22, 0, 0.9); bt += 1.2
mel = [(S3 + 0.4, 74), (S3 + 1.6, 76), (S3 + 2.4, 77), (S3 + 4.0, 74), (S3 + 4.8, 72),
       (S3 + 6.0, 69), (S3 + 7.2, 72), (S3 + 8.0, 76)]
for st, m in mel: add(piano(m, 3.5, 0.7), st, 0.2)
add(riser(1.2), S5 - 1.2, 0, 0.6)

# Lens pass whoosh, then the stare: everything drops to one high note
add(whoosh(1.0), S5 - 0.05, -0.6, 1.0)
add(string(81, S7 - S6 + 0.6, a=0.6, r=0.8, bright=4000), S6, 0.0, 0.2)
add(piano(62, 3.0, 0.5), S6 + 0.1, 0)

# Act 3 — walking away: warm resolution Bb F C Dm(add9)
for st, ch, d in [(S7, [Bb2 - 12, Bb2, D3, F3, 74], 2.2), (S7 + 2.0, [41, F3, A3, C3 + 12, 72], 2.2),
                  (S7 + 4.0, [D2, D3, A3, F3 + 12, 64], END + 1.45 - (S7 + 4.0))]:
    for m in ch:
        add(string(m, d, a=0.8, r=1.6 if d < 3 else 1.4, bright=1600), st, rng.uniform(-0.5, 0.5), 0.36)
for st, m in [(S7 + 0.2, 74), (S7 + 1.2, 72), (S7 + 2.2, 69), (S7 + 3.0, 72), (S7 + 4.0, 74), (S7 + 4.6, 76)]:
    add(piano(m, 4.0, 0.6), st, -0.2)
add(boom(3.0) * 0.5, END - 0.05, 0, 0.7)

# ---- reverb (synthetic hall) ----
ir_t = t_(3.2)
irL = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.75); irR = rng.standard_normal(len(ir_t)) * np.exp(-ir_t / 0.75)
irL = lp(hp(irL, 120), 5000); irR = lp(hp(irR, 120), 5000)
irL /= np.sqrt(np.sum(irL ** 2)); irR /= np.sqrt(np.sum(irR ** 2))
wetL = ss.fftconvolve(L, irL)[:N]; wetR = ss.fftconvolve(R, irR)[:N]
oL = L + 0.55 * wetL; oR = R + 0.55 * wetR
fade = np.ones(N); nf = int(1.2 * SR); fade[-nf:] = np.linspace(1, 0, nf) ** 2
out = np.stack([oL, oR], 1) * fade[:, None]
out = np.tanh(out / np.max(np.abs(out)) * 1.1) * 0.89
wf.write(sys.argv[1] if len(sys.argv) > 1 else 'score.wav', SR, out.astype(np.float32))
print('ok', out.shape)
