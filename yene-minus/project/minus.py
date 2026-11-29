"""«Yenə» — original cinematic orchestral backing track (minus), male key.
Harmony/form follow the original song (A minor, 85 BPM); the key is transposed by TRANSPOSE
semitones (default -5 -> E minor). Every sound is synthesised here: no samples, no source audio.
Usage: python3 minus.py OUT.wav [TRANSPOSE]
"""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, lfilter, iirpeak
from pedalboard import Pedalboard, Reverb, LowpassFilter, HighpassFilter, Compressor, Limiter
import pyloudnorm as pyln

OUT = sys.argv[1]
TR = int(sys.argv[2]) if len(sys.argv) > 2 else -5
SR = 44100
BPM = 85.0
BEAT = 60 / BPM; BAR = 4 * BEAT
START = 1.0                                   # first bar starts here
rng = np.random.default_rng(11)

# ---------------- form (original key; chords per half bar) ----------------
INTRO = [('Am', 'Am/C'), ('F', 'F'), ('Em7', 'Em7'), ('Dm7', 'G7'), ('C', 'Cmaj7'), ('Bm7', 'Bm7'), ('E7no3', 'E7'), ('E7', 'E7')]
#('Am', 'Am'), ('F', 'F'), ('E', 'E'), ('Dm', 'G'), ('C', 'C'), ('Bm7', 'Bm7'), ('E', 'E'), ('E', 'E7')]
VERSE = [('Am/G', 'Am/G'), ('Fmaj7', 'Dm/C'), ('E7no3', 'Em7'), ('Am', 'Am/B'), ('Dm7', 'G7'), ('Cmaj7', 'Cmaj7'), ('Bm7b5', 'Bm7/F#'), ('E', 'E7')]
#('Am/G', 'Am/G'), ('F', 'Faug/C#'), ('E', 'E7'), ('Am', 'Am/B'), ('Dm', 'G7'), ('Cmaj7', 'Cmaj7'), ('Bm7', 'Bm7'), ('Esus4', 'E7')]
VERSE3 = VERSE[:6] + [('Dm/F', 'D7/F#'), ('E/G#', 'E7')]
CHORUS = [('Fmaj7', 'E7/B'), ('Am', 'Dm/C'), ('Fmaj7', 'E7/D'), ('Am', 'C'), ('Fmaj7', 'E7/B'), ('Am', 'Am/G'), ('Fmaj7', 'E7'), ('Am', 'Am/B')]
#('Fmaj7', 'E7'), ('Am', 'Dm'), ('Fmaj7', 'E7'), ('Am', 'C'), ('Fmaj7', 'E7'), ('Am', 'G'), ('Fmaj7', 'E7'), ('Am', 'Am')]
BRIDGE_A = [('Am', 'Am'), ('F', 'F/G'), ('C', 'Em7'), ('Am', 'Am'), ('Am', 'Am'), ('F', 'F'), ('F', 'C/E')]
#('Am', 'Am'), ('F', 'C'), ('C', 'Em'), ('Am', 'Am'), ('Am', 'Am'), ('F', 'F'), ('F', 'E')]
BRIDGE_B = [('Am', 'Am/G'), ('Fmaj7', 'Em'), ('Em', 'G/D'), ('Am7', 'Am/E'), ('Dm/A', 'G7'), ('Cmaj7', 'Cmaj7'), ('Bm7b5', 'E7'), ('E7no3', 'E7')]
#('Am', 'G'), ('F', 'E'), ('Em', 'G'), ('Am', 'E'), ('Dm', 'G7'), ('C', 'Em'), ('Bm7b5', 'E'), ('E', 'E7')]
ENDING = [('Am', 'Am'), ('Am', 'Am')]
FORM = [('intro', INTRO), ('verse1', VERSE), ('verse2', VERSE), ('chorus1', CHORUS), ('verse3', VERSE3),
        ('chorus2', CHORUS), ('bridgeA', BRIDGE_A), ('bridgeB', BRIDGE_B), ('chorus3', CHORUS), ('ending', ENDING)]

PC = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
QUAL = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10],
        'm7b5': [0, 3, 6, 10], 'sus4': [0, 5, 7], 'aug': [0, 4, 8], '7no3': [0, 7, 10]}

def parse(name):
    """-> (bass pitch class, list of chord pitch classes), transposed"""
    main, _, bass = name.partition('/')
    root = main[:2] if len(main) > 1 and main[1] == '#' else main[:1]
    q = main[len(root):]
    r = (PC[root] + TR) % 12
    pcs = [(r + i) % 12 for i in QUAL[q]]
    b = (PC[bass] + TR) % 12 if bass else r
    return b, pcs

def nearest(pc, around):
    """midi note with pitch class pc closest to 'around'"""
    m = around - ((around - pc) % 12)
    return m if around - m <= 6 else m + 12

def voicing(pcs, centre, n):
    notes = sorted({nearest(p, centre + k * 4) for k, p in enumerate((pcs * 3)[:n])})
    return notes

# timeline: list of (t0, dur, section, bar_in_section, half, chordname)
TL = []
t = START
for sec, bars in FORM:
    for bi, (h1, h2) in enumerate(bars):
        TL.append((t, BAR / 2, sec, bi, 0, h1)); TL.append((t + BAR / 2, BAR / 2, sec, bi, 1, h2))
        t += BAR
END_T = t
N = int((END_T + 6.0) * SR)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

# ---------------- instruments ----------------
def env(n, a, r, total, hold=1.0):
    tt = np.arange(n) / SR
    e = np.minimum(tt / max(a, 1e-3), 1) * hold
    return e * np.clip((total - tt) / max(r, 1e-3), 0, 1)

def osc_saw(freq, n, cents=0, vib=0.0, vr=5.0, vdelay=0.5):
    tt = np.arange(n) / SR
    f = freq * 2 ** (cents / 1200) * (1 + vib * np.sin(2 * np.pi * vr * tt + rng.uniform(0, 6)) * np.minimum(tt / vdelay, 1))
    ph = (np.cumsum(f) / SR + rng.uniform()) % 1
    return 2 * ph - 1

def lp(x, fc, order=2):
    return sosfilt(butter(order, min(fc, SR / 2 * 0.95), fs=SR, output='sos'), x)

def piano(m, dur, vel=0.6):
    f = hz(m); L = dur + 2.0; n = int(L * SR); tt = np.arange(n) / SR
    s = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 8000: break
        dec = 2.6 / (1 + 0.45 * k) * (220 / max(f, 80)) ** 0.25
        s += (0.9 ** k) / k ** 0.8 * np.sin(2 * np.pi * fk * tt + rng.uniform(0, 6)) * np.exp(-tt / dec)
    rel = np.clip((dur + 0.3 - tt) / 0.3, 0, 1) * 0.85 + 0.15 * np.exp(-np.maximum(tt - dur, 0) / 0.5)
    return s * np.minimum(tt / 0.005, 1) * rel * vel * 0.16

def strings(m, dur, att=0.5, rel=0.9, bright=3500, vel=1.0):
    n = int((dur + rel) * SR)
    s = sum(osc_saw(hz(m), n, c, 0.004, 5.3) for c in (-7, 0, 6)) / 3
    return lp(s, bright) * env(n, att, rel, dur + rel) * 0.07 * vel

def horn(m, dur, att=0.25, rel=0.6, vel=1.0):
    n = int((dur + rel) * SR)
    s = sum(osc_saw(hz(m), n, c, 0.002, 4.8) for c in (-4, 4)) / 2
    s = lp(s, 900 + 500 * vel, 2)
    b, a = iirpeak(450, 1.5, fs=SR); s = 0.6 * s + 0.4 * lfilter(b, a, s)
    return s * env(n, att, rel, dur + rel) * 0.10 * vel

def spiccato(m, vel=1.0):
    n = int(0.45 * SR); tt = np.arange(n) / SR
    s = sum(osc_saw(hz(m), n, c) for c in (-6, 6)) / 2
    return lp(s, 3000) * np.minimum(tt / 0.006, 1) * np.exp(-tt / 0.08) * 0.08 * vel

def harp(m, vel=0.6):
    f = hz(m); n = int(2.5 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * tt) * np.exp(-tt * (1.2 + 0.9 * k)) / k ** 1.3 for k in range(1, 6))
    return s * np.minimum(tt / 0.002, 1) * 0.12 * vel

def choir(m, dur):
    n = int((dur + 1.5) * SR)
    src = sum(osc_saw(hz(m), n, c, 0.005, 4.6, 0.8) for c in (-9, 0, 9)) / 3
    out = np.zeros(n)
    for fc, q, g in ((700, 5, 1.0), (1100, 7, 0.55), (2500, 9, 0.2)):
        b, a = iirpeak(fc, q, fs=SR); out += lfilter(b, a, src) * g
    return out * env(n, 1.2, 1.5, dur + 1.5) * 0.11

def contrabass(m, dur, vel=1.0):
    n = int((dur + 0.6) * SR)
    s = lp(sum(osc_saw(hz(m), n, c) for c in (-5, 5)) / 2, 600)
    return s * env(n, 0.12, 0.5, dur + 0.6) * 0.16 * vel

def timpani(m, vel=1.0):
    n = int(2.8 * SR); tt = np.arange(n) / SR
    f = hz(m) * (1 + 0.05 * np.exp(-tt / 0.05)); ph = np.cumsum(f) / SR
    s = (np.sin(2 * np.pi * ph) + 0.45 * np.sin(2 * np.pi * ph * 1.5) * np.exp(-tt / 0.4)
         + 0.3 * np.sin(2 * np.pi * ph * 1.99) * np.exp(-tt / 0.3)) * np.exp(-tt / 0.8)
    nz = lp(rng.standard_normal(n) * np.exp(-tt / 0.012), 900) * 0.4
    return (s + nz) * np.minimum(tt / 0.002, 1) * 0.33 * vel

def taiko(vel=1.0):
    n = int(1.5 * SR); tt = np.arange(n) / SR
    f = 55 + 70 * np.exp(-tt / 0.04)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.35)
    nz = lp(rng.standard_normal(n) * np.exp(-tt / 0.02), 1200) * 0.5
    return (s + nz) * np.minimum(tt / 0.001, 1) * 0.45 * vel

def boom(vel=1.0):
    n = int(4.0 * SR); tt = np.arange(n) / SR
    f = 30 + 55 * np.exp(-tt / 0.09)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 1.3) * np.minimum(tt / 0.003, 1) * 0.5 * vel

def swell(dur, lo=250, hi=2800):
    n = int(dur * SR); nz = rng.standard_normal(n); out = np.zeros(n); blk = 2048
    for i in range(0, n, blk):
        fr = lo * (hi / lo) ** (i / n)
        out[i:i + blk] = sosfilt(butter(2, [fr * 0.7, fr * 1.4], btype='band', fs=SR, output='sos'), nz[i:i + blk])
    return out * (np.arange(n) / n) ** 2.5 * 0.22

def cymbal_swell(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = lp(rng.standard_normal(n), 5000) - lp(rng.standard_normal(n), 400) * 0
    return sosfilt(butter(2, 1500, 'high', fs=SR, output='sos'), s) * (tt / dur) ** 3 * 0.10

# ---------------- buses ----------------
BUS = {k: np.zeros((2, N)) for k in ('pno', 'str', 'brs', 'bass', 'perc', 'fx', 'choir', 'harp')}
def add(bus, sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = sig[:N - i] * g
    BUS[bus][0, i:i + len(s)] += s * np.cos((pan + 1) * np.pi / 4) * 1.414
    BUS[bus][1, i:i + len(s)] += s * np.sin((pan + 1) * np.pi / 4) * 1.414

LEVEL = {'intro': 0.35, 'verse1': 0.3, 'verse2': 0.5, 'chorus1': 0.85, 'verse3': 0.55,
         'chorus2': 0.95, 'bridgeA': 0.35, 'bridgeB': 0.7, 'chorus3': 1.0, 'ending': 0.6}

# own motif for the intro / instrumental bridge (scale degrees in the minor key, relative to tonic)
TONIC = 57 + TR                      # A3 -> E3 for -5
def deg(st): return TONIC + 12 + st

for idx, (t0, d, sec, bi, half, ch) in enumerate(TL):
    L = LEVEL[sec]; b, pcs = parse(ch)
    big = sec.startswith('chorus') or sec == 'bridgeB'
    last = sec == 'ending'
    bass_m = nearest(b, TONIC - 12)

    if last:
        if bi == 0 and half == 0:
            for m in voicing(pcs, TONIC, 4) + [TONIC - 12, TONIC + 12, TONIC + 19]:
                add('pno', piano(m, 6, 0.5), t0, 0)
            for m in voicing(pcs, TONIC + 5, 4):
                add('str', strings(m, BAR * 2 + 1.5, att=0.3, rel=3.0, vel=1.0), t0, rng.uniform(-.5, .5))
            add('bass', contrabass(bass_m, BAR * 2 + 1, 1.0), t0); add('bass', contrabass(bass_m - 12, BAR * 2 + 1, 0.7), t0)
            add('perc', timpani(bass_m + 12, 1.0), t0); add('perc', boom(1.0), t0)
            add('choir', choir(TONIC + 7, BAR * 2), t0, -0.3); add('choir', choir(TONIC + 12, BAR * 2), t0, 0.3)
        continue

    # ---- piano: arpeggio in 8ths (16th-free, calm), left hand bass
    arp = voicing(pcs, TONIC + 7, 3) + voicing(pcs, TONIC + 16, 2)
    pv = 0.5 if not big else 0.42
    add('pno', piano(bass_m + 12, d * 0.95, pv), t0, -0.2)
    pattern = [0, 2, 1, 3] if sec not in ('intro', 'bridgeA') else [0, 1, 2, 4]
    for k in range(4):
        m = arp[pattern[k] % len(arp)]
        add('pno', piano(m, BEAT * 0.9, pv * (0.85 if k % 2 else 1.0)), t0 + k * BEAT / 2, 0.15 * (k % 2 * 2 - 1))

    # ---- string pad (from intro bar 4, verse1 thin, then fuller)
    if not (sec == 'intro' and bi < 4) and not (sec == 'verse1' and bi < 4):
        lo = voicing(pcs, TONIC + 2, 3)
        for i, m in enumerate(lo):
            add('str', strings(m, d + 0.05, att=0.6 if not big else 0.3, bright=2500 + 1500 * L, vel=0.5 + 0.6 * L), t0, -0.5 + 0.5 * i)
        if big:     # violins an octave up
            for i, m in enumerate(voicing(pcs, TONIC + 16, 3)):
                add('str', strings(m, d + 0.05, att=0.25, bright=4000, vel=0.55 * L), t0, 0.4 - 0.4 * i)

    # ---- cellos / contrabass
    if sec != 'verse1' or bi >= 4:
        if sec not in ('intro',) or bi >= 4:
            add('bass', contrabass(bass_m, d - 0.02, 0.5 + 0.6 * L), t0, -0.1)
    if big:
        add('bass', contrabass(bass_m - 12, d - 0.02, 0.6 * L), t0, 0)

    # ---- harp: rising 8th arpeggio, verse2 / verse3 / bridgeB
    if sec in ('verse2', 'verse3', 'bridgeB'):
        hn = voicing(pcs, TONIC + 12, 3) + voicing(pcs, TONIC + 24, 1)
        for k in range(4):
            add('harp', harp(hn[k % len(hn)], 0.55), t0 + k * BEAT / 2 + BEAT / 4, 0.5)

    # ---- spiccato ostinato in choruses / bridgeB / verse3 (8ths)
    if big or sec == 'verse3':
        sp = voicing(pcs, TONIC + 3, 2)
        for k in range(4):
            add('str', spiccato(sp[k % 2] + (12 if k == 2 else 0), (0.9 if k == 0 else 0.6) * (0.6 + 0.5 * L)),
                t0 + k * BEAT / 2, 0.3 if k % 2 else -0.3)

    # ---- horns + choir on choruses
    if sec.startswith('chorus'):
        hv = voicing(pcs, TONIC + 4, 3)
        for i, m in enumerate(hv):
            add('brs', horn(m, d + 0.05, att=0.2, vel=0.6 + 0.4 * L), t0, -0.25 + 0.25 * i)
        if half == 0:
            for i, m in enumerate(voicing(pcs, TONIC + 10, 3)):
                add('choir', choir(m, BAR), t0, -0.4 + 0.4 * i, 0.7 + 0.3 * L)

    # ---- percussion
    if big and half == 0:
        tm = nearest(parse(ch)[0], TONIC - 5)
        add('perc', timpani(tm, 0.7 * L + 0.2), t0, -0.1)
        add('perc', taiko(0.5 * L), t0 + 2.5 * BEAT, 0.15)
        add('perc', taiko(0.35 * L), t0 + 3 * BEAT, 0.15)
    if big and half == 1 and bi == 7:          # fill into next section
        for k in range(4):
            add('perc', taiko(0.35 + 0.15 * k), t0 + k * BEAT / 2, 0.1 * (k % 2 * 2 - 1))

# ---- own melodies: intro motif (oboe-like horn) and bridge A violin solo (scale steps in minor)
def lead(m, dur, vel=1.0, kind='str'):
    return strings(m, dur, att=0.12, rel=0.5, bright=4500, vel=1.6 * vel) if kind == 'str' else horn(m, dur, 0.1, 0.4, 0.9 * vel)

MINOR = {1: 0, 2: 2, 3: 3, 4: 5, 5: 7, 6: 8, 7: 10, 8: 12, 9: 14, 10: 15, -2: -2, '7#': -1, 0: -2}
def phrase(t0, notes, kind, vel=1.0, pan=0.2, octave=12):
    t = t0
    for dg, beats in notes:
        if dg is not None:
            add('str' if kind == 'str' else 'brs', lead(TONIC + octave + MINOR[dg], beats * BEAT * 0.95, vel, kind), t, pan)
        t += beats * BEAT

def bar_t(sec, bi):
    for (t0, d, s, b_, h, c) in TL:
        if s == sec and b_ == bi and h == 0: return t0

# intro (bars 4-7): Dm G | C | Bm7 | E  -> 4 6 5 | 5 3 | 2 4 | '7# 2
phrase(bar_t('intro', 4), [(4, 1.5), (6, 0.5), (5, 2), (5, 1.5), (3, 0.5), (1, 2),
                           (2, 1.5), (4, 0.5), (2, 2), ('7#', 3), (None, 1)], 'brs', 0.9, -0.2, 12)
# bridge A (7 bars): Am | F C | C Em | Am | Am | F | F E
phrase(bar_t('bridgeA', 0), [(5, 2), (8, 1), (7, 1), (6, 2), (5, 2), (3, 2), (5, 1), (4, 1), (3, 3), (2, 1),
                             (1, 2), (3, 1), (5, 1), (8, 3), (7, 1), (6, 2), (5, 2)], 'str', 1.0, 0.25, 12)

# ---- transitions
def sec_start(s): return bar_t(s, 0)
for s in ('chorus1', 'chorus2', 'chorus3', 'bridgeB'):
    t1 = sec_start(s)
    add('fx', swell(BAR, 200, 2500), t1 - BAR, 0, 0.8)
    add('fx', cymbal_swell(BAR), t1 - BAR, 0, 1.0)
    add('perc', boom(0.9), t1)
add('perc', boom(0.5), sec_start('verse1'))
add('fx', swell(BAR * 2, 150, 1800), sec_start('verse2') - BAR * 2, 0, 0.5)

# ---------------- mix ----------------
def fxb(x, board): return board(x.astype(np.float32), SR)
rev = lambda wet, room=0.85: Reverb(room_size=room, damping=0.55, wet_level=wet, dry_level=1 - wet * 0.6, width=1.0)
B = BUS
mix = (fxb(B['pno'], Pedalboard([LowpassFilter(6000), rev(0.25, 0.7)])) * 1.0
       + fxb(B['str'], Pedalboard([HighpassFilter(80), rev(0.38)])) * 1.0
       + fxb(B['brs'], Pedalboard([HighpassFilter(70), rev(0.45, 0.9)])) * 0.9
       + fxb(B['bass'], Pedalboard([LowpassFilter(1500), rev(0.2)])) * 1.0
       + fxb(B['perc'], Pedalboard([LowpassFilter(3500), rev(0.3, 0.9)])) * 0.9
       + fxb(B['fx'], Pedalboard([LowpassFilter(6000), rev(0.5, 0.9)])) * 0.6
       + fxb(B['choir'], Pedalboard([HighpassFilter(160), LowpassFilter(4000), rev(0.6, 0.95)])) * 0.6
       + fxb(B['harp'], Pedalboard([rev(0.4)])) * 0.8)
mix = Pedalboard([HighpassFilter(28), Compressor(threshold_db=-18, ratio=2.0, attack_ms=40, release_ms=300)])(mix.astype(np.float32), SR)
meter = pyln.Meter(SR)
mix = mix * 10 ** ((-16 - meter.integrated_loudness(mix.T)) / 20)
mix = Pedalboard([Limiter(threshold_db=-3, release_ms=200)])(mix.astype(np.float32), SR)
mix = mix * 10 ** ((-16 - meter.integrated_loudness(mix.T)) / 20)
mix = mix * min(1.0, 10 ** (-1.5 / 20) / np.abs(mix).max())
fl = int(2.0 * SR); mix[:, -fl:] *= np.linspace(1, 0, fl) ** 2
sf.write(OUT, mix.T, SR, subtype='PCM_24')
for s, _ in FORM: print(f'{s:8s} {sec_start(s):7.2f}s')
print('duration', N / SR)
