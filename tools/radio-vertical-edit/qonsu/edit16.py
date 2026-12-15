# Qonşu / Şəfəq xanım — edit data. Times are main-video seconds.
TOPIC = 'Səhərlər sizi ən tez nə əsəbiləşdirir?'
DUR = 157.70
MZ_T0 = 138.3333          # HeyGen Məzahir track starts here (mz.mp4 frame 0)
# output = hook (Məzahir dayı angry, 2-3 s) + the whole video from 0
HOOK = (140.35, 143.00)
SEGS = [HOOK, (0.0, DUR)]
import os as _os
if _os.environ.get('TESTSEGS'): SEGS = eval(_os.environ['TESTSEGS'])

# camera: only the speaker; during the phone caller -> a listening host (never L 3-16s: hands at nose)
SHOTS = [
    (0.00, 'R'), (17.60, 'L'), (25.30, 'R'), (31.00, 'L'), (39.30, 'R'), (46.50, 'L'),
    (49.60, 'R'), (52.80, 'L'), (58.30, 'R'), (62.10, 'L'), (66.00, 'R'), (70.10, 'L'),
    (75.30, 'R'), (90.20, 'L'), (95.90, 'R'), (109.20, 'L'), (110.30, 'R'),
    (MZ_T0, 'MZ'), (143.00, 'L'), (150.25, 'MZ'),
]
# horizontal framing (centre of the 1080 crop inside the 1430-wide scaled box / mz 1592-wide)
CX = {'L': 0.47, 'R': 0.42, 'MZ': 0.60}

# (start, end, speaker, text, highlight words)  speaker: E=Elgün, L=sol aparıcı, P=zəng, M=Məzahir
CAPS = [
    (0.00, 1.96, 'E', 'Qonşu niyə əsəbiləşdirib? Öncə onu deyin.', ['Qonşu', 'əsəbiləşdirib?']),
    (3.10, 5.92, 'P', 'İlk öncə onu deyim. Səhər-səhər ot çəkirdim.', ['ot', 'çəkirdim.']),
    (5.98, 11.38, 'P', 'Ot çəkən insanın da istər-istəməz üstü toza batır, kirli olur da, fəhlə geyimində olursan.', ['toza', 'batır,']),
    (11.48, 12.74, 'E', 'Ot çəkirdiniz?', ['Ot']),
    (12.94, 14.20, 'P', 'Hə, bəli.', []),
    (14.36, 16.50, 'E', 'Otu hara çəkirdiniz? Hardan hara dartırdınız?', ['Otu', 'dartırdınız?']),
    (16.70, 17.48, 'L', 'Ot biçini idi?', ['biçini']),
    (17.74, 22.12, 'P', 'Yox, elə yox. Aparat var, traktorda da çəkirlər.', ['Aparat', 'traktorda']),
    (22.12, 25.26, 'L', 'Bəli, bəli... Təbii ki, o da toz olacaq.', ['toz']),
    (25.86, 36.74, 'P', 'O moment işıq keçdi, çıxdım küçəyə. Küçədə qonşumuz gedirdi övladları ilə. Salam verdim bu xanıma, verməz olaydım! Dünəndən özümnən asılı deyil, əsəb keçirdirəm.', ['işıq', 'qonşumuz', 'olaydım!', 'əsəb']),
    (36.82, 39.34, 'P', 'Burnunun ucunda salamımı aldı.', ['Burnunun', 'ucunda']),
    (44.85, 45.86, 'E', '«Salam, qonşu.»', ['qonşu.»']),
    (47.12, 49.14, 'P', 'Nə dedin? Burnunun ucuna...', ['Burnunun', 'ucuna...']),
    (49.68, 52.84, 'E', 'Burnunun ucuna. Vura bilmirdiniz burnunun ucuna?', ['Vura', 'bilmirdiniz']),
    (58.40, 61.00, 'E', 'Hə, bəlkə o da sizə əsəbiləşib?', ['əsəbiləşib?']),
    (62.30, 65.88, 'P', 'Mən çox o momenti demədim.', []),
    (66.10, 69.04, 'E', 'Adı nədir? Qonşunuzun adı nədir?', ['adı']),
    (69.24, 69.96, 'P', 'Sara xanımdır.', ['Sara']),
    (70.12, 73.00, 'L', 'Sara xanım... Çox yaxın qonşudur, yoxsa uzaqdan-uzağa?', ['yaxın', 'uzaqdan-uzağa?']),
    (74.08, 75.32, 'P', 'Qonşudur, yaxın qonşudur.', ['yaxın']),
    (75.32, 77.76, 'E', 'Gözlə bir dəqiqə! Sara, iki kəlmə sözüm var.', ['Sara,']),
    (77.84, 81.70, 'E', 'Sara, səndən gözləməzdim. Heç səndən gözləməzdim.', ['gözləməzdim.']),
    (81.70, 82.92, 'E', 'Sənə ayıb olsun, bu bir.', ['ayıb']),
    (83.60, 88.70, 'E', 'İkincisi, görürsən uzaqdan Şəfəq xanım gəlir, sənə salam verir, burnunun ucundan cavab verirsən?', ['Şəfəq', 'burnunun', 'ucundan']),
    (91.30, 92.84, 'P', 'Qonşu kimi sənə salam vermişəm.', ['salam']),
    (92.90, 95.86, 'P', 'Nə olur ki, bizim üstümüz tozlu, torpaqlıdır.', ['tozlu,', 'torpaqlıdır.']),
    (96.02, 97.60, 'P', 'Geyimə baxıb salam alırlar.', ['Geyimə']),
    (97.74, 99.46, 'P', 'Geyim önəmlidir, öz yerində.', ['Geyim']),
    (99.52, 101.12, 'P', 'Amma həyətdəyəm də, mənim qapımın ağzıdır.', ['həyətdəyəm']),
    (101.08, 104.16, 'E', 'Bəlkə üstünüzü-başınızı unlu görüb, dəyirmançı zənn edib sizi?', ['unlu', 'dəyirmançı']),
    (105.40, 110.22, 'P', 'Görmədim ki, bir dəfə mənə tərəf olasan. Ancaq başqalarına tərəf oldu.', ['mənə', 'başqalarına']),
    (110.34, 112.96, 'E', 'Mən həmişə sizin yanınızdayam.', ['həmişə']),
    (113.26, 116.50, 'E', 'Tövbə! Qarpızın sezonu başlayandan ta bitənə qədər.', ['Qarpızın']),
    (118.32, 120.86, 'E', 'İnanın ki, həmişə sizin tərəfdəyəm, mən sizinlə razıyam.', ['tərəfdəyəm,']),
    (120.88, 125.88, 'E', 'Elə insanlar var, burnunun ucunda adama cavab verir.', ['burnunun', 'ucunda']),
    (126.92, 129.88, 'E', 'Salam vermək istəmirsən? Mən heç dünəndən vermək istəmirəm.', ['istəmirsən?']),
    (129.90, 133.72, 'E', 'Mən belə şeylərə bərk əsəbiləşənəm, ona görə çox şey demirəm.', ['bərk', 'əsəbiləşənəm,']),
    (134.10, 138.30, 'E', 'Və yaxud da ki, Şəfəq xanım, elə insanlar var ki...', ['Şəfəq']),
    (138.62, 143.00, 'M', 'Mən o Saranın nömrəsini məhv edirəm! Məsələn, burnunun ucundan salam verirsən sən?', ['məhv', 'burnunun', 'ucundan']),
    (143.12, 145.04, 'L', 'Məzahir dayı haqlı əsəbiləşdi.', ['haqlı']),
    (146.62, 147.86, 'P', 'Yaşa, Məzahir dayı!', ['Yaşa,']),
    (148.34, 150.16, 'L', 'Məzahir dayını bu gün əsəbiləşdirən birinci...', ['birinci...']),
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
    (138.40, 140.60, 'cena', 265, 1270, 380, -4, 'vineboom', 0.7, 'VƏ ONUN ADI... MƏZAHİR DAYI!'),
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
