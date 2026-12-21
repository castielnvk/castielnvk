"""Synthesised 120 BPM music bed + sound effects for the stock-footage reel (no third-party audio).
python3 music.py -> music.wav   (timings follow edl.json / anim.html)"""
import os
import wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 22.0
BEAT = 0.5  # 120 BPM
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(11)
out = np.zeros((int(SR * DUR), 2))


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= len(out):
        return
    sig = sig[: len(out) - i] * gain
    out[i:i + len(sig), 0] += sig * np.sqrt((1 - pan) / 2) * 1.414
    out[i:i + len(sig), 1] += sig * np.sqrt((1 + pan) / 2) * 1.414


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)


def lp(x, f):
    return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x)


def hp(x, f):
    return sosfilt(butter(2, f, 'highpass', fs=SR, output='sos'), x)


# ---------- instruments ----------
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (50 + 110 * np.exp(-t * 30)) * t) * env(n, .001, .12)


def hat(open_=False):
    n = int((.18 if open_ else .05) * SR)
    return hp(rng.standard_normal(n), 7000) * env(n, .0005, .06 if open_ else .012) * .5


def clap():
    n = int(.25 * SR); x = bp(rng.standard_normal(n), 900, 2500)
    e = sum(env(n, .001, .01) * (np.arange(n) >= int(k * SR)) for k in (0, .012, .024)) + env(n, .001, .08) * .5
    return x * e * .8


def bass(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 2 * f * t)
    return lp(s, 600) * env(n, .004, d * .6)


def pluck(f, d=.4):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** 1.5 for k in (1, 2, 3, 4))
    return s * env(n, .002, .12)


def pad_chord(freqs, d):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) + .3 * np.sin(2 * np.pi * f * 1.004 * t) for f in freqs)
    fade = np.minimum(t / .25, 1) * np.minimum((d - t) / .25, 1)
    return lp(s, 1500) * fade / len(freqs)


# ---------- sfx ----------
def thud():
    n = int(.45 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (95 * np.exp(-t * 9) + 45) * t) * env(n, .002, .09)
    knock = lp(rng.standard_normal(n), 1800) * env(n, .001, .03)
    return body * .9 + knock * .5


def whoosh(d=.55, lo=300, hi=3000):
    n = int(d * SR); t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    sweep = np.concatenate([bp(noise[i:i + 2400], lo + (hi - lo) * t[i], lo + (hi - lo) * t[i] * 1.6 + 200) for i in range(0, n, 2400)])[:n]
    return sweep * np.sin(np.pi * t) ** 2 * .9


def shutter():
    n = int(.14 * SR)
    a = hp(rng.standard_normal(n), 2500) * env(n, .0005, .008)
    b = np.roll(hp(rng.standard_normal(n), 1800) * env(n, .0005, .012), int(.06 * SR))
    return (a + b * .8)


def pop(f=880):
    n = int(.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t * (1 + .4 * np.exp(-t * 40))) * env(n, .001, .03)


def tick():
    n = int(.06 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .6 + np.sin(2 * np.pi * 2400 * t) * .3) * env(n, .0005, .012)


def chime(freqs=(659.3, 987.8, 1318.5), d=2.2):
    n = int(d * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (1.6 + i)) / (i + 1) for i, f in enumerate(freqs)) * np.minimum(t / .005, 1)


# ---------- arrangement ----------
# chords every 2 s (4 beats): D, Bm, G, A
CHORDS = [(73.42, (293.66, 369.99, 440.0, 659.25)), (61.74, (246.94, 293.66, 369.99, 554.37)),
          (49.0, (196.0, 246.94, 293.66, 440.0)), (55.0, (220.0, 277.18, 329.63, 493.88))]
END_BEAT = 16.5
for bar in range(11):
    t0 = bar * 2.0
    root, chord = CHORDS[bar % 4]
    if t0 < 20.0:
        add(pad_chord(chord, 2.0 if t0 < 18 else 4.0), t0, .22 if t0 >= 3 else .16)
    for b in range(8):  # 8th notes
        t = t0 + b * BEAT / 2
        if t >= END_BEAT:
            break
        if t < 3.0:  # intro: soft arpeggio
            add(pluck(chord[b % 4] * 2, .35), t, .08, pan=.4 if b % 2 else -.4)
            continue
        add(bass(root * (2 if b % 4 == 3 else 1), .24), t, .5)
        add(hat(), t + BEAT / 4, .25, pan=.3)
        if b % 2 == 0:
            add(kick(), t, .8)
        if b in (2, 6):
            add(clap(), t, .25)
        if b % 2 == 1:
            add(pluck(chord[(b // 2) % 4] * 2, .3), t, .06, pan=-.3)

add(whoosh(.9, 200, 4000), 2.2, .35)                    # into the drop
for t in (3.5, 4.0, 4.5):
    add(thud(), t, 1.0)                                  # stamps
for t in (6.0, 7.5, 9.0):
    add(whoosh(.45, 600, 5000), t - .4, .25)
    add(shutter(), t, .7)                                # country cuts
add(whoosh(.6), 10.2, .3)
for i in range(4):
    st = 10.85 + i * .5
    add(whoosh(.3, 1000, 5000), st, .1)
    add(tick(), st + .4, .5)
add(whoosh(.6), 13.7, .3)
add(pop(990), 14.15, .3); add(pop(1320), 14.6, .3)
add(whoosh(1.4, 150, 3000), 15.8, .35)                  # take-off riser
add(hat(True), 16.5, .3)
add(whoosh(1.9, 200, 2500), 17.0, .3)                   # plane draws the logo
add(chime(), 19.1, .4)
add(pop(1046.5), 19.8, .35)

t = np.arange(len(out)) / SR
fade = np.minimum(t / .3, 1) * np.minimum((DUR - t) / 1.2, 1)
out *= fade[:, None]
out /= np.max(np.abs(out)) / .85
with wave.open(os.path.join(HERE, 'music.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes())
print('ok')
