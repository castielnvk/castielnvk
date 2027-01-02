import subprocess, numpy as np, json
FPS = 24; W, H = 1080, 1920; OFF = .08
GAPS = [(9.2, .5), (40.0, .9), (51.85, 1.3), (66.2, .8), (76.3, 1.0)]      # before "Bakı"; the wells fall silent; the wagon hits the sea; 18 hours; before the last line
DUR = 91.0
def V(t): return t + OFF + sum(g for a, g in GAPS if t > a)
TXT = """Deyirlər ki,|1942-ci ildə|!Hitlerin qarşısına|bir *tort qoydular.|Üstündə *Xəzər dənizi|və bir söz vardı...|*Bakı.|O, elə|həmin *dilimi|özünə götürdü.
|Səbəb *neft idi.|Sovet neftinin|təxminən *dörddə *üçü|Bakıdan çıxırdı.|Bakısız *tanklar dayanar,|*təyyarələr qalxa bilməzdi.
|Almanların planında|*tarix də yazılmışdı.|!25 !sentyabr.|Həmin günədək|Bakı alınmalı idi.|Avqustda|alman ordusu|artıq !Qafqazda idi.
|Bakıda quyuları|bağlamağa başladılar.|Düşmən çatsa,|!partlatmaq üçün.|Neftçilər|*764 quyunu|öz əlləri ilə|!susdurdular.
|Amma cəbhə|benzin gözləyirdi.|Dəmir yolu !kəsilmişdi,|gəmilər çatmırdı.|Onda *ağlasığmaz|bir iş gördülər.
|Yanacaq dolu vaqonları|kranla qaldırıb...|*dənizə saldılar.|Vaqonlar *batmadı.|Onları bir-birinə|bağladılar.|*35 *vaqonu bir gəmi|Xəzərin üstü ilə|çəkib apardı.
|Kişilərin çoxu|cəbhədə idi.|Neftdə *25 *mindən çox|*qadın işləyirdi.|Gündə *18 *saat.
|Sentyabrın 25-i gəldi.|*Bakı yerində idi.|Almanlar Azərbaycana|*heç *vaxt çatmadılar.|Hitlerə Bakıdan yalnız|!bir !dilim !tort qaldı.|Bakını xilas edən o qadınların adları isə|kadr xaricində qaldı."""
PAUSES = [tuple(map(float, l.split())) for l in open('pauses.txt')]
def build():
    m = []; R = json.load(open('words_raw.json')); join = {'can': 0}
    SP = {'xəzərdənizi': .5, 'neftiydi.': .62, 'qalxabilməzdi.': .4, 'alınmalıydı.': .75, 'qafqazdaydı.': .75, 'özəlləri': .3, 'yerindeydi.': .7}
    for w, a, b in R:
        w = w.strip()
        if m and (w[0] in '-.' or w in ('nən', 'sığmaz')): m[-1][1] = b; m[-1][2] += w
        elif w.startswith('özəll') or w in SP: h = a + (b - a) * SP.get(w, .3); m += [[a, h, w], [h, b, w]]
        else: m.append([a, b, w])
    for k in range(len(m) - 1, -1, -1):
        if m[k][2].startswith('4-3') or m[k][2].startswith('25.0'): a, b, w = m[k]; h = (a + b) / 2; m[k:k + 1] = [[a, h, w], [h, b, w]]
    C = [c.split() for c in TXT.replace('\n', '').split('|') if c.strip()]; toks = [t for c in C for t in c]
    assert len(m) == len(toks), (len(m), len(toks), [(x[2], y) for x, y in zip(m, toks)])
    T = [x[0] for x in m]
    for p, q in PAUSES:
        k = min(range(1, len(T)), key=lambda k: abs(T[k] - q) + (0 if toks[k - 1][-1] in '.,' else .45))
        if abs(T[k] - q) < .75: T[k] = q
    T[0] = 0; T = list(np.maximum.accumulate(T)); CH = []; CE = []; j = 0
    for c in C: CH.append([[t.lstrip('*!'), round(float(T[j + n]), 2), {'*': 1, '!': 2}.get(t[0], 0)] for n, t in enumerate(c)]); j += len(c)
    for k, c in enumerate(CH):
        nx = CH[k + 1][0][1] if k + 1 < len(CH) else 81.13; e = [p for p, q in PAUSES if c[-1][1] + .05 < p <= nx + .01]; CE.append(e[0] if e else nx)
    return CH, CE
CHUNKS, CHUNK_END = build()
def load_audio(path, sr=48000, ch=2):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return a.reshape(-1, ch).copy()
if __name__ == '__main__':
    for c, e in zip(CHUNKS, CHUNK_END): print(' '.join(f'{w}@{t}' for w, t, _ in c), '|', e)
