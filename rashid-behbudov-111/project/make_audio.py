"""Build each slide's soundtrack (radio-tuning static + song excerpt) and its per-frame spectrum.

Usage: python3 make_audio.py plan.json
plan.json: [{"i":1,"dur":6,"src":"songs/x.mp3","start":12.3}, ...]
Writes aud/aNN.wav and aud/bNN.json (72 bar values per frame at 25 fps).
"""
import json, subprocess, sys, os
import numpy as np

SR, FPS = 44100, 25
os.makedirs("aud", exist_ok=True)

def load(src, start, dur):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", src,
                          "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    n = int(dur * SR)
    if len(a) < n:
        a = np.vstack([a, np.zeros((n - len(a), 2), np.float32)])
    return a[:n]

def static(dur, seed):
    """Band-limited noise with a sweeping whistle: the sound of turning a radio dial."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    noise = rng.standard_normal(n).astype(np.float32)
    # crude band-pass: difference of moving averages
    k1, k2 = 3, 40
    hp = noise - np.convolve(noise, np.ones(k2) / k2, "same")
    bp = np.convolve(hp, np.ones(k1) / k1, "same")
    sweep = 0.12 * np.sin(2 * np.pi * (1800 * t - 1400 * t ** 2 / dur))
    env = np.minimum(1, t / 0.05) * np.clip((dur - t) / (dur * 0.6), 0, 1)
    s = (0.35 * bp / np.abs(bp).max() + sweep) * env
    return np.stack([s, s], 1).astype(np.float32)

plan = json.load(open(sys.argv[1]))
for p in plan:
    i, dur = p["i"], p["dur"]
    n = int(dur * SR)
    out = np.zeros((n, 2), np.float32)
    st_len = 0.7
    out[: int(st_len * SR)] += static(st_len, i) * 0.8
    lead = 0.45  # song fades in under the static
    song = load(p["src"], p["start"] - lead, dur - 0.6 + lead)
    fade_in = np.minimum(1, np.arange(len(song)) / (lead * SR))[:, None]
    tail = int(0.35 * SR)
    fo = np.ones(len(song)); fo[-tail:] = np.linspace(1, 0, tail)
    song = song * fade_in * fo[:, None]
    off = int((0.6 - lead) * SR)
    out[off: off + len(song)] += song[: n - off]
    out = np.clip(out, -0.98, 0.98)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    f"aud/a{i:02d}.wav"], input=out.tobytes())
    # spectrum: 36 log bands, mirrored to 72 bars around the record
    mono = out.mean(1)
    win = 2048; edges = np.geomspace(90, 9000, 37)
    freqs = np.fft.rfftfreq(win, 1 / SR)
    frames = []
    for f in range(int(dur * FPS)):
        c = int(f / FPS * SR); seg = mono[max(0, c - win // 2): c + win // 2]
        seg = np.pad(seg, (0, win - len(seg)))
        mag = np.abs(np.fft.rfft(seg * np.hanning(win)))
        idx = np.searchsorted(freqs, edges)
        bands = [mag[a:max(b, a + 1)].mean() + 1e-9 for a, b in zip(idx, idx[1:])]
        frames.append(np.log10(np.array(bands)))
    F = np.array(frames)
    lo, hi = np.percentile(F, 20), np.percentile(F, 99)
    F = np.clip((F - lo) / (hi - lo), 0, 1) ** 1.4
    sm = np.zeros_like(F)
    for k in range(len(F)):  # fast attack, slow release
        prev = sm[k - 1] if k else F[k]
        sm[k] = np.where(F[k] > prev, F[k], prev * 0.82 + F[k] * 0.18)
    bars = np.concatenate([sm, sm[:, ::-1]], 1)
    json.dump(np.round(bars, 3).tolist(), open(f"aud/b{i:02d}.json", "w"))
    print("slide", i, "ok")
