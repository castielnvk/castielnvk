import subprocess, numpy as np, json, re
FPS = 24; W, H = 1080, 1920; OFF = .08; GAPS = [(52.12, 1.45), (54.9, .75)]; DUR = 86.0       # silence opened around the cemetery
def V(t): return t + OFF + sum(g for a, g in GAPS if t > a)
TXT = """*Sumqayıtda|*zəhər udurdular.|Əvəzində onlara…|*süd verirdilər.|Bakıdan cəmi|*30 kilometr aralı.|*1949-cu ildə|bura *şəhər oldu.|Kəndlərdən|minlərlə gənc|axışıb gəldi.|Mənzil almaq|asan idi.|Fəhlə *həkimdən|çox qazanırdı.|Çoxları üçün|bura *cənnət idi.
|Şəhərin yanında|*30-dan çox zavod|tüstülənirdi.|*Alüminium.|*Xlor.|*Pestisidlər.|Hər il havaya|və suya *70 *min|*tondan çox|zərərli maddə qarışırdı.|Zavodlarla evlərin|arasında *12 *kilometr|məsafə olmalı idi.|Cəmi *1 *kilometr|qoydular.|Dənizdə|*20 *kilometrlik|*ölü *zona yarandı.
|*Xərçəng ölkə üzrə|orta göstəricidən|*50%-dək çox idi.|İnsanlara isə…|*həqiqəti demədilər.|Şəhərdə bir|qəbiristanlıq var.|Yerlilər ona|*körpə *qəbiristanlığı deyir.|*2007-ci ildə|Sumqayıt dünyanın|*ən *çirkli *10 yerinin|siyahısına düşdü.|Sonra|çox şey *dəyişdi.|Köhnə zavodların|çoxu artıq işləmir.
|Təkcə birindən|*100 *tona yaxın|*civə çıxarılıb.|Şəhər isə *yaşayır|və yenidən|*nəfəs alır.|Sumqayıtı zavodları ilə|tanıyırlar.|Onu *quranların|hekayəsi isə…|çox vaxt|kadr xaricində qalır."""
PAUSES = [tuple(map(float, l.split())) for l in open('pauses.txt')]
def build():
    m = []
    for a, b, w in json.load(open('words.json')):
        if m and (w[0] in '-%'): m[-1][1] = b; m[-1][2] += w
        else: m.append([a, b, w])
    C = [c.split() for c in TXT.replace('\n', '').split('|') if c.strip()]; toks = [t for c in C for t in c]
    # "zavodları ilə" is one spoken word
    i = toks.index('ilə'); m.insert(i, [m[i - 1][1] - .25, m[i - 1][1], 'ilə']); assert len(m) == len(toks), (len(m), len(toks), [(x[2], y) for x, y in zip(m, toks)][:200])
    T = [x[0] for x in m]
    for p, q in PAUSES[:-1]:
        k = min(range(1, len(T)), key=lambda k: abs(T[k] - q) + (0 if toks[k - 1][-1] in '.…' else .45))
        if abs(T[k] - q) < .75: T[k] = q
    for w, x in (('*Alüminium.', 25.44), ('*Xlor.', 26.37), ('*Pestisidlər.', 27.18), ('Hər', 28.34), ('il', 28.54)): T[toks.index(w)] = x
    T[0] = 0; T = list(np.maximum.accumulate(T)); CH = []; CE = []; j = 0
    for c in C: CH.append([[t.lstrip('*'), round(float(T[j + n]), 2), t[0] == '*'] for n, t in enumerate(c)]); j += len(c)
    for k, c in enumerate(CH):
        nx = CH[k + 1][0][1] if k + 1 < len(CH) else 78.74; e = [p for p, q in PAUSES if c[-1][1] + .05 < p <= nx + .01]; CE.append(e[0] if e else nx)
    return CH, CE
CHUNKS, CHUNK_END = build()
def load_audio(path, sr=48000, ch=2):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return a.reshape(-1, ch).copy()
if __name__ == '__main__':
    for c, e in zip(CHUNKS, CHUNK_END): print(' '.join(f'{w}@{t}' for w, t, _ in c), '|', e)
