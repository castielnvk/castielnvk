"""Synthesised sound design for the launch reel (no third-party audio). python3 sfx.py -> sfx.wav"""
import os
import wave
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 16.5
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(7)
out = np.zeros((int(SR * DUR), 2))


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    sig = sig[: len(out) - i] * gain
    out[i:i + len(sig), 0] += sig * (1 - pan) ** .5
    out[i:i + len(sig), 1] += sig * (1 + pan) ** .5 / 1.0


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(t / max(a, 1e-4), 1) * np.exp(-t / d)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)


def lp(x, f):
    return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x)


def thud():  # rubber stamp hit
    n = int(.45 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (95 * np.exp(-t * 9) + 45) * t) * env(n, .002, .09)
    knock = lp(rng.standard_normal(n), 1800) * env(n, .001, .03)
    return body * .9 + knock * .5


def whoosh(d=.55, lo=300, hi=3000):
    n = int(d * SR); t = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    sweep = np.concatenate([bp(noise[i:i + 2400], lo + (hi - lo) * t[i], lo + (hi - lo) * t[i] * 1.6 + 200) for i in range(0, n, 2400)])[:n]
    return sweep * np.sin(np.pi * t) ** 2 * .9


def pop(f=880):
    n = int(.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t * (1 + .4 * np.exp(-t * 40))) * env(n, .001, .03)


def tick():
    n = int(.06 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .6 + np.sin(2 * np.pi * 2400 * t) * .3) * env(n, .0005, .012)


def chime(freqs=(659.3, 987.8, 1318.5), d=2.2):
    n = int(d * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (1.6 + i)) / (i + 1) for i, f in enumerate(freqs)) * np.minimum(t / .005, 1)


def pad():  # soft warm chord bed (D major add9), slow swell
    n = len(out); t = np.arange(n) / SR
    sig = np.zeros(n)
    for f in (146.83, 220.0, 293.66, 369.99, 329.63):
        sig += np.sin(2 * np.pi * f * t + rng.random() * 6) + .3 * np.sin(2 * np.pi * f * 1.003 * t)
    sig = lp(sig, 1200) * (0.75 + 0.25 * np.sin(2 * np.pi * .25 * t))
    fade = np.minimum(t / 1.5, 1) * np.minimum((DUR - t) / 1.2, 1)
    return sig * fade / 5


bed = pad()
out[:, 0] += bed * .22; out[:, 1] += bed * .22

for t in (1.17, 1.77, 2.37):
    add(thud(), t, 1.0)
for t in (3.3, 6.9, 10.7):
    add(whoosh(), t, .35)
add(pop(660), 4.0, .35)
for i, t in enumerate((4.15, 4.75, 5.35)):
    add(whoosh(.7, 800, 4000), t, .12, pan=-.3 + .3 * i)
    add(pop(880 + 110 * i), t + .65, .4)
for i in range(4):
    st = 7.65 + i * .55
    add(whoosh(.3, 1000, 5000), st, .1)
    add(tick(), st + .4, .5)
add(whoosh(1.9, 200, 2500), 11.0, .28)  # plane fly-in
add(chime(), 13.1, .35)
add(pop(1046.5), 13.8, .35)

out /= np.max(np.abs(out)) / .8
with wave.open(os.path.join(HERE, 'sfx.wav'), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype('<i2').tobytes())
print('ok')
