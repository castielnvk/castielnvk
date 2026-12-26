# Məzahir dayı sponsor song — continuous, nothing cut. Source w15/combo.mov.
import json, os, random
from engine import YEL, MAG, CYA, INK, WHITE, PURP, WDIR
HEADER = ''
OBA_Y = (255, 205, 0); GOLD2 = (255, 211, 110); SKY = (140, 200, 255); PINK = (255, 140, 180)
def caller_name(st): return ''
_C = [
    ('i1', dict(a=0, b=12.0, lay='stack', hide='L')), ('r1', dict(a=12.0, b=13.95, lay='stack')), ('i2', dict(a=13.95, b=27.4, lay='stack', hide='L')),
    ('r2', dict(a=27.4, b=29.95, lay='stack')), ('i3', dict(a=29.95, b=41.0, lay='stack', hide='L')), ('r3', dict(a=41.0, b=43.35, lay='stack')),
    ('i4', dict(a=43.35, b=56.7, lay='stack', hide='L')), ('i5', dict(a=57.8333, b=69.1, lay='stack', hide='L')), ('r4', dict(a=69.1, b=72.95, lay='spot')),
    ('i6', dict(a=72.95, b=84.5, lay='stack', hide='L')), ('t1', dict(a=84.5, b=89.2, lay='stack')), ('m0', dict(a=89.2, b=93.3667, lay='spot')), ('m1', dict(a=93.3667, b=98.45, lay='spot')),
    ('m2', dict(a=98.45, b=100.7667, lay='stack')), ('t2', dict(a=100.7667, b=102.2, lay='stack')), ('t3', dict(a=102.2, b=107.05, lay='stack', hide='L')),
]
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
    ('R', 0, 2.29, 'Bilmirəm nağayrım, nətər eyləyim,', {'hi': []}),
    ('R', 2.32, 6.1, 'İstədim qızını, vermədi mana.', {'hi': ['vermədi']}),
    ('R', 7.0, 9.57, "Traktor, kombayn aldım Prior'dan,", {'hi': ['Traktor,', 'kombayn', "Prior'dan,"]}),
    ('R', 9.6, 12.35, 'Yenə də vermədi, od qoydu mana.', {'hi': ['vermədi,']}),
    ('R', 14.04, 16.57, 'Öynüzün təmiri Sobsan boyadan,', {'hi': ['Sobsan']}),
    ('R', 16.6, 21.89, "Hər gün bazarlığız qonşu Oba'dan.", {'hi': ["Oba'dan."]}),
    ('R', 21.92, 24.63, 'De, bundan artıq nağayrım ona?', {'hi': []}),
    ('R', 24.66, 27.79, 'İstədim dədəndən, vermədi mana.', {'hi': ['vermədi']}),
    ('R', 28.78, 31.55, 'Nənəni gətirdim axır ki yola,', {'hi': []}),
    ('R', 32.21, 34.79, "Kinoya göndərdim City Park Mall'a.", {'hi': ['City', 'Park', "Mall'a."]}),
    ('R', 34.82, 37.95, 'De, bundan artıq nağayrım ona?', {'hi': []}),
    ('R', 38.1, 41.35, 'İstədim dədəndən, vermədi mana.', {'hi': ['vermədi']}),
    ('R', 42.68, 45.3, 'Deyəsən, narazı qaldı qardaşın,', {'hi': []}),
    ('R', 45.94, 48.65, "Jaecoo'dan ona da qara bir maşın.", {'hi': ["Jaecoo'dan"]}),
    ('R', 49.0, 52.15, 'Etdiyim yaxşılığı görmürmü dədən?', {'hi': []}),
    ('R', 53.06, 56.68, 'İstədim mən səni, vermədi nədən?', {'hi': ['vermədi']}),
    ('R', 57.92, 60.45, 'Mana imdad elə, Məzahir dayı,', {'hi': ['Məzahir', 'dayı,']}),
    ('R', 60.75, 63.14, 'Vicdansız, qızını verməyir mana.', {'hi': ['Vicdansız,']}),
    ('R', 63.17, 66.44, 'Bir səbət hədiyyə Orqanik kənd payı,', {'hi': ['Orqanik', 'kənd', 'payı,']}),
    ('R', 66.47, 69.08, 'Yenə də vermədi, od qoydu mana.', {'hi': ['vermədi,']}),
    ('R', 69.11, 73.2, 'Yenə də vermədi, od qoydu mana.', {'hi': ['vermədi,']}),
    ('R', 93.6, 96.52, 'Səni verənə min şükür!', {'hi': ['şükür!']}),
    ('R', 96.55, 98.67, 'Min, min, min şükür!', {'hi': ['şükür!']}),
    ('R', 98.7, 101.05, 'Səni verənə min şükür!', {'hi': ['şükür!']}),
    ('R', 73.7, 75.79, 'Ey, sən ardın gətir,', {'hi': []}),
    ('R', 75.82, 77.92, "bax, Gilavar'da bir dənə məclis qur.", {'hi': ["Gilavar'da"]}),
    ('R', 77.95, 80.42, "Qəşəng, Gilavar'la da bir sına və", {'hi': ["Gilavar'la"]}),
    ('R', 80.45, 83.4, "Legato'dan kişiyə bir yaxşı pencək götür.", {'hi': ["Legato'dan", 'pencək']}),
    ('L', 83.64, 85.43, 'Bəh-bəh, O to go var.', {'hi': ['O', 'to', 'go']}),
    ('R', 85.46, 89.25, "Kişini apar, O to go'da bir kofe içsinlər, bir söhbət...", {'hi': ['O', 'to', "go'da"]}),
    ('R', 89.9, 93.6, 'Sonra bax gör, hə, nə qalır orda.', {'hi': []}),
    ('R', 100.79, 103.5, 'Aləmi qatdın bir-birinə, Məzahir dayı!', {'hi': ['Məzahir', 'dayı!']}),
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
    kin('MƏZAHİR DAYI', o(0.20), o(4.30), 540, 1560, 100, accent=GOLD2)
    lab('SPONSOR ŞEİRİ', o(0.40), o(4.30), 540, 1720, 40, emoji='1f4dc')
    em('1f3a4', o(0.30), o(4.30), 880, 420, 170)
    em('1f69c', o(7.0), o(11.6), 880, 420, 170)
    lab('PRIOR', o(8.82), o(11.6), 540, 1720, 42, emoji='1f69c')
    em('1f3a8', o(15.24), o(18.0), 880, 420, 170)
    lab('SOBSAN', o(15.24), o(18.0), 540, 1720, 42, emoji='1f3a8')
    em('1f6d2', o(21.1), o(23.6), 880, 420, 170)
    lab('OBA', o(21.1), o(23.6), 540, 1720, 42, emoji='1f6d2')
    em('1f3ac', o(32.3), o(36.6), 880, 420, 170)
    lab('CITY PARK MALL', o(33.5), o(36.6), 540, 1720, 42, emoji='1f3ac')
    em('1f697', o(45.94), o(49.0), 880, 420, 170)
    lab('JAECOO', o(45.94), o(49.0), 540, 1720, 42, emoji='1f697')
    em('1f9fa', o(63.9), o(68.2), 880, 420, 170)
    lab('ORQANİK KƏND PAYI', o(65.2), o(68.2), 540, 1720, 42, emoji='1f9fa')
    em('1f37d', o(76.0), o(79.6), 880, 420, 170)
    lab('GİLAVAR', o(76.0), o(79.6), 540, 1720, 42, emoji='1f37d')
    em('1f9e5', o(80.45), o(83.4), 880, 420, 170)
    lab('LEGATO', o(80.45), o(83.4), 540, 1720, 42, emoji='1f9e5')
    em('2615', o(84.75), o(88.8), 880, 420, 160)
    lab('O TO GO', o(84.75), o(88.8), 540, 1720, 42, emoji='2615')
    burst('2764', 93.6, None, n=8, dur=2.0)
    lab('MƏZAHİR DAYI · 100% SƏHƏR ŞOUSU', o(104.9), o(107.0), 540, 1740, 40, emoji='1f44f')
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
    return [('whoosh', o(0.15), 0.10), ('sparkle', o(0.30), 0.08)]+[('pop', o(t), 0.06) for t in (7.0, 15.24, 21.1, 32.3, 45.94, 63.9, 76.0, 80.45)]+[('sparkle', o(93.6), 0.08)]
