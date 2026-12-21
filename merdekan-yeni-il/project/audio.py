"""Audio mix: live orchestra (clip 6) as the bed, singer's own live voice for his section,
soft synthesized whooshes at transitions, a low thump on the title and a shutter on the freeze."""
import subprocess, sys, numpy as np
from timeline import SRC, SINGER, BED_OFFSET_A, BED_OFFSET_B, DUR, SFX

SR = 48000

def load(path, start, dur):
    a = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", path, "-t", f"{dur:.3f}",
                        "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(a, np.float32).reshape(-1, 2).copy()
    n = int(round(dur * SR))
    if len(x) < n:
        x = np.vstack([x, np.zeros((n - len(x), 2), np.float32)])
    return x[:n]

def ramp(n, up=True):
    r = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))
    return (r if up else r[::-1])[:, None].astype(np.float32)

N = int(DUR * SR)
out = np.zeros((N, 2), np.float32)

# --- bed: clip 6, two pieces around the singer section
s0, s1 = SINGER["T0"], SINGER["T1"]
xf = int(0.12 * SR)
A = load(SRC[6], BED_OFFSET_A, s0 + 0.12)
A[-xf:] *= ramp(xf, False)
out[:len(A)] += A
B = load(SRC[6], s1 - 0.12 + BED_OFFSET_B, DUR - s1 + 0.12)
B[:xf] *= ramp(xf, True)
i = int((s1 - 0.12) * SR)
out[i:i + len(B)] += B[:N - i]
# --- singer: clip 2 own audio (lip-sync genuine)
C = load(SRC[2], SINGER["src"] - 0.12, s1 - s0 + 0.24)
C[:xf] *= ramp(xf, True); C[-xf:] *= ramp(xf, False)
i = int((s0 - 0.12) * SR)
out[i:i + len(C)] += C * 1.0

# --- end fade
fo0 = DUR - 2.6
k = int(fo0 * SR)
out[k:] *= ramp(N - k, False) ** 1.5

# --- SFX (soft, low-passed)
rng = np.random.default_rng(7)

def lowpass(x, fc):
    # simple one-pole run twice
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x); s = 0.0
    for _ in range(2):
        s = 0.0
        for j in range(len(x)):
            s = (1 - a) * x[j] + a * s
            y[j] = s
        x = y.copy()
    return y

def whoosh(dur=0.5):
    n = int(dur * SR)
    noise = rng.standard_normal(n).astype(np.float32)
    # sweep via varying low-pass: approximate by mixing two filtered versions
    lo = lowpass(noise, 600); hi = lowpass(noise, 2600) - lowpass(noise, 500)
    t = np.linspace(0, 1, n)
    mix = lo * (1 - t) + hi * t
    env = np.where(t < 0.7, (t / 0.7) ** 2, ((1 - t) / 0.3) ** 1.5)
    w = mix * env
    return (w / (np.abs(w).max() + 1e-9)).astype(np.float32)

def thump():
    n = int(0.7 * SR); t = np.arange(n) / SR
    f = 62 * np.exp(-t * 2.5) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
    return (s / np.abs(s).max()).astype(np.float32)

def shutter():
    n = int(0.16 * SR); y = np.zeros(n, np.float32)
    for off, g in ((0, 1.0), (int(0.065 * SR), 0.7)):
        m = int(0.012 * SR)
        b = rng.standard_normal(m).astype(np.float32) * np.exp(-np.linspace(0, 6, m))
        b = lowpass(b, 3500) - lowpass(b, 700)
        y[off:off + m] += b * g
    return y / (np.abs(y).max() + 1e-9)

W = whoosh(); TH = thump(); SH = shutter()
def place(sig, t, gain_db, peak_at_end=False):
    g = 10 ** (gain_db / 20)
    st = int(t * SR) - (int(len(sig) * 0.7) if peak_at_end else 0)
    st = max(0, st)
    e = min(N, st + len(sig))
    out[st:e] += (sig[:e - st] * g)[:, None]

for kind, t in SFX:
    if kind == "whoosh": place(W, t, -24, peak_at_end=True)
    elif kind == "thump": place(TH, t, -18)
    elif kind == "shutter": place(SH, t, -22)

# --- loudness to about -14 LUFS (ffmpeg loudnorm two-pass simplified: write then normalize)
tmp = sys.argv[1]
out.astype(np.float32).tofile(tmp + ".f32")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp + ".f32",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), tmp], check=True)
print("audio ok", tmp)
