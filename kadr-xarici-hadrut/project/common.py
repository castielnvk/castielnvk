import subprocess, numpy as np, json
FPS = 24; W, H = 1080, 1920; OFF = .08
GAPS = [(26.7, 8.4), (48.05, 1.5), (73.85, 1.0), (85.95, 11.5), (116.65, .8)]      # telegram; silence; the horse; the son; before the last line
DUR = 147.4
def V(t): return t + OFF + sum(g for a, g in GAPS if t > a)
TXT = """*Hadrutda kimsə|gecələr *qəbirləri *açırdı|və ölülərin|*ürəyini *çıxarırdı.|Bu, *1930-cu ildə,|sovet dövründə olub.|Hadrutda insanlar|bir-birinin ardınca|*ölürdü.|Bütöv ailələr|*yox *olurdu.|Səbəb *taun idi,|yəni tarixin|ən qorxulu|xəstəliklərindən biri.
|Panika yaranmasın deyə,|teleqramlarda|taun sözünü yazmırdılar.|Əvəzinə *“filiz” yazırdılar.|Bakıdan Hadruta|*Lev *Zilber adlı|bir həkim göndərildi.|O, xəstələri|sağlamlardan ayırdı.|Amma xəstəlik|yenə də *yayılırdı.|Həkim səbəbini|başa düşmürdü.
|Onda qəbirləri|*yoxlamağa qərar verdilər.|Gecə məşəl yandırıb|bir neçə *qəbri *açdılar.|Gördülər ki,|bəzi ölülərin|*başı *kəsilib,|*ürəyi *də *yoxdur.|Əvvəlcə düşündülər ki,|bunu *xarici *casuslar edir.|Amma həqiqəti|yerli bir müəllim danışdı.
|Kənddə köhnə|bir *inanc var idi.|İnanırdılar ki,|ailədə hamı|ardıcıl ölürsə,|deməli, birinci ölən adam|əslində *sağdır|və qalanlarını da|*yanına *çəkir.|Bunu yoxlamaq üçün|qəbrin üstünə *at gətirib|qabağına yem qoyurdular.|At yemi yesəydi,|deməli, *ölü *sağdır.
|Onda qəbri açır,|ölünün *ürəyini çıxarır|və *ailəsinə *yedizdirirdilər.|Ailə elə bilirdi ki,|belə *xilas olacaq.|Əslində isə taunu|özlərinə *yoluxdururdular.|Zilber bunu biləndən sonra|bütün sakinləri|evlərindən çıxarıb|*çadırlara köçürdü.|Evləri dərmanladılar.
|İki həftədən sonra|taun *dayandı.|Həkim Bakıya|*qəhrəman kimi qayıtdı.|Amma *30-cu illər idi.|Sovet xüsusi xidməti|onu *həbs *etdi.|Dedilər ki, guya|Bakını taunla|*yoluxdurmaq istəyir.|Dörd aydan sonra|buraxdılar.
|Zilber bu hekayəni|yalnız ömrünün sonunda|yazdı.|Hadrutda neçə nəfərin|*öldüyü isə|bu günə qədər|dəqiq *bilinmir.|Onların hekayəsi|kadr xaricində qaldı."""
PAUSES = [tuple(map(float, l.split())) for l in open('pauses.txt')]
def build():
    m = []
    for a, b, w in json.load(open('words.json')):
        if m and w[0] in '-%': m[-1][1] = b; m[-1][2] += w
        elif w in ('bugünə', 'illəridi.'): h = a + (b - a) * .55; m += [[a, h, w], [h, b, w]]       # one spoken word, two written
        else: m.append([a, b, w])
    C = [c.split() for c in TXT.replace('\n', '').split('|') if c.strip()]; toks = [t for c in C for t in c]
    assert len(m) == len(toks), (len(m), len(toks), [(x[2], y) for x, y in zip(m, toks)])
    T = [x[0] for x in m]
    for p, q in PAUSES:
        k = min(range(1, len(T)), key=lambda k: abs(T[k] - q) + (0 if toks[k - 1][-1] in '.,' else .45))
        if abs(T[k] - q) < .75: T[k] = q
    T[0] = 0; T = list(np.maximum.accumulate(T)); CH = []; CE = []; j = 0
    for c in C: CH.append([[t.lstrip('*').replace('“*', '“'), round(float(T[j + n]), 2), t[0] == '*'] for n, t in enumerate(c)]); j += len(c)
    for k, c in enumerate(CH):
        nx = CH[k + 1][0][1] if k + 1 < len(CH) else 120.35; e = [p for p, q in PAUSES if c[-1][1] + .05 < p <= nx + .01]; CE.append(e[0] if e else nx)
    return CH, CE
CHUNKS, CHUNK_END = build()
def load_audio(path, sr=48000, ch=2):
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return a.reshape(-1, ch).copy()
if __name__ == '__main__':
    for c, e in zip(CHUNKS, CHUNK_END): print(' '.join(f'{w}@{t}' for w, t, _ in c), '|', e)
