# Qonşu / Şəfəq xanım — edit data. Times are main-video seconds.
TOPIC = 'Səhərlər sizi ən tez nə əsəbiləşdirir?'
DUR = 157.70
MZ_T0 = 138.3333          # HeyGen Məzahir track starts here (mz.mp4 frame 0)
# output = hook (Məzahir dayı angry, 2-3 s) + the whole video from 0
HOOK = (138.50, 140.72)
# main video: hay ('ot çəkmək') part removed, speechless gaps cut, long laugh shortened
MAIN = [(0.0, 2.0), (27.15, 46.0), (47.0, 55.9), (58.05, 61.1), (62.15, 73.05), (74.0, 83.0), (83.55, 89.15),
        (90.2, 116.6), (118.2, 145.75), (146.55, DUR)]
SEGS = [HOOK]+MAIN
SWIPE_SEGS = {1, 2}          # purple swipe only into the video and over the hay cut; other cuts are plain jump cuts
ANGER = (138.55, 140.75)     # Məzahir arrives angry (same effects as the intro)
PREP = None                  # (no label: the audience must not know who plays Məzahir)
import os as _os
if _os.environ.get('TESTSEGS'): SEGS = eval(_os.environ['TESTSEGS'])

# camera: only the speaker; during the phone caller -> a listening host (never L 3-16s: hands at nose)
SHOTS = [   # R/L = one host, B = both hosts (two cards), MZ = Məzahir
    (0.00, 'R'), (17.60, 'L'), (19.00, 'B'), (22.10, 'L'), (25.30, 'B'), (31.00, 'L'), (36.80, 'B'),
    (39.30, 'R'), (46.50, 'L'), (49.60, 'R'), (52.80, 'B'), (58.30, 'R'), (60.35, 'L'), (62.10, 'B'), (66.00, 'R'),
    (70.10, 'L'), (74.00, 'B'), (75.30, 'R'), (84.50, 'L'), (86.40, 'R'), (90.20, 'B'), (95.90, 'R'),
    (104.30, 'B'), (110.30, 'R'), (115.50, 'L'), (117.90, 'R'), (121.00, 'B'), (123.50, 'R'), (124.60, 'L'),
    (126.80, 'R'), (134.00, 'L'), (138.55, 'MZ'), (143.00, 'L'), (145.20, 'B'), (148.30, 'L'), (150.25, 'MZ'),
]
# horizontal framing (centre of the 1080 crop inside the 1430-wide scaled box / mz 1592-wide)
CX = {'L': 0.47, 'R': 0.42, 'MZ': 0.60}

# (start, end, speaker, text, highlight words)  speaker: E=Elgün, L=sol aparıcı, P=zəng, M=Məzahir
SALAM_T0, SALAM_T1 = 32.00, 34.50
# phone caller audible (tag shown regardless of subtitles)
PHONE = [(3.1, 11.38), (12.94, 14.2), (17.74, 22.12), (25.26, 39.34), (47.06, 49.16), (62.22, 65.88), (69.26, 69.94),
         (74.04, 75.32), (90.28, 101.12), (105.4, 110.22), (146.62, 147.86)]
CAPS = [   # only the punchlines, only text that is certain
    (0.00, 1.96, 'E', 'Qonşu niyə əsəbiləşdirib? Öncə onu deyin.', ['Qonşu', 'əsəbiləşdirib?']),
    (3.10, 5.92, 'P', 'İlk öncə onu deyim. Səhər-səhər ot çəkirdim.', ['ot', 'çəkirdim.']),
    (SALAM_T0, SALAM_T1, 'P', 'Salam verdim bu xanıma, verməz olaydım!', ['verməz', 'olaydım!']),
    (66.10, 69.04, 'E', 'Adı nədir? Qonşunuzun adı nədir?', ['adı']),
    (69.24, 69.96, 'P', 'Sara xanımdır.', ['Sara']),
    (75.32, 77.76, 'E', 'Gözlə bir dəqiqə! Sara, iki kəlmə sözüm var.', ['Sara,']),
    (77.84, 81.70, 'E', 'Sara, səndən gözləməzdim. Heç səndən gözləməzdim.', ['gözləməzdim.']),
    (81.70, 82.92, 'E', 'Sənə ayıb olsun, bu bir.', ['ayıb']),
    (138.62, 140.62, 'M', 'Ver o Saranın nömrəsini mənə!', ['Saranın', 'nömrəsini']),
    (146.62, 147.86, 'P', 'Yaşa, Məzahir dayı!', ['Yaşa,']),
    (150.28, 155.34, 'M', 'Çiçək kimi qıza salam verməyə adam qaçar... Qaçar-qaçar Sabirabada gedər ki, salam verim, qayıdım!', ['Çiçək', 'Sabirabada']),
    (155.42, 157.56, 'M', 'O cür xanım, o cür xanım!', ['xanım!']),
]

# meme cards: (t0, t1, clip, x_centre, y_centre, width, rotation, sound, sound_gain, label)
MEMES = [  # (t0, t1, clip, x, y, max_w, rotation, sound, gain, label) — lower-left zone, never on faces
    (11.55, 13.30, 'confused', 265, 1270, 400, -4, 'huh', 0.9, None),
    (39.40, 41.70, 'pedro', 265, 1270, 400, -4, 'vineboom', 0.8, None),
    (53.00, 55.80, 'dicaprio', 265, 1270, 400, -4, None, 0, None),
    (77.90, 80.20, 'chipmunk', 265, 1270, 400, -4, 'dundun', 0.75, None),
    (81.75, 83.50, 'disappointed', 265, 1270, 400, -4, None, 0, None),
    (146.65, 148.20, 'kane', 265, 1270, 400, -4, 'applause', 0.35, None),
    (152.40, 155.30, 'naruto', 265, 1290, 420, -4, None, 0, None),
    (155.45, 157.60, 'chef', 265, 1270, 400, -4, None, 0, None),
]

# graphs and comic bits
GAUGE = (0.20, 2.90)            # Əsəb-metr (needle to red)
TOZ = (6.00, 9.60)              # TOZ loading bar
SALAM_CHART = (41.90, 46.40)    # Salam vs Cavab
MAP = (150.40, 152.30)          # Bakı -> Sabirabad route (before the Naruto run card)
BURSTS = [  # (t, text, x, y, colour)
    (8.10, 'PUF!', 860, 1390, 'Y'), (75.35, 'POW!', 860, 1390, 'Y'), (104.30, 'HA-HA!', 840, 1390, 'C'),
]
EMOJIS = [  # (t0, t1, code, x, y, size)
    (6.20, 9.60, '1f4a8', 950, 1230, 150), (20.20, 22.10, '1f69c', 950, 1230, 160),
    (36.90, 39.30, '1f443', 950, 1230, 150), (113.30, 116.50, '1f349', 950, 1230, 160),
    (101.20, 104.20, '1f33e', 950, 1230, 150),
]
SFX = [  # extra small hits (t, name, gain)
    (8.10, 'vineboom', 0.35), (75.35, 'vineboom', 0.45),
]

# subtitles from the Gemini transcript, placed on measured word timings: (speaker, [(word, start)], end)
import json as _json
CAPW = _json.load(open('/tmp/claude-0/s/567811861160/scratchpad/w19/capw.json', encoding='utf-8'))
HI_WORDS = {'burnunun', 'ucu', 'ucuna', 'ucundan', 'sara', 'saranın', 'saraya', 'məzahir', 'dayı', 'dayını', 'əsəbləşdi', 'əsəbləşib',
            'dəyirmançı', 'sabirabada', 'qarpızın', 'fasonda', 'fason', 'ayıb', 'gözləməzdim', 'yaşa', 'nömrəsini', 'qonşu', 'əstağfurullah'}
