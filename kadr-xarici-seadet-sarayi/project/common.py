import subprocess, numpy as np, json
FPS = 24; W, H = 1080, 1920; OFF = .08
GAPS = [(7.2, 1.1), (37.2, .5), (42.3, .9), (62.5, .7), (65.2, 3.0), (81.1, .9)]      # after: shot himself; took lives; fell; fired; turned the gun; before the last line
DUR = 97.4
def V(t): return t + OFF + sum(g for a, g in GAPS if t > a)
TXT = """Bakının *Səadət *sarayında|insanlar *evlənir.|Amma bu sarayın sahibi|elə burada|!özünü !güllələyib.|Onun adı|*Murtuza *Muxtarov idi.|Kasıb ailədə doğulmuşdu,|uşaq vaxtı|araba ilə yük daşıyırdı.|Sonra *neft qazmaq üçün|öz dəzgahını yaratdı|və Bakının *ən *varlı|adamlarından biri oldu.
|Deyirlər ki,|bir dəfə Avropada|həyat yoldaşı *Liza|gözəl bir saraya baxıb dedi:|“Burada yaşayanlar|yəqin çox *xoşbəxtdir.”|Murtuza heç nə demədi.|Bakıya qayıtdı|və Liza üçün|*belə *bir *saray tikdirdi.|Cəmi *bir *ilə.
|Amma saray hələ tikiləndə|!can !aldı.|Onu tikən|İmran Qasımov|damdakı *cəngavər heykəlini|düzəldəndə|!yıxılıb !öldü.|Bir həftə sonra|onun həyat yoldaşı da|dərdə dözməyib|həyatına son qoydu.
|Murtuza ilə Liza|bu sarayda|*səkkiz *il yaşadı.|*1920-ci ilin aprelində|!Qızıl !Ordu|Bakıya girdi.|Silahlı əsgərlər|saraya soxuldu.|Deyilənə görə,|!atla, düz pilləkənlərlə|yuxarı qalxdılar.|Murtuza onlara|!atəş !açdı.|Sonra silahı|!özünə çevirdi.
|Lizanı isə|öz sarayının|!zirzəmisində yaşamağa|məcbur etdilər.|Sonra o,|Türkiyəyə qaçdı.|İllər keçdi,|bu ev *nikah *sarayı oldu.|Bu gün gəlinlər|*həmin *pilləkənlərlə qalxır.|Çoxu isə bu evdə|nə baş verdiyini|!bilmir.|Murtuza ilə Lizanın hekayəsi|kadr xaricində qaldı."""
PAUSES = [tuple(map(float, l.split())) for l in open('pauses.txt')]
def build():
    m = []; R = json.load(open('words_raw.json')); join = {'can': 0}
    for w, a, b in R:
        w = w.strip()
        if m and (w[0] in '-%' or w in ('nı', 'nın')): m[-1][1] = b; m[-1][2] += w
        elif w == 'də' and m[-1][2] == 'düzəldən': m[-1][1] = b; m[-1][2] += w
        elif w == 'nə' and m[-1][2] == 'Dəylə': m[-1][1] = b; m[-1][2] += w
        elif w.startswith('bəxti') and m[-1][2] == 'hoş': m[-1][1] = b; m[-1][2] += w
        elif w in ('canaldı.', 'yoldaşıda', 'arabayla'): h = a + (b - a) * (.38 if w[0] == 'c' else .75); m += [[a, h, w], [h, b, w]]
        else: m.append([a, b, w])
    C = [c.split() for c in TXT.replace('\n', '').split('|') if c.strip()]; toks = [t for c in C for t in c]
    assert len(m) == len(toks), (len(m), len(toks), [(x[2], y) for x, y in zip(m, toks)])
    T = [x[0] for x in m]
    for p, q in PAUSES:
        k = min(range(1, len(T)), key=lambda k: abs(T[k] - q) + (0 if toks[k - 1][-1] in '.,' else .45))
        if abs(T[k] - q) < .75: T[k] = q
    T[0] = 0; T = list(np.maximum.accumulate(T)); CH = []; CE = []; j = 0
    for c in C: CH.append([[t.lstrip('*!'), round(float(T[j + n]), 2), {'*': 1, '!': 2}.get(t[0], 0)] for n, t in enumerate(c)]); j += len(c)
    for k, c in enumerate(CH):
        nx = CH[k + 1][0][1] if k + 1 < len(CH) else 85.0; e = [p for p, q in PAUSES if c[-1][1] + .05 < p <= nx + .01]; CE.append(e[0] if e else nx)
    return CH, CE
CHUNKS, CHUNK_END = build()
def load_audio(path, sr=48000, ch=2):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return a.reshape(-1, ch).copy()
if __name__ == '__main__':
    for c, e in zip(CHUNKS, CHUNK_END): print(' '.join(f'{w}@{t}' for w, t, _ in c), '|', e)
