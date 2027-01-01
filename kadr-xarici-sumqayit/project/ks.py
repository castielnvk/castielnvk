"""Original score for the Kinq film and teaser. Composed for this video; F minor lullaby in 6/8.
Only recorded instruments, no synthesis: CC0 music-box notes (BigSoundBank), cello / violin / contrabass (tonejs-instruments,
CC BY 3.0) and the Salamander Grand Piano (A. Holm, CC BY 3.0). Played with human timing, dynamics and bow changes."""
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf, glob
from common import load_audio, DUR
SR = 48000; B = 60 / 130.
def lp(a, f, o=2): return sg.sosfilt(sg.butter(o, f, 'low', fs=SR, output='sos'), a, axis=0)
def hp(a, f, o=2): return sg.sosfilt(sg.butter(o, f, 'high', fs=SR, output='sos'), a, axis=0)
SM = {}
for i, m in ((1865, 68), (1866, 70), (1867, 72), (1868, 73), (1869, 75), (1870, 77), (1871, 79), (1874, 84)):
    a = load_audio(glob.glob(f'dl/sfx/{i}.*')[0]).astype(np.float64); p = int(np.argmax(np.abs(a).max(1) > .12 * np.abs(a).max())); a = a[max(0, p - 80):]; a /= np.abs(a).max(); k = int(.25 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; SM[m] = a
PC = dict(C=0, Db=1, D=2, Eb=3, E=4, F=5, Gb=6, G=7, Ab=8, A=9, Bb=10, B=11)
def M(n): return 12 * (int(n[-1]) + 1) + PC[n[:-1]]
_c = {}
def box(m, cents=0):
    k = (m, cents)
    if k not in _c:
        s = min(SM, key=lambda q: abs(q - m)); r = 2 ** ((m + cents / 100 - s) / 12); a = SM[s]; n = int(len(a) / r); x = np.arange(n) * r
        _c[k] = np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
    return _c[k]
class Bus:
    def __init__(s, d): s.a = np.zeros((int(d * SR), 2))
    def put(s, x, t, g=1.0, pan=0.0):
        i = int(t * SR); x = x[:max(0, len(s.a) - i)]
        s.a[i:i + len(x)] += x * g * np.array([1 - max(pan, 0), 1 + min(pan, 0)])
rng = np.random.default_rng(4)
import re, os
def bank(d, pat):
    o = {}
    for f in glob.glob(f'inst/{d}/package/**/*.*', recursive=True):
        m = re.fullmatch(pat, os.path.basename(f))
        if not m: continue
        n = m.group(1).replace('#', 's'); k = 12 * (int(n[-1]) + 1) + dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[n[0]] + (n[1] == 's')
        o[k] = f
    return o
NM = r'([A-G][#s]?\d)'
BK = dict(vc=bank('tonejs-instrument-cello-wav', NM + r'\.wav'), vn=bank('tonejs-instrument-violin-mp3', NM + r'\.mp3'), cb=bank('tonejs-instrument-contrabass-mp3', NM + r'\.mp3'), pn=bank('_audio-samples_piano-mp3-velocity4', NM + r'v4\.mp3'))
for _i, _k in (('vc', 40), ('vc', 70), ('vn', 76), ('vn', 84), ('vn', 93)): BK[_i].pop(_k, None)      # measured out of tune (tune.py)
_w = {}
def raw(ins, k):
    if (ins, k) not in _w:
        a = load_audio(BK[ins][k]).astype(np.float64).mean(1); p = int(np.argmax(np.abs(a) > .03 * np.abs(a).max())); a = a[max(0, p - 200):]; _w[ins, k] = a / (np.sqrt((a[:SR] ** 2).mean()) + 1e-9) * .1
    return _w[ins, k]
def note(ins, m, rr=0, cents=0.0):                                     # rr: another neighbouring recording, so repeated notes are never identical
    ks = sorted(BK[ins], key=lambda q: abs(q - m)); k = ks[min(rr, len(ks) - 1)] if abs(ks[min(rr, len(ks) - 1)] - m) <= 4 else ks[0]; a = raw(ins, k)
    r = 2 ** ((m + cents / 100 - k) / 12); return np.interp(np.arange(int(len(a) / r)) * r, np.arange(len(a)), a)
def strings(ms, d, cut=1100, att=1.2, rel=1.6, trem=0.0):
    """a small muted section: each voice is 3 players, own entry, own tuning, bow changes every 2-3 s"""
    n = int((d + rel) * SR); t = np.arange(n) / SR; out = np.zeros((n, 2))
    for m in ms:
        ins = 'cb' if m < 36 else 'vc' if m < 67 else 'vn'
        for v in range(3):
            line = np.zeros(n); q = max(0, rng.normal(.07, .06)); b = 0; pn = .5 + (v - 1) * .28 + rng.normal(0, .05); ct = rng.normal(0, 6)
            while q < d + rel - .2:
                a = note(ins, m, (v + b) % 3, ct + rng.normal(0, 2)); L = min(len(a), int(rng.uniform(2.0, 3.1) * SR)); a = a[:L].copy(); f = min(int(.38 * SR), L // 3); w = np.linspace(0, np.pi / 2, f); a[:f] *= np.sin(w) if b else np.linspace(.2, 1, f); a[-f:] *= np.cos(w)
                i = int(q * SR); F = L; L = min(L, n - i); line[i:i + L] += a[:L] * rng.uniform(.8, 1.1); q += max(F / SR - .36, .6); b += 1
            out += line[:, None] * np.array([1 - pn, pn])
    e = np.clip(t / att, 0, 1) ** 1.3 * np.clip((d + rel - t) / rel, 0, 1) ** 1.4 * (1 + .10 * np.sin(2 * np.pi * t / 5.3 + rng.random() * 6))
    if trem:                                                               # hand tremolo: uneven, not a machine LFO
        ph = np.cumsum(9.5 + 1.6 * np.interp(t, np.arange(0, d + rel + 1, .25), rng.normal(0, 1, len(np.arange(0, d + rel + 1, .25))))) / SR; e = e * (1 - trem * (.5 + .5 * np.sin(2 * np.pi * ph)))
    out = lp(out, cut * 1.7) * e[:, None]; return out / (np.sqrt((out ** 2).mean()) + 1e-9) * .1
_rr = [0]
def stab(m, d=.30, cut=900):                                          # real cello, short bow; round robin + uneven attack
    _rr[0] += 1; d = d * rng.uniform(.85, 1.2); n = int((d + .22) * SR); o = np.zeros((n, 2))
    for p, (k, g) in enumerate(((m, 1), (m - 12, .8))):
        a = note('vc' if k >= 36 else 'cb', k, _rr[0] % 3, rng.normal(0, 7))[int(.02 * SR):]; a = a[:n]; x = np.zeros(n); q = int(max(0, rng.normal(.008, .006)) * SR); L = min(len(a), n - q); x[q:q + L] = a[:L]
        o += x[:, None] * np.array([.62 - .2 * p, .4 + .2 * p]) * g
    e = np.minimum(np.arange(n) / (.012 * SR), 1) * np.exp(-np.clip(np.arange(n) / SR - d * .5, 0, None) * 11); return lp(o, cut * 2.4) * e[:, None] * 1.9
def felt(m, g=1.0, d=3.4):                                            # soft, close grand piano
    a = note('pn', m, 0, rng.normal(0, 1))[:int(d * SR)].copy(); k = int(.9 * SR); a[-k:] *= np.linspace(1, 0, k) ** 2; a = lp(a, 1500); return np.stack([a * .95, a], 1) * 2.2 * g
def room(x, wet=.32, d=2.6):
    ir = rng.normal(0, 1, (int(d * SR), 2)) * np.exp(-np.arange(int(d * SR)) / SR * 2.3)[:, None]; ir = hp(lp(ir, 3400), 180); ir /= np.sqrt((ir ** 2).sum(0))
    return x + wet * np.stack([sg.fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
# the lullaby: (eighth in the bar, note)
MEL = [[(0, 'C5'), (1, 'F5'), (2, 'G5'), (3, 'Ab5'), (5, 'G5')], [(0, 'F5'), (3, 'Db5'), (4, 'Eb5'), (5, 'F5')], [(0, 'Bb5'), (2, 'Ab5'), (3, 'G5'), (5, 'F5')], [(0, 'G5'), (3, 'C5')],
       [(0, 'C5'), (1, 'F5'), (2, 'G5'), (3, 'Ab5'), (5, 'C6')], [(0, 'Bb5'), (3, 'Ab5'), (4, 'G5'), (5, 'Eb5')], [(0, 'F5'), (2, 'Db5'), (3, 'E5'), (5, 'G5')], [(0, 'F5')]]
CH = [('F3', 'C4', 'Ab4'), ('Db3', 'Ab3', 'F4'), ('Bb2', 'F3', 'Db4'), ('C3', 'G3', 'E4'), ('F3', 'C4', 'Ab4'), ('Ab2', 'Eb3', 'C4'), ('C3', 'G3', 'E4'), ('F3', 'C4', 'Ab4')]
def melody(bus, t0, bars, e=B, g=.5, up=0, cents=lambda t: 0, bars_from=0):
    for b in range(bars):
        for s, n in MEL[(b + bars_from) % 8]:
            x = b * 6 + s; ph = (x % 24) / 24; t = t0 + (x + .22 * np.sin(np.pi * ph) ** 2 * (-1) + (.30 * (s / 6) if b % 4 == 3 else 0)) * e      # leans forward, then breathes at the phrase end
            bus.put(box(M(n) + up, round(cents(t))), max(0, t + rng.normal(0, .014)), g * (1.0 if s in (0, 3) else .72) * (.80 + .30 * np.sin(np.pi * min(ph * 1.15, 1))) * rng.uniform(.86, 1.12), .15 + rng.normal(0, .04))
def arp(bus, t0, bars, e=B, g=.16, bars_from=0):
    for b in range(bars):
        c = [M(x) + 12 for x in CH[(b + bars_from) % 8]]
        for s, j in enumerate((0, 1, 2, 1, 2, 1)):                    # the left hand is a felt piano, not another music box
            bus.put(felt(c[j] - (0 if j else 12), 1, 2.6 if j else 3.6), max(0, t0 + (b * 6 + s + (.12 * s / 6 if b % 4 == 3 else 0)) * e + rng.normal(0, .016)), g * (1.25 if s == 0 else .72) * rng.uniform(.8, 1.15), -.2)

def film():
    bx, st = Bus(DUR), Bus(DUR); bar = 6 * B; T = .12
    melody(bx, T, 8, g=.55); arp(bx, T + 4 * bar, 4, g=.13)                                     # hook + "everything began at the zoo"
    melody(bx, T + 8 * bar, 8, g=.5); melody(bx, T + 8 * bar, 8, g=.13, up=12); arp(bx, T + 8 * bar, 8, g=.17)     # the family years
    st.put(strings([29, 41], 10.5, 420, 2.5), 0, .55)
    for b in range(4, 16):
        c = [M(x) for x in CH[b % 8]]; st.put(strings(c[1:] if b < 8 else c, bar, 750 if b < 8 else 1000, 1.0, 1.4), T + b * bar - .3, .34 if b < 8 else .52)
    q = T + 16 * bar                                                                             # 44.4 s: films, 1973
    for b, (c, n) in enumerate(((('Db3', 'Ab3', 'F4'), 'Ab5'), (('Bb2', 'F3', 'Db4'), 'F5'), (('C3', 'G3', 'Db4'), 'Db5'))):
        st.put(strings([M(x) for x in c], bar, 950, .9, 1.2, .25 * b), q + b * bar - .3, .55 + .1 * b)
        for s in (0, 3): bx.put(box(M(n) - (s == 3)), q + (b * 6 + s) * B, .45, .1)
    bx.a[int(53.06 * SR):] *= 0; k = int(.9 * SR); i = int(53.06 * SR); st.a[i:i + k] *= np.linspace(1, 0, k)[:, None] ** 2; st.a[i + k:] = 0
    bx.put(felt(29, 1, 4.5), 53.06, .62); bx.put(box(M('F4')), 53.06, .55); bx.put(box(M('C5')), 53.06, .3)                          # the last note rings into the silence
    wob = lambda t: -22 + 16 * np.sin(t * 2.1)                                                   # a new lion, the same tune: out of tune and too slow
    melody(bx, 55.62, 3, B * 1.17, .46, cents=wob); st.put(strings([29, 36], 9.6, 380, 3.0, .6), 56.0, .55); st.put(strings([M('Gb4'), M('F4')], 4.6, 900, 3.2, .5, .5), 61.3, .22)
    z = 65.96                                                                                      # 24 November 1980
    for s in range(23):
        n = ('F2', 'F2', 'Gb2', 'F2', 'F2', 'E2')[s % 6]; st.put(stab(M(n) + 12, .3, 700 + 32 * s), z + s * B / 2 + rng.normal(0, .009), (.42 + .022 * s) * rng.uniform(.82, 1.14) * (1.18 if s % 3 == 0 else .9))
        if s % 2 == 0: bx.put(box(M('Db6') if s % 4 == 0 else M('C6'), -8), z + s * B / 2, .26, .3)
    st.put(strings([M('F3'), M('Gb3'), M('C4'), M('B4')], 5.0, 1700, 4.6, .12, .45), z + .2, .85); st.put(strings([29, 30], 5.1, 300, 2, .3), z, .7)
    i = int(71.28 * SR); k = int(.25 * SR); st.a[i:i + k] *= np.linspace(1, 0, k)[:, None]; st.a[i + k:] = 0
    for t, n, g in ((72.0, 'C5', .36), (73.42, 'Ab4', .32), (75.0, 'F4', .30)): bx.put(box(M(n), -10), t, g); bx.put(felt(M(n) - 24, 1), t + .03, g * .9)       # the lamp
    st.put(strings([29], 4.6, 260, 1.4, .8), 71.9, .45)
    tv = Bus(DUR); melody(tv, 77.12, 4, g=.6); arp(tv, 77.12, 4, g=.2)                            # the same lullaby through the television's speaker
    tv.a = hp(lp(tv.a, 3300), 420) * 1.35; tv.a[int(86.42 * SR):] = 0
    for b in range(3): st.put(strings([M(x) for x in CH[b]], bar, 800, 1.0, 1.0), 77.6 + b * bar, .30)
    i = int(86.42 * SR); st.a[i:] = 0
    t = 88.75; g = B * 1.25                                                                       # the box runs down
    for n in ('C5', 'F5', 'G5', 'Ab5', 'G5', 'E5', 'F5'): bx.put(box(M(n), -4), t, .5, .1); bx.put(felt(M(n) - 12, 1), t + .02, .22, -.1); t += g; g *= 1.13
    st.put(strings([29, 41, 48, 56], 4.0, 620, 1.6, 1.9), 88.6, .5)
    return room(bx.a, .34) + room(st.a, .25) + tv.a
def teaser():
    D = 23.5 * B; bx, st = Bus(D), Bus(D)
    for s in range(36):
        n = ('F2', 'F2', 'Gb2', 'F2', 'Ab2', 'F2', 'E2', 'F2')[s % 8]; st.put(stab(M(n) + 12, .24, 800 + 40 * s), s * B / 2 + abs(rng.normal(0, .006)), (.42 + .02 * s) * rng.uniform(.85, 1.12) * (1.25 if s % 2 == 0 else .85))
    for s in range(56, 72): st.put(stab(M('F3') + (s % 2), .14, 1900), s * B / 4, .5)
    for s in range(36): bx.put(box(M(('C5', 'F5', 'Ab5', 'G5', 'Db5', 'F5', 'Ab5', 'E5')[s % 8]) + (12 if s >= 28 else 0)), s * B / 2, .30, .25 * (-1) ** s)
    st.put(strings([M('F3'), M('C4'), M('Gb4')], 6 * B, 1300, 5.0 * B, .1, .4), 12 * B, .9); st.put(strings([29, 41], 17 * B, 380, 1, .3), 0, .6)
    i = int(18 * B * SR); st.a[i:] = 0; bx.a[i:] = 0
    for b, n in ((18.5, 'C5'), (19, 'F5'), (20.5, 'Ab5'), (21, 'F4'), (21, 'C5')): bx.put(box(M(n)), b * B, .5)
    st.put(strings([29, 41, 48], 1.0, 600, .02, .8), 21 * B, .8)
    return room(bx.a, .3) + room(st.a, .2)
if __name__ == '__main__':
    import sys
    for n, f in ((sys.argv[1], dict(score_film=film, score_teaser=teaser)[sys.argv[1]]),):
        a = f(); a /= np.sqrt((a ** 2).mean()); a *= .07; wf.write(n + '.wav', SR, a.astype(np.float32)); print(n, len(a) / SR, 'peak', round(float(np.abs(a).max()), 2))
