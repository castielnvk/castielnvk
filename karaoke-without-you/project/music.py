"""Original cinematic karaoke backing track (E-flat <-> G-flat loop, 73.85 BPM).
Everything is synthesised here from scratch - no samples, no source audio.
Usage: python3 music.py OUT_DIR
"""
import sys, os, numpy as np, soundfile as sf
from pedalboard import Pedalboard, Reverb, LowpassFilter, HighpassFilter, Compressor, Limiter, Gain

SR = 48000
BAR = 3.25                       # seconds per bar (matches the source video)
BEAT = BAR / 4
NBARS = 24
TAIL = 5.0
N = int((NBARS * BAR + TAIL) * SR)
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def bt(bar, beat=0.0): return bar * BAR + beat * BEAT

# chords: (bass root midi, voicing for pads, piano arp notes)
EB = dict(root=39, pad=[51, 55, 58, 65, 70], arp=[51, 58, 63, 65, 67, 70, 67, 65],
          hi=[75, 79, 82], choir=[63, 67, 70])
GB = dict(root=42, pad=[54, 58, 61, 65, 70], arp=[54, 61, 65, 66, 70, 73, 70, 65],
          hi=[73, 77, 78], choir=[61, 66, 70])
def chord(b): return EB if b % 2 == 0 else GB

def stereo(): return np.zeros((2, N))
def add(buf, sig, t, pan=0.0, gain=1.0):
    i = int(t * SR)
    if i >= N: return
    s = sig[: N - i] * gain
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    buf[0, i:i + len(s)] += s * l * 1.414
    buf[1, i:i + len(s)] += s * r * 1.414

def env_adsr(n, a, d, s, r, total):
    t = np.arange(n) / SR
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / max(d, 1e-3)))
    rel = np.clip((total - t) / r, 0, 1)
    return e * rel

# ---------------- instruments ----------------
def piano(m, dur, vel=0.6):
    """soft felt piano: inharmonic partials, hammer-felt lowpass, long decay"""
    f = hz(m); L = dur + 2.5; n = int(L * SR); t = np.arange(n) / SR
    B = 0.0004
    s = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > 9000: break
        amp = (0.9 ** k) / k ** 0.8 * (1.0 if k < 4 else 0.6)
        dec = 2.8 / (1 + 0.45 * k) * (220 / max(f, 80)) ** 0.25
        s += amp * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    att = np.minimum(t / 0.006, 1)
    rel = np.clip((dur + 0.35 - t) / 0.35, 0, 1) * 0.85 + 0.15 * np.exp(-np.maximum(t - dur, 0) / 0.6)
    return s * att * rel * vel * 0.18

def saw(f, n, detune_cents=0):
    t = np.arange(n) / SR
    ff = f * 2 ** (detune_cents / 1200)
    ph = (ff * t + rng.uniform()) % 1.0
    return 2 * ph - 1

def pad(m, dur, att=1.2, rel=1.8):
    n = int((dur + rel) * SR)
    s = sum(saw(hz(m), n, d) for d in (-9, -3, 4, 10)) / 4
    return s * env_adsr(n, att, 1.0, 1.0, rel, dur + rel) * 0.05

def strings_sus(m, dur, att=0.6, rel=1.2, bright=1.0):
    n = int((dur + rel) * SR); t = np.arange(n) / SR
    vib = 1 + 0.0035 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(t / 0.8, 1)
    ph = np.cumsum(hz(m) * vib) / SR
    s = 0
    for d in (-6, 0, 7):
        p = (ph * 2 ** (d / 1200) + rng.uniform()) % 1
        s = s + (2 * p - 1)
    return s / 3 * env_adsr(n, att, 1.0, 1.0, rel, dur + rel) * 0.06

def spiccato(m, vel=1.0):
    dur = 0.16; n = int(0.5 * SR); t = np.arange(n) / SR
    s = sum(saw(hz(m), n, d) for d in (-5, 5)) / 2
    e = np.minimum(t / 0.008, 1) * np.exp(-t / 0.09)
    return s * e * 0.07 * vel

def choir(m, dur):
    """'aah' : saw through vowel formants"""
    from scipy.signal import lfilter, iirpeak
    n = int((dur + 2.0) * SR); t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 4.6 * t + rng.uniform(0, 6))
    ph = np.cumsum(hz(m) * vib) / SR
    src = sum((2 * ((ph * 2 ** (d / 1200) + rng.uniform()) % 1) - 1) for d in (-8, 0, 8)) / 3
    out = np.zeros(n)
    for fc, q, g in ((750, 6, 1.0), (1150, 8, 0.6), (2600, 10, 0.25)):
        b, a = iirpeak(fc, q, fs=SR); out += lfilter(b, a, src) * g
    return out * env_adsr(n, 1.5, 1.0, 1.0, 2.0, dur + 2.0) * 0.12

def timpani(m, vel=1.0):
    n = int(3.0 * SR); t = np.arange(n) / SR
    f = hz(m) * (1 + 0.06 * np.exp(-t / 0.05))
    ph = np.cumsum(f) / SR
    s = (np.sin(2 * np.pi * ph) + 0.5 * np.sin(2 * np.pi * ph * 1.5) * np.exp(-t / 0.4)
         + 0.3 * np.sin(2 * np.pi * ph * 1.99) * np.exp(-t / 0.3))
    s *= np.exp(-t / 0.9)
    nz = rng.standard_normal(n) * np.exp(-t / 0.015) * 0.3
    from scipy.signal import butter, lfilter
    b, a = butter(2, 900 / (SR / 2)); nz = lfilter(b, a, nz)
    return (s + nz) * np.minimum(t / 0.002, 1) * 0.35 * vel

def boom(vel=1.0):
    """deep cinematic sub hit"""
    n = int(4.0 * SR); t = np.arange(n) / SR
    f = 32 + 60 * np.exp(-t / 0.08)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 1.4)
    return s * np.minimum(t / 0.003, 1) * 0.55 * vel

def swell(dur, f_lo=300, f_hi=3000):
    """soft filtered-noise riser (kept dark - no harsh hiss)"""
    from scipy.signal import butter, sosfilt
    n = int(dur * SR); t = np.arange(n) / SR
    nz = rng.standard_normal(n)
    out = np.zeros(n); blk = 2048
    for i in range(0, n, blk):
        fr = f_lo * (f_hi / f_lo) ** (i / n)
        sos = butter(2, [fr * 0.7, fr * 1.4], btype='band', fs=SR, output='sos')
        out[i:i + blk] = sosfilt(sos, nz[i:i + blk])
    e = (t / dur) ** 2.5
    return out * e * 0.25

def cello(m, dur):
    return strings_sus(m, dur, att=0.35, rel=0.9) * 1.6

# ---------------- arrangement ----------------
P = stereo(); PADS = stereo(); STR = stereo(); PERC = stereo(); FX = stereo(); CH = stereo()

for b in range(NBARS):
    c = chord(b)
    sec = 'intro' if b < 4 else 'v1' if b < 12 else 'v2' if b < 20 else 'outro'
    last = b == NBARS - 1

    # piano: 8th-note arpeggio (half-time feel in outro), left hand root
    if not last:
        lh_vel = 0.55 if sec != 'v2' else 0.7
        add(P, piano(c['root'] + 12, BAR * 0.95, lh_vel), bt(b), -0.15)
        add(P, piano(c['root'], BAR * 0.95, lh_vel * 0.7), bt(b), -0.2)
        step = 0.5 if sec in ('v1', 'v2') or b >= 2 else 1.0
        for k, m in enumerate(c['arp'][:: (1 if step == 0.5 else 2)]):
            v = 0.42 + 0.12 * (k % 2 == 0) + (0.08 if sec == 'v2' else 0)
            if sec == 'intro' and b < 2: v *= 0.85
            if sec == 'outro': v *= 0.8
            add(P, piano(m, BEAT * step * 1.6, v), bt(b, k * step), 0.15 * ((k % 3) - 1))
        if sec == 'v2' or sec == 'outro':  # high sparkle notes
            for k, m in enumerate(c['hi']):
                add(P, piano(m, BEAT, 0.25), bt(b, 0.5 + k * 1.33), 0.45)
    else:
        for m in [27, 39, 51, 58, 63, 67, 70, 75]:
            add(P, piano(m, 4.5, 0.55), bt(b) + (0.03 * (m > 60)), 0)

    # warm pad from bar 1
    if b >= 1:
        g = 0.6 if b == 1 else (1.0 if sec != 'v2' else 1.25)
        for i, m in enumerate(c['pad']):
            add(PADS, pad(m, BAR + (2.5 if last else 0), att=1.0 if b > 1 else 2.5), bt(b), (-0.5 + i * 0.25), g)

    # cello / low strings from bar 2
    if b >= 2:
        g = 0.7 if sec == 'intro' else 1.0 if sec != 'v2' else 1.3
        add(STR, cello(c['root'] + 12, BAR + (3 if last else -0.05)), bt(b), -0.35, g)
        if sec in ('v2',) or last or b == 20:
            add(STR, cello(c['root'], BAR - 0.05 + (3 if last else 0)), bt(b), -0.2, 0.9)

    # verse 1, second half: violas enter (top-line counter melody, long notes)
    if 8 <= b < 12 or sec == 'v2' or b == 20:
        line = {0: [70, 67], 1: [70, 73]}[b % 2] if sec != 'v2' else {0: [79, 82], 1: [78, 77]}[b % 2]
        g = 0.8 if sec == 'v1' else 1.1
        add(STR, strings_sus(line[0], BAR / 2 + 0.2, att=0.5), bt(b), 0.35, g)
        add(STR, strings_sus(line[1], BAR / 2, att=0.4), bt(b, 2), 0.35, g)

    # verse 2: spiccato ostinato, choir, timpani pulse
    if sec == 'v2':
        osc = [c['pad'][0] + 12, c['pad'][2] + 12] if b % 2 == 0 else [c['pad'][0] + 12, c['pad'][2] + 12]
        for k in range(8):
            m = osc[k % 2]
            add(STR, spiccato(m, 0.9 if k % 4 == 0 else 0.6), bt(b, k * 0.5), 0.25 if k % 2 else -0.25,
                0.8 + 0.4 * ((b - 12) / 8))
        for i, m in enumerate(c['choir']):
            add(CH, choir(m, BAR), bt(b), -0.4 + 0.4 * i, 0.9 + 0.3 * ((b - 12) / 8))
        tm = c['root'] + 12 - 12 * (c['root'] > 40)
        add(PERC, timpani(tm, 0.9), bt(b), -0.1)
        add(PERC, timpani(tm, 0.5), bt(b, 2.5), -0.1)
        if b in (17, 19):  # build fills
            for k, x in enumerate((3.0, 3.25, 3.5, 3.75)):
                add(PERC, timpani(tm, 0.35 + 0.12 * k), bt(b, x), 0.1)

# transitions
add(FX, swell(BAR * 1.0), bt(3), 0, 0.6)           # into verse 1
add(PERC, boom(0.5), bt(4))
add(FX, swell(BAR * 2.0, 200, 2500), bt(10), 0, 0.9)  # into verse 2
add(PERC, boom(1.0), bt(12))
add(FX, swell(BAR * 1.0, 200, 2500), bt(19), 0, 0.8)
add(PERC, boom(1.0), bt(20))
add(PERC, timpani(39, 1.0), bt(20))
add(PERC, boom(0.7), bt(23))
add(PERC, timpani(39, 0.6), bt(23))

# ---------------- mix ----------------
def fx(buf, board):
    return board(buf.astype(np.float32), SR)

P = fx(P, Pedalboard([LowpassFilter(5500), Reverb(room_size=0.7, damping=0.6, wet_level=0.25, dry_level=0.85, width=1.0)]))
PADS = fx(PADS, Pedalboard([HighpassFilter(90), LowpassFilter(2200), Reverb(room_size=0.9, damping=0.5, wet_level=0.45, dry_level=0.6)]))
STR = fx(STR, Pedalboard([HighpassFilter(45), LowpassFilter(4200), Reverb(room_size=0.88, damping=0.5, wet_level=0.4, dry_level=0.7)]))
CH = fx(CH, Pedalboard([HighpassFilter(150), LowpassFilter(4000), Reverb(room_size=0.95, damping=0.4, wet_level=0.6, dry_level=0.4)]))
PERC = fx(PERC, Pedalboard([LowpassFilter(3000), Reverb(room_size=0.85, damping=0.6, wet_level=0.3, dry_level=0.9)]))
FX = fx(FX, Pedalboard([LowpassFilter(3500), Reverb(room_size=0.9, wet_level=0.5, dry_level=0.6)]))

mix = 1.0 * P + 0.9 * PADS + 1.0 * STR + 0.55 * CH + 1.0 * PERC + 0.6 * FX
mix = Pedalboard([HighpassFilter(28), Compressor(threshold_db=-16, ratio=2.0, attack_ms=30, release_ms=250)])(mix.astype(np.float32), SR)

# loudness: target ~ -16 LUFS (leaves room for the singer), true-peak safe
import pyloudnorm as pyln
meter = pyln.Meter(SR)
lufs = meter.integrated_loudness(mix.T)
mix = mix * 10 ** ((-16 - lufs) / 20)
mix = Pedalboard([Limiter(threshold_db=-3.0, release_ms=200)])(mix.astype(np.float32), SR)
mix = mix * 10 ** ((-16 - meter.integrated_loudness(mix.T)) / 20)
mix = mix * min(1.0, 10 ** (-1.5 / 20) / np.abs(mix).max())
fade = np.ones(mix.shape[1]); fl = int(1.5 * SR); fade[-fl:] = np.linspace(1, 0, fl) ** 2
mix *= fade

out = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(out, exist_ok=True)
sf.write(os.path.join(out, 'karaoke_minus.wav'), mix.T, SR, subtype='PCM_24')
print('LUFS before norm', lufs, 'dur', mix.shape[1] / SR)
