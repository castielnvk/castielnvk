# Məzahir dayı sponsor song — continuous, nothing cut. Source w15/combo.mov.
import json, os, random
from engine import YEL, MAG, CYA, INK, WHITE, PURP, WDIR
HEADER = ''
OBA_Y = (255, 205, 0); GOLD2 = (255, 211, 110); SKY = (140, 200, 255); PINK = (255, 140, 180)
def caller_name(st): return ''
_C = [('h', dict(a=21.8333, b=27.9, lay='stack', hide='L'))]
CLIPS = [c for _, c in _C]
IDX = {n: i for i, (n, _) in enumerate(_C)}
def ci(name): return IDX[name]
SPEAKERS = [(0.0, 107.1, 'R')]
SPK_GAIN = {'R': 1.0, 'L': 1.0, 'P': 1.0}
def speaker_at(st):
    for a, b, k in SPEAKERS:
        if a <= st < b: return k
    return None

CAPTIONS = [
    ('R', 21.92, 22.70, 'De,', {'big': True, 'hi': []}), ('R', 22.74, 24.6, 'bundan artıq nağayrım ona?', {'big': True, 'hi': ['nağayrım']}),
    ('R', 24.66, 26.45, 'İstədim dədəndən,', {'big': True, 'hi': ['dədəndən,']}), ('R', 26.48, 27.6, 'vermədi mana!', {'big': True, 'hi': ['vermədi', 'mana!']}),
]

LAUGHS = []
def COUNTER_START(s2o): return 1e9
def FLASHES(s2o): return []
def SHAKES(s2o): return []
def _o(s2o, t, c=None):
    if c:
        cl = CLIPS[ci(c)]
        t = min(max(t, cl['a']), cl['b'])
        return s2o(t, ci(c))
    return s2o(t)

def GAGS(s2o):
    o = lambda t, c=None: _o(s2o, t, c)
    G = []
    def em(code, t0, t1, x, y, size=170, **k):
        if t0 is None or t1 is None: return
        G.append(dict(kind='emoji', code=code, t0=t0, t1=t1, xy=(x, y), size=size, **k))
    def lab(text, t0, t1, x, y, size=44, **k):
        if t0 is None or t1 is None: return
        if y >= 1700 and os.environ.get('LAYV', 'B') in 'ABC': y = 1668
        G.append(dict(kind='label', text=text, t0=t0, t1=t1, xy=(x, y), size=size, **k))
    def kin(text, t0, t1, x=540, y=1560, size=96, **k):
        if t0 is None or t1 is None: return
        G.append(dict(kind='kinetic', text=text, t0=t0, t1=t1, xy=(x, y), size=size, **k))
    def burst(code, t, c, n=6, dur=1.6, size=100):
        t0 = o(t, c)
        if t0 is None: return
        r = random.Random(int(t*100))
        for i in range(n):
            side = -1 if i % 2 == 0 else 1
            x0 = 540+side*r.uniform(440, 500); y0 = 1650+r.uniform(-20, 60)
            G.append(dict(kind='float', code=code, t0=t0+i*0.12, t1=t0+i*0.12+dur, xy=(x0, y0),
                          to=(x0+side*r.uniform(-10, 20), y0-r.uniform(900, 1300)), size=int(size*0.85*r.uniform(0.8, 1.2)), rot=r.uniform(-20, 20)))
    lab('MƏZAHİR DAYI', o(21.9), o(27.85), 540, 1720, 46, emoji='1f3a4')
    em('1f494', o(26.48), o(27.85), 880, 420, 190)
    burst('1f494', 26.5, None, n=8, dur=1.3)
    G.extend(GAG_EXTRA)
    return G

GAG_EXTRA = []
def PUNCHES(s2o):
    return []

MUSIC_LEVEL = 0.0
def MUSIC_AUTOMATION(s2o):
    o = lambda t, c=None: _o(s2o, t, c)
    return []

def SFX(s2o):
    o = lambda t, c=None: _o(s2o, t, c)
    return []
