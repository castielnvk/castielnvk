# Məzahir dayı sponsor song — continuous, nothing cut. Source w15/combo.mov.
import json, os, random
from engine import YEL, MAG, CYA, INK, WHITE, PURP, WDIR
HEADER = ''
OBA_Y = (255, 205, 0); GOLD2 = (255, 211, 110); SKY = (140, 200, 255); PINK = (255, 140, 180)
def caller_name(st): return ''
_C = [
    ('intro', dict(a=0, b=5.0, lay='stack')),
    ('h1', dict(a=5.0, b=10.0, lay='stack', hide='L')),
    ('c1', dict(a=10.0, b=20.8, lay='spot')),
    ('a1', dict(a=20.8, b=32.0, lay='stack')),
    ('h2', dict(a=32.0, b=38.8, lay='stack', hide='L')),
    ('c2', dict(a=38.8, b=54.0, lay='spot')),
    ('a2', dict(a=54.0, b=73.6, lay='stack')),
    ('h3', dict(a=73.6, b=82.2, lay='stack', hide='L')),
    ('a3', dict(a=82.2, b=90.4, lay='stack')),
    ('c3', dict(a=90.4, b=104.6, lay='spot')),
    ('h4', dict(a=104.6, b=106.4, lay='stack', hide='L')),
    ('a4', dict(a=106.4, b=113.0, lay='stack')),
    ('c4', dict(a=113.0, b=116.7, lay='spot')),
    ('a4b', dict(a=116.7, b=118.6, lay='stack')),
    ('c5', dict(a=118.6, b=125.5, lay='spot')),
    ('a5', dict(a=125.5, b=135.7, lay='stack')),
]
CLIPS = [c for _, c in _C]
IDX = {n: i for i, (n, _) in enumerate(_C)}
def ci(name): return IDX[name]
SPEAKERS = [(0.0, 135.7, 'R')]
SPK_GAIN = {'R': 1.0, 'L': 1.0, 'P': 1.0}
def speaker_at(st):
    for a, b, k in SPEAKERS:
        if a <= st < b: return k
    return None

CAPTIONS = [
    ('R', 0.00, 4.40, 'Bu şeirin mənasını yar gərək qana,', {'hi': ['şeirin', 'qana,']}),
    ('R', 4.44, 9.60, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 11.82, 15.00, 'Gizlətmə eşqini, bəlli et mənə,', {'hi': ['eşqini,']}),
    ('R', 15.08, 20.20, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 20.86, 23.30, 'Dədəmi, bibimi razı salacağam,', {'hi': ['razı']}),
    ('R', 23.38, 26.90, 'Həyətdə palatkalı bir toy quracağam,', {'hi': ['palatkalı', 'toy']}),
    ('R', 26.94, 29.90, 'İstəsən, sənə bir dovşan vuracağam,', {'hi': ['dovşan']}),
    ('R', 30.00, 32.65, 'Gizlətmə eşqini, hə de mənə,', {'hi': ['eşqini,']}),
    ('R', 32.70, 37.30, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 37.92, 40.00, 'Jaecoo’dan sənə bir maşın alacağam,', {'hi': ['Jaecoo’dan', 'maşın']}),
    ('R', 40.06, 45.30, 'Evimizə Sobsandan oboy alacağam, oboy vuracağam,', {'hi': ['Sobsandan', 'oboy']}),
    ('R', 45.40, 48.70, 'Gizlətmə eşqini, hə de mənə,', {'hi': ['eşqini,']}),
    ('R', 48.74, 53.00, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 54.12, 58.20, 'Qaraqaş, yekəbığ, vicdansız dədən,', {'hi': ['vicdansız', 'dədən,']}),
    ('R', 58.28, 61.70, 'Kombayn alacağam Prior lizinqdən,', {'hi': ['Prior', 'lizinqdən,']}),
    ('R', 61.80, 65.70, 'Təki sən eşqini gizlətmə mənə,', {'hi': ['eşqini']}),
    ('R', 65.78, 69.90, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 69.94, 73.90, 'Gözümü tikmərəm qoyuna-mala,', {'hi': ['qoyuna-mala,']}),
    ('R', 73.94, 77.10, 'Arabir gedərəm City Park mola,', {'hi': ['City', 'Park']}),
    ('R', 77.16, 82.95, 'Getmədi nənən də mənimlə yola,', {'hi': ['nənən']}),
    ('R', 83.00, 89.40, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 90.58, 93.00, 'Pendir, qatığını istəmərəm mən,', {'hi': ['Pendir,', 'qatığını']}),
    ('R', 93.14, 95.90, 'Orqanik kənd payı nə günə durur?', {'hi': ['kənd', 'payı']}),
    ('R', 96.36, 99.40, 'Taylarım evlənir, bir yuva qurur,', {'hi': ['yuva']}),
    ('R', 99.56, 102.50, 'Dərdini alaram, naz etmə mənə,', {'hi': ['naz']}),
    ('R', 102.58, 105.90, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 106.20, 108.00, 'Hələ ardı var!', {'big': True, 'hi': ['ARDI', 'VAR!']}),
    ('R', 108.22, 112.60, 'Söz verirəm, gedəcəyik Dubaya, bilirsən necə?', {'hi': ['Dubaya,']}),
    ('R', 113.06, 115.60, 'Toyumuza hədiyyə Gilavar verəcək.', {'hi': ['Gilavar']}),
    ('R', 115.70, 118.50, 'Ayfon istəyirdin, alacağam sənə,', {'hi': ['Ayfon']}),
    ('R', 118.60, 122.00, 'Onu da Obamız hədiyyə verər.', {'hi': ['Obamız']}),
    ('R', 122.54, 125.40, 'Dərdini alaram, naz etmə mənə,', {'hi': ['naz']}),
    ('R', 125.62, 128.30, 'İnsafsız, nə qayrım? Sevirəm dana!', {'hi': ['Sevirəm', 'dana!']}),
    ('R', 128.34, 133.20, 'İnsafsız, nə qayrım? Sevirəm dana!', {'big': True, 'hi': ['SEVİRƏM', 'DANA!']}),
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
    burst('2764', 7.0, None, n=6, dur=1.8)
    em('1f492', o(23.6), o(26.9), 880, 420, 170)
    em('26fa', o(24.4), o(26.9), 170, 1200, 150)
    em('1f407', o(28.0), o(29.95), 880, 420, 170)
    em('1f697', o(38.0), o(40.0), 900, 1100, 170)
    lab('JAECOO', o(38.0), o(40.0), 540, 1720, 42, emoji='1f697')
    em('1f58c', o(41.6), o(45.3), 900, 1100, 160)
    lab('SOBSAN', o(41.6), o(45.3), 540, 1720, 42, emoji='1f3e0')
    em('1f474', o(54.2), o(58.2), 880, 420, 170)
    em('1f69c', o(58.6), o(61.7), 880, 420, 180)
    lab('PRIOR LİZİNQ', o(58.6), o(61.7), 540, 1720, 42, emoji='1f69c')
    burst('1f60d', 67.0, None, n=5, dur=1.6)
    em('1f411', o(71.8), o(73.9), 880, 420, 170)
    em('1f6cd', o(74.6), o(77.1), 900, 1100, 170)
    lab('CITY PARK', o(74.6), o(77.1), 540, 1720, 42, emoji='1f6cd')
    em('1f475', o(80.0), o(82.9), 880, 420, 170)
    em('1f9c0', o(90.6), o(93.0), 880, 420, 160)
    em('1f95b', o(91.4), o(93.0), 170, 1200, 140)
    em('1f33f', o(93.2), o(95.9), 880, 420, 160)
    em('1f3e1', o(98.2), o(99.4), 880, 420, 170)
    em('2708', o(110.0), o(112.6), 880, 420, 170)
    em('1f3d9', o(110.6), o(112.6), 170, 1200, 150)
    em('1f37d', o(113.8), o(115.6), 900, 1100, 160)
    lab('GİLAVAR', o(113.8), o(115.6), 540, 1720, 42, emoji='1f37d')
    em('1f4f1', o(115.7), o(118.5), 880, 420, 170)
    em('1f381', o(119.6), o(122.0), 900, 1100, 160)
    lab('OBA', o(119.6), o(122.0), 540, 1720, 42, emoji='1f381')
    burst('2764', 129.0, None, n=8, dur=2.0)
    lab('MƏZAHİR DAYI · 100% SƏHƏR ŞOUSU', o(133.7), o(135.65), 540, 1740, 40, emoji='1f44f')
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
    return [('whoosh', o(0.15), 0.10), ('sparkle', o(0.30), 0.08), ('pop', o(23.6), 0.06), ('pop', o(28.0), 0.06),
            ('pop', o(38.0), 0.06), ('pop', o(41.6), 0.06), ('pop', o(58.6), 0.06), ('pop', o(74.6), 0.06),
            ('sparkle', o(106.2), 0.08), ('pop', o(113.8), 0.06), ('pop', o(119.6), 0.06), ('sparkle', o(133.3), 0.08)]
