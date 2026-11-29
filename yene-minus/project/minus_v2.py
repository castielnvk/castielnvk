"""«Yenə» minus v2 — sampled orchestra (MuseScore General SoundFont, MIT) with humanised MIDI.
Harmony/form follow the original song (A minor, 85 BPM); key is transposed by TR semitones (-5 = E minor).
Usage: python3 minus_v2.py SOUNDFONT OUT.wav [TRANSPOSE]
"""
import sys, os, subprocess, tempfile, numpy as np, soundfile as sf, mido
from scipy.signal import butter, sosfilt, fftconvolve
from pedalboard import Pedalboard, HighpassFilter, LowpassFilter, Compressor, Limiter, PeakFilter, LowShelfFilter
import pyloudnorm as pyln

SF, OUT = sys.argv[1], sys.argv[2]
TR = int(sys.argv[3]) if len(sys.argv) > 3 else -5
SR = 44100; BPM = 85.0; BEAT = 60 / BPM; BAR = 4 * BEAT; START = 1.0
rng = np.random.default_rng(5)

# ---------------- form (original key, chords per half bar) — verified against the original ----------------
INTRO = [('Am', 'Am/C'), ('F', 'F'), ('Em7', 'Em7'), ('Dm7', 'G7'), ('C', 'Cmaj7'), ('Bm7', 'Bm7'), ('E7no3', 'E7'), ('E7', 'E7')]
VERSE = [('Am/G', 'Am/G'), ('Fmaj7', 'Dm/C'), ('E7no3', 'Em7'), ('Am', 'Am/B'), ('Dm7', 'G7'), ('Cmaj7', 'Cmaj7'), ('Bm7b5', 'Bm7/F#'), ('E', 'E7')]
VERSE3 = VERSE[:6] + [('Dm/F', 'D7/F#'), ('E/G#', 'E7')]
CHORUS = [('Fmaj7', 'E7/B'), ('Am', 'Dm/C'), ('Fmaj7', 'E7/D'), ('Am', 'C'), ('Fmaj7', 'E7/B'), ('Am', 'Am/G'), ('Fmaj7', 'E7'), ('Am', 'Am/B')]
BRIDGE_A = [('Am', 'Am'), ('F', 'F/G'), ('C', 'Em7'), ('Am', 'Am'), ('Am', 'Am'), ('F', 'F'), ('F', 'C/E')]
BRIDGE_B = [('Am', 'Am/G'), ('Fmaj7', 'Em'), ('Em', 'G/D'), ('Am7', 'Am/E'), ('Dm/A', 'G7'), ('Cmaj7', 'Cmaj7'), ('Bm7b5', 'E7'), ('E7no3', 'E7')]
ENDING = [('Am', 'Am'), ('Am', 'Am')]
FORM = [('intro', INTRO), ('verse1', VERSE), ('verse2', VERSE), ('chorus1', CHORUS), ('verse3', VERSE3),
        ('chorus2', CHORUS), ('bridgeA', BRIDGE_A), ('bridgeB', BRIDGE_B), ('chorus3', CHORUS), ('ending', ENDING)]
PC = {'C': 0, 'C#': 1, 'D': 2, 'D#': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'G#': 8, 'A': 9, 'A#': 10, 'B': 11}
QUAL = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10],
        'm7b5': [0, 3, 6, 10], 'sus4': [0, 5, 7], '7no3': [0, 7, 10]}

def parse(name):
    main, _, bass = name.partition('/')
    root = main[:2] if len(main) > 1 and main[1] == '#' else main[:1]
    r = (PC[root] + TR) % 12
    pcs = [(r + i) % 12 for i in QUAL[main[len(root):]]]
    return ((PC[bass] + TR) % 12 if bass else r), pcs

def near(pc, around):
    m = around - ((around - pc) % 12)
    return m if around - m <= 6 else m + 12

class Voicer:
    """smooth voice leading: each voice moves to the nearest chord tone, all chord tones covered when possible"""
    def __init__(self, start): self.v = list(start); self.anchor = list(start)
    def __call__(self, pcs):
        new = []; used = set()
        for x, a in zip(self.v, self.anchor):
            cands = []
            for p in pcs:
                for m in (near(p, x) - 12, near(p, x), near(p, x) + 12):
                    cands.append((abs(m - x) + 0.6 * abs(m - a) + (3 if p in used else 0), m, p))
            cands.sort()
            _, m, p = cands[0]; new.append(m); used.add(p)
        self.v = new; return sorted(new)

TL = []; t = START
for sec, bars in FORM:
    for bi, (h1, h2) in enumerate(bars):
        TL.append((t, sec, bi, 0, h1)); TL.append((t + BAR / 2, sec, bi, 1, h2)); t += BAR
END_T = t
TON = 57 + TR                                        # tonic A3 -> E3
LEVEL = {'intro': 0.45, 'verse1': 0.4, 'verse2': 0.55, 'chorus1': 0.85, 'verse3': 0.6,
         'chorus2': 0.92, 'bridgeA': 0.5, 'bridgeB': 0.75, 'chorus3': 1.0, 'ending': 0.8}
def sec_t(s): return next(x[0] for x in TL if x[1] == s)

# ---------------- MIDI event collection (seconds) ----------------
class Part:
    def __init__(self, name, program, bank=0):
        self.name, self.program, self.bank = name, program, bank
        self.ev = []        # (time, kind, a, b)
    def note(self, t, m, dur, vel, jitter=0.012):
        t = max(0.0, t + rng.normal(0, jitter)); vel = int(np.clip(vel + rng.normal(0, 4), 1, 127))
        self.ev.append((t, 'on', int(m), vel)); self.ev.append((t + dur, 'off', int(m), 0))
    def cc(self, t, num, val): self.ev.append((max(0, t), 'cc', num, int(np.clip(val, 0, 127))))
    def ramp(self, t0, t1, v0, v1, num=11, step=0.05, shape=1.0):
        n = max(2, int((t1 - t0) / step))
        for i in range(n + 1):
            x = (i / n) ** shape; self.cc(t0 + (t1 - t0) * i / n, num, v0 + (v1 - v0) * x)

P = {k: Part(k, prog) for k, prog in [('piano', 0), ('strings_lo', 48), ('violins', 49), ('celli', 42), ('basses', 43),
                                       ('horns', 60), ('choir', 52), ('harp', 46), ('short', 45), ('solo', 40),
                                       ('cello_solo', 42), ('timp', 47), ('taiko', 116)]}
P['short'].program = 48            # short strings played as staccato on the ensemble patch

v_lo = Voicer([TON - 5, TON, TON + 3, TON + 7])     # violas/2nd violins
v_hi = Voicer([TON + 12, TON + 15, TON + 19])        # violins
v_hn = Voicer([TON - 5, TON, TON + 4])               # horns
v_ch = Voicer([TON + 7, TON + 12, TON + 15])         # choir
v_pn = Voicer([TON, TON + 3, TON + 7, TON + 12])     # piano right hand

for idx, (t0, sec, bi, half, ch) in enumerate(TL):
    L = LEVEL[sec]; b, pcs = parse(ch); d = BAR / 2
    big = sec.startswith('chorus') or sec == 'bridgeB'
    bass = near(b, TON - 12)
    nxt_same = idx + 1 < len(TL) and TL[idx + 1][4] == ch

    if sec == 'ending':
        if bi == 0 and half == 0:
            hold = 2 * BAR + 2.5
            for m in v_pn(pcs) + [TON - 12, TON + 19]: P['piano'].note(t0, m, hold, 70, 0.004)
            P['piano'].cc(t0 - 0.02, 64, 0); P['piano'].cc(t0 + 0.05, 64, 127); P['piano'].cc(END_T + 3, 64, 0)
            for m in v_lo(pcs): P['strings_lo'].note(t0, m, hold, 95, 0.0)
            for m in v_hi(pcs): P['violins'].note(t0, m, hold, 85, 0.0)
            P['celli'].note(t0, bass + 12, hold, 95, 0); P['basses'].note(t0, bass, hold, 95, 0)
            for m in v_hn(pcs): P['horns'].note(t0, m, hold * 0.8, 80, 0.0)
            for m in v_ch(pcs): P['choir'].note(t0, m, hold, 80, 0.0)
            P['timp'].note(t0, near(b, TON - 12), 2, 112, 0); P['taiko'].note(t0, 40, 1, 100, 0)
            for part in ('strings_lo', 'violins', 'celli', 'basses', 'choir', 'horns'):
                P[part].ramp(t0, t0 + 0.4, 70, 120); P[part].ramp(t0 + BAR, t0 + hold, 120, 0, shape=0.7)
        continue

    # ---------- piano: gentle broken chords, pedal changes on each chord change
    rh = v_pn(pcs)
    if not (idx > 0 and TL[idx - 1][4] == ch):
        P['piano'].cc(t0 - 0.03, 64, 0); P['piano'].cc(t0 + 0.04, 64, 127)
    pv = 62 + 18 * L if not big else 58
    if sec in ('intro', 'bridgeA', 'verse1'):
        P['piano'].note(t0, bass + 12, d, pv - 4)
        if half == 0: P['piano'].note(t0, bass, d, pv - 14)
        pat = [0, 2, 1, 3]
    else:
        P['piano'].note(t0, bass + 12, d, pv - 6)
        pat = [0, 1, 2, 3]
    for k in range(4):
        tt = t0 + k * BEAT / 2 + (0.015 if k % 2 else 0)          # slight swing / rubato
        acc = 8 if k == 0 else (-6 if k % 2 else 0)
        P['piano'].note(tt, rh[pat[k] % len(rh)], BEAT * 0.9, pv + acc, 0.01)
    if big and half == 0:
        P['piano'].note(t0 + 0.01, rh[-1] + 12, BEAT * 2, pv - 10, 0.008)

    # ---------- strings pad: legato chords with breathing expression
    if not (sec == 'intro' and bi < 2) and not (sec == 'verse1' and bi < 2):
        lo = v_lo(pcs)
        for m in lo:
            P['strings_lo'].note(t0, m, d + 0.12, 72 + 30 * L, 0.0)
        base = 55 + 55 * L
        P['strings_lo'].ramp(t0, t0 + d * 0.5, base - 10, base + 8); P['strings_lo'].ramp(t0 + d * 0.5, t0 + d, base + 8, base - 6)
    if big or (sec in ('verse2', 'verse3') and bi >= 4):
        hi = v_hi(pcs)
        for m in hi:
            P['violins'].note(t0, m, d + 0.12, 70 + 35 * L, 0.0)
        base = 50 + 60 * L if big else 45
        P['violins'].ramp(t0, t0 + d * 0.6, base - 12, base + 10); P['violins'].ramp(t0 + d * 0.6, t0 + d, base + 10, base - 4)

    # ---------- celli & basses
    if not (sec == 'intro' and bi < 4):
        P['celli'].note(t0, bass + 12 if bass < TON - 7 else bass, d + 0.08, 70 + 35 * L, 0.006)
        P['celli'].ramp(t0, t0 + d, 70 + 40 * L, 60 + 40 * L)
    if big or sec in ('verse2', 'verse3', 'ending') or (sec == 'intro' and bi >= 6):
        P['basses'].note(t0, bass - 12 if bass >= TON - 7 else bass, d + 0.08, 70 + 35 * L, 0.006)
        P['basses'].cc(t0, 11, 70 + 50 * L)

    # ---------- harp: flowing arpeggio (verse 2, verse 3, bridge B)
    if sec in ('verse2', 'verse3', 'bridgeB'):
        notes = sorted({near(p, TON + 7) for p in pcs} | {near(p, TON + 19) for p in pcs})
        seq = notes + notes[-2:0:-1]
        for k in range(8):
            P['harp'].note(t0 + k * BEAT / 4, seq[k % len(seq)], BEAT, 58 + 10 * (k == 0), 0.006)

    # ---------- short strings ostinato (8ths) in choruses / bridge B / verse 3
    if big or (sec == 'verse3'):
        lo2 = sorted({near(p, TON + 2) for p in pcs})[:2]
        for k in range(4):
            m = lo2[k % 2] + (12 if k == 2 else 0)
            P['short'].note(t0 + k * BEAT / 2, m, BEAT * 0.22, (92 if k == 0 else 72) + 25 * L, 0.006)
        P['short'].cc(t0, 11, 70 + 45 * L)

    # ---------- horns & choir on choruses
    if sec.startswith('chorus'):
        for m in v_hn(pcs): P['horns'].note(t0, m, d + 0.1, 70 + 35 * L, 0.01)
        P['horns'].ramp(t0, t0 + d * 0.5, 55 + 40 * L, 75 + 50 * L); P['horns'].ramp(t0 + d * 0.5, t0 + d, 75 + 50 * L, 60 + 40 * L)
        if half == 0:
            for m in v_ch(pcs): P['choir'].note(t0, m, BAR + 0.1, 65 + 35 * L, 0.0)
            P['choir'].ramp(t0, t0 + BAR * 0.6, 50, 70 + 45 * L); P['choir'].ramp(t0 + BAR * 0.6, t0 + BAR, 70 + 45 * L, 55)

    # ---------- percussion
    if big and half == 0:
        P['timp'].note(t0, near(parse(ch)[0], TON - 12), 1.5, 70 + 45 * L, 0.004)
        P['taiko'].note(t0 + 2.5 * BEAT, 40, 0.8, 55 + 35 * L, 0.006)
        P['taiko'].note(t0 + 3 * BEAT, 40, 0.8, 45 + 30 * L, 0.006)
    if big and half == 1 and bi == 7:
        for k in range(6):  # timpani roll crescendo into the next section
            P['timp'].note(t0 + BEAT * 2 + k * BEAT / 3, near(parse(ch)[0], TON - 12), 0.3, 50 + 12 * k, 0.003)

# ---------- own melodies (minor scale degrees)
MINOR = {1: 0, 2: 2, 3: 3, 4: 5, 5: 7, 6: 8, 7: 10, 8: 12, '7#': -1}
def phrase(part, t0, notes, vel, octave, swell=True):
    t = t0
    for dg, beats in notes:
        dur = beats * BEAT
        if dg is not None:
            P[part].note(t, TON + octave + MINOR[dg], dur + 0.06, vel, 0.015)
            if swell:   # each note breathes: rise then relax
                P[part].ramp(t, t + dur * 0.55, 70, 112); P[part].ramp(t + dur * 0.55, t + dur, 112, 85)
        t += dur

phrase('cello_solo', sec_t('intro') + 4 * BAR, [(4, 1.5), (6, 0.5), (5, 2), (5, 1.5), (3, 0.5), (1, 2),
                                                (2, 1.5), (4, 0.5), (2, 2), ('7#', 3), (None, 1)], 88, 0)
phrase('solo', sec_t('bridgeA'), [(5, 2), (8, 1), (7, 1), (6, 2), (5, 2), (3, 2), (5, 1), (4, 1), (3, 3), (2, 1),
                                  (1, 2), (3, 1), (5, 1), (8, 3), (7, 1), (6, 2), (5, 2)], 92, 12)
P['solo'].cc(0, 91, 0)

# transitions: string swell + cymbal roll into big sections
CYM = []
for s in ('chorus1', 'chorus2', 'chorus3', 'bridgeB'):
    CYM.append(sec_t(s))
    for part in ('strings_lo',):
        pass

# ---------------- write one MIDI file per part, render with fluidsynth ----------------
TPB = 960; TEMPO = 500000            # 120 bpm tempo map: 1 s = 2 beats
def sec2tick(s): return int(round(s * 2 * TPB))

tmp = tempfile.mkdtemp()
stems = {}
for i, (name, part) in enumerate(P.items()):
    if not part.ev: continue
    ch = 9 if False else (i % 9)
    mf = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); mf.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=TEMPO, time=0))
    tr.append(mido.Message('program_change', program=part.program, channel=ch, time=0))
    tr.append(mido.Message('control_change', control=91, value=0, channel=ch, time=0))
    tr.append(mido.Message('control_change', control=93, value=0, channel=ch, time=0))
    tr.append(mido.Message('control_change', control=7, value=110, channel=ch, time=0))
    if not any(e[1] == 'cc' and e[2] == 11 for e in part.ev):
        tr.append(mido.Message('control_change', control=11, value=110, channel=ch, time=0))
    order = {'off': 0, 'cc': 1, 'on': 2}
    evs = sorted(part.ev, key=lambda e: (sec2tick(e[0]), order[e[1]]))
    last = 0
    for (tt, kind, a, b2) in evs:
        tk = sec2tick(tt); dt = tk - last; last = tk
        if kind == 'on': tr.append(mido.Message('note_on', note=a, velocity=b2, channel=ch, time=dt))
        elif kind == 'off': tr.append(mido.Message('note_off', note=a, velocity=0, channel=ch, time=dt))
        else: tr.append(mido.Message('control_change', control=a, value=b2, channel=ch, time=dt))
    tr.append(mido.MetaMessage('end_of_track', time=sec2tick(2.0)))
    fn = os.path.join(tmp, name + '.mid'); mf.save(fn)
    wav = os.path.join(tmp, name + '.wav')
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-R', '0', '-C', '0', '-r', str(SR), '-F', wav, SF, fn],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    x, _ = sf.read(wav, always_2d=True); stems[name] = x.T
    print('rendered', name, x.shape[0] / SR)

N = int((END_T + 7) * SR)
def fit(x):
    y = np.zeros((2, N)); n = min(N, x.shape[1]); y[:, :n] = x[:, :n]; return y
stems = {k: fit(v) for k, v in stems.items()}

# cymbal swells (soft, dark) synthesised from noise into big sections
cym = np.zeros((2, N))
for tc in CYM:
    n = int(BAR * SR); tt = np.arange(n) / SR
    for c in range(2):
        nz = sosfilt(butter(2, [2500, 9000], 'band', fs=SR, output='sos'), rng.standard_normal(n))
        i0 = int((tc - BAR) * SR); cym[c, i0:i0 + n] += nz * (tt / BAR) ** 3 * 0.03

# ---------------- convolution hall (synthetic IR: decorrelated, frequency-dependent decay) ----------------
def hall_ir(rt60=2.6, pre=0.02):
    n = int((rt60 + 0.3) * SR); tt = np.arange(n) / SR
    out = []
    for c in range(2):
        nz = rng.standard_normal(n)
        lo = sosfilt(butter(2, 800, fs=SR, output='sos'), nz) * np.exp(-6.9 * tt / rt60)
        mi = sosfilt(butter(2, [800, 4000], 'band', fs=SR, output='sos'), nz) * np.exp(-6.9 * tt / (rt60 * 0.8))
        hi = sosfilt(butter(2, 4000, 'high', fs=SR, output='sos'), nz) * np.exp(-6.9 * tt / (rt60 * 0.45))
        ir = (lo + 0.8 * mi + 0.35 * hi) * np.minimum(tt / 0.04, 1)
        ir = np.concatenate([np.zeros(int(pre * SR)), ir]); out.append(ir / np.sqrt(np.sum(ir ** 2)))
    return out
IR = hall_ir()
def hall(x, wet):
    y = np.zeros_like(x)
    for c in range(2): y[c] = fftconvolve(x[c], IR[c])[:x.shape[1]]
    return x * (1 - wet * 0.5) + y * wet

def pan(x, p, width=1.0):
    m = (x[0] + x[1]) / 2; s = (x[0] - x[1]) / 2 * width
    l, r = m + s, m - s
    gl, gr = np.cos((p + 1) * np.pi / 4) * 1.414, np.sin((p + 1) * np.pi / 4) * 1.414
    return np.stack([l * gl, r * gr])

MIXP = {  # gain, pan, reverb wet
    'piano': (1.0, 0.0, 0.30), 'strings_lo': (0.9, -0.15, 0.45), 'violins': (0.8, -0.35, 0.5), 'celli': (0.85, 0.3, 0.38),
    'basses': (0.8, 0.35, 0.3), 'horns': (0.55, 0.2, 0.55), 'choir': (0.5, 0.0, 0.6), 'harp': (0.6, -0.5, 0.45),
    'short': (0.65, 0.15, 0.35), 'solo': (0.9, -0.1, 0.45), 'cello_solo': (0.95, 0.1, 0.42), 'timp': (0.85, 0.0, 0.4),
    'taiko': (0.6, 0.0, 0.35)}
mix = np.zeros((2, N))
for k, x in stems.items():
    g, p, w = MIXP[k]
    mix += hall(pan(x, p), w) * g
mix += cym
mix = Pedalboard([HighpassFilter(30), LowShelfFilter(120, -1.5), PeakFilter(3200, 1.5, 0.7),
                  Compressor(threshold_db=-20, ratio=1.8, attack_ms=50, release_ms=350)])(mix.astype(np.float32), SR)
meter = pyln.Meter(SR)
mix = mix * 10 ** ((-16 - meter.integrated_loudness(mix.T)) / 20)
mix = Pedalboard([Limiter(threshold_db=-3, release_ms=250)])(mix.astype(np.float32), SR)
mix = mix * 10 ** ((-16 - meter.integrated_loudness(mix.T)) / 20)
mix = mix * min(1.0, 10 ** (-1.5 / 20) / np.abs(mix).max())
last = np.max(np.nonzero(np.abs(mix).max(0) > 1e-4)) + int(0.3 * SR); mix = mix[:, :last]
fl = int(1.5 * SR); mix[:, -fl:] *= np.linspace(1, 0, fl) ** 2
sf.write(OUT, mix.T, SR, subtype='PCM_24')
print('done', mix.shape[1] / SR)
