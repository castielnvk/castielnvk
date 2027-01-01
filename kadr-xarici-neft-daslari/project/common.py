import subprocess, numpy as np, json
FPS = 24; W, H = 1080, 1920; OFF = .10; GAP_AT, GAP = 56.25, 1.6; DUR = 95.5     # 1.6 s of silence is opened after the platform falls
def V(t): return t + OFF + (GAP if t > GAP_AT else 0)
# token~n = n spoken words, * = gold, | = subtitle break, number in [] = onset of the sentence (from measured pauses)
TXT = """[0.02]Xəzərin ortasında|bir *şəhər var. [3.37]Altında isə… [4.99]*batırılmış *gəmilər yatır.
[7.30]*1949-cu~5 *il. [9.71]Neftçilər açıq dənizə|köhnə bir *gəmi gətirir. [13.03]Və onu… [13.98]*qəsdən *batırırlar. [15.62]Sonra daha *altısını.
[17.87]Onların arasında|*Zoroastr da var idi. [20.72]Dünyanın *ilk *neft *tankeri|sayılan gəmi.
[23.99]İlk quyunu|*Mixail *Kaveroçkinin|briqadası qazırdı. [27.71]*7~1 *noyabrda|dənizin dibindən|*neft fontan vurdu.
[31.74]Və dənizin üstündə|*şəhər böyüdü. [34.66]Dirəklər üstündə *yollar. [36.69]Doqquzmərtəbəli *bina. [38.39]Çörək *zavodu. [39.59]Hətta *park.
[41.35]Amma dəniz [42.58]öz *haqqını istədi.
[44.27]*1957-ci~5 *il. [46.59]20~1 noyabrdan|21-nə~2 keçən *gecə. [49.58]Külək saniyədə|*44~2 *metr. [52.11]Dalğalar *13~2 *metr. [54.18]Dəniz özülü|tab gətirmədi.
[56.50]*21~2 *neftçi|sulara qərq oldu. [59.45]Onların arasında|*Mixail *Kaveroçkin|də var idi. [62.98]Burada *ilk *nefti|tapan adam.
[65.52]İllər keçdi. [66.88]Dəniz bəzi yolları|geri aldı. [69.27]Amma şəhər|hələ də *yaşayır, [71.62]hələ də *işləyir.
[73.20]Orada həlak olanların|*abidəsi var. [76.05]Hər il *21~2 *noyabrda|dənizə *21~2 *gül *dəstəsi|buraxılır.
[81.17]*Neft *Daşlarını|hamı tanıyır. [83.77]Onu quranların|*hekayəsi isə… [86.18]çox vaxt|kadr xaricində qalır."""
PAUSES = [tuple(map(float, l.split())) for l in open('pauses.txt')]
WJ = json.load(open('words.json')) if __import__('os').path.exists('words.json') else None
import re
def build():
    S = re.findall(r'\[([\d.]+)\]([^\[]+)', TXT.replace('\n', ' ')); out = []; starts = [float(a) for a, _ in S] + [88.45]; rep = []
    for k, (a, body) in enumerate(S):
        a = float(a); end = next((p for p, q in PAUSES if p > a + .3 and abs(q - starts[k + 1]) < .25), 88.45)
        chunks = [c.split() for c in body.strip().split('|')]; toks = [t for c in chunks for t in c]; n = [int(t.split('~')[1]) if '~' in t else 1 for t in toks]
        ws = [w for w in (WJ or []) if a - .5 <= (w[0] + w[1]) / 2 <= end + .15]; ln = [max(len(t.split('~')[0].strip('*')), 3) * (1 if '~' not in t else 1.6 * m) for t, m in zip(toks, n)]
        mg = []
        for w in ws:
            if mg and (w[2].startswith('-') or (mg[-1][2] == '9' and w[2].startswith('mərt'))): mg[-1] = [mg[-1][0], w[1], mg[-1][2] + w[2]]
            else: mg.append(list(w))
        mg = [w for w in mg if not (w[2] == 'öz' and a < 42)]
        if len(mg) == len(toks): T = [w[0] for w in mg]
        elif len(ws) == sum(n): i = 0; T = []; [(T.append(ws[sum(n[:j])][0])) for j in range(len(n))]; ok = True
        else: c = np.cumsum([0] + ln); T = [a + (end - a) * x / c[-1] for x in c[:-1]]; ok = False; rep.append((a, sum(n), [w[2] for w in ws]))
        T[0] = a; T = list(np.maximum.accumulate(T)); j = 0
        for ci, c in enumerate(chunks):
            o = []
            for t in c: o.append([t.split('~')[0].lstrip('*'), round(T[j], 2), t.startswith('*')]); j += 1
            out.append((o, end if ci == len(chunks) - 1 else None))
    CH = [o for o, _ in out]; CE = [e if e else CH[i + 1][0][1] for i, (_, e) in enumerate(out)]; return CH, CE, rep
CHUNKS, CHUNK_END, REP = build()
def W_(word, nth=0): return V([w[1] for c in CHUNKS for w in c if w[0].startswith(word)][nth])
def load_audio(path, sr=48000, ch=2):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return a.reshape(-1, ch).copy()
if __name__ == '__main__':
    for c, e in zip(CHUNKS, CHUNK_END): print(' '.join(f'{w}@{t}' for w, t, _ in c), '|', e)
    print('fallback:', REP)
