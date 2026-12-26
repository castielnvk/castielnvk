# "İstədim qızını, vermədi mana" — Məzahir dayı sponsor poem
import json as _json, os as _os
TOPIC = 'Sizcə, ilk addımı kim atmalıdır, qadın, yoxsa kişi?'
DUR = 107.1; MZ_T0 = 0.0; HOOK = (0.0, 0.0); PREP = None; PHONE = []; MEMES = []; EMOJIS = []; SFX = []
SEGS = [(0.0, 56.7), (57.8333, DUR)]      # speechless second between the two HeyGen clips removed
HAS_HOOK = False
if _os.environ.get('TESTSEGS'): SEGS = eval(_os.environ['TESTSEGS'])
SWIPE_SEGS = {1}
ANGER = GAUGE = TOZ = SALAM_CHART = MAP = (-5.0, -4.0)
SHOTS = [(0.0, 'MZ'), (12.0, 'B'), (13.9, 'MZ'), (27.4, 'B'), (29.9, 'MZ'), (41.0, 'B'), (43.3, 'MZ'), (69.1, 'B'), (72.9, 'MZ'),
         (74.9, 'R'), (84.5, 'L'), (85.6, 'R'), (93.35, 'MZ'), (98.45, 'B'), (100.75, 'R')]
CX = {'L': 0.5, 'R': 0.5, 'MZ': 0.5}
CAPW = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'capw.json'), encoding='utf-8'))
HI_WORDS = {'priordan', 'traktor', 'kombayn', 'sobsan', 'obadan', 'city', 'park', 'malla', 'jaecoodan', 'orqanik', 'kənd', 'payı', 'məzahir', 'dayı', 'vicdansız', 'vermədi', 'şükür', 'verənə'}
BURSTS = [(8.82, 'PRIOR', 800, 1370, 'Y', 2.4), (15.24, 'SOBSAN', 800, 1370, 'Y', 2.6), (21.1, 'OBA', 800, 1370, 'Y', 2.2), (33.5, 'CITY PARK MALL', 800, 1370, 'Y', 2.6),
          (45.94, 'JAECOO', 800, 1370, 'Y', 2.8), (65.2, 'ORQANİK KƏND PAYI', 780, 1370, 'Y', 2.6), (76.0, 'GİLAVAR', 260, 1370, 'Y', 3.4), (80.45, 'LEGATO', 260, 1370, 'Y', 2.8)]
EMOJIS = [(7.0, 11.2, '1f69c', 950, 1180, 150), (15.3, 17.8, '1f3a8', 950, 1180, 150), (21.2, 23.3, '1f6d2', 950, 1180, 150), (32.3, 36.1, '1f3ac', 950, 1180, 150),
          (46.0, 48.7, '1f697', 950, 1180, 150), (63.9, 67.8, '1f9fa', 950, 1180, 150), (76.1, 79.4, '1f37d', 120, 1180, 150), (80.5, 83.2, '1f9e5', 120, 1180, 150)]
