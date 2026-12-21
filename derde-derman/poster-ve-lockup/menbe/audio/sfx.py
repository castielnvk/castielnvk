# Soft SFX for the 15 s animated posters, timed to anim.js / anim2.js
# python3 sfx.py out.wav [klinika|kardioqram|kapsul]
import sys, numpy as np, wave
sys.path.insert(0, '/workspace/castielnvk/sozumun-cani/shared')
import audiolib as A
A.N = int(A.SR * 15); A.DUR = 15
from audiolib import *
b = Bus()
V = sys.argv[2] if len(sys.argv) > 2 else 'klinika'
def silk(d, g): return lpf(bpf(noise(d), 600, 2600), 2200) * np.sin(np.linspace(0, np.pi, int(d*SR)))**2 * g
def tick(g): return lpf(click(0.04, 1, 1800), 2500) * g
def heart(t, g=1.0):
    b.put(t, lpf(thump(52, 0.5), 300), 0.55*g); b.put(t+0.22, lpf(thump(46, 0.45), 300), 0.40*g)
heart(0.12); heart(0.95, 0.8)
if V != 'kapsul': b.put(1.05, lpf(bell(880, 1.6), 2200), 0.10)           # soft ECG peak tone (bell, not a beep)
b.put(0.85, whoosh(0.5, 300, 1200), 0.10, -0.2)          # logos drop
b.put(1.45, whoosh(0.6, 250, 1400), 0.16, -0.6)          # guest from left
b.put(1.85, whoosh(0.6, 250, 1400), 0.16, 0.6)           # presenter from right
b.put(3.05, lpf(drop(700), 1800), 0.16, 0.3)              # presenter card
b.put(3.85, lpf(drop(600), 1800), 0.16, -0.3)             # guest card
b.put(4.85, whoosh(0.55, 200, 900), 0.14)                 # date bar
if V == 'klinika':
    for k in range(5):                                     # clock ticks while hand rotates
        b.put(5.25 + k*0.22, tick(0.10 - k*0.012), 1.0, 0.4)
else:
    b.put(5.45, lpf(drop(520), 1600), 0.12, 0.3)          # time text lands
b.put(6.85, silk(0.9, 0.10), 1.0, -0.3)                   # glass sheen
heart(9.0, 0.7)
if V != 'kapsul': b.put(9.15, lpf(bell(880, 1.6), 2200), 0.07)
b.put(10.85, silk(0.9, 0.09), 1.0, 0.3)
if V == 'kapsul':  # sürətli versiya: hər şey 2 s-də açılır (anim2.js TM.D) — yuxarıdakı hadisələri əvəz edir
    b = Bus()
    heart(0.02)
    b.put(0.0, whoosh(0.45, 300, 1200), 0.10)             # logos
    b.put(0.05, whoosh(0.5, 250, 1400), 0.15, -0.6)       # guest capsule from left
    b.put(0.22, whoosh(0.5, 250, 1400), 0.15, 0.6)        # presenter capsule from right
    b.put(0.75, lpf(drop(700), 1800), 0.14, 0.3)          # presenter name
    b.put(0.95, lpf(drop(600), 1800), 0.14, -0.3)         # guest name
    b.put(1.25, lpf(bell(660, 2.2), 1800), 0.11, 0.3)     # topic
    b.put(1.3, whoosh(0.4, 200, 900), 0.10)               # bottom line
    b.put(1.55, lpf(drop(520), 1600), 0.10)               # date / time
    b.put(4.9, silk(0.9, 0.10), 1.0, -0.3)                # sheen
    heart(7.45, 0.7)                                      # rim pulse
    b.put(10.4, silk(0.9, 0.09), 1.0, 0.3)
L, R = reverb(b.L, b.R, 2.0, 0.22, 2400)
m = max(np.abs(L).max(), np.abs(R).max()); L, R = L/m*0.7, R/m*0.7
x = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
