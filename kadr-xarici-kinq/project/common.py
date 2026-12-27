import subprocess, numpy as np
FPS = 24; W, H = 1080, 1920
OFF = 0.10
DUR = 94.5
def _c(s):
    out = []
    for tok in s.split():
        w, t = tok.rsplit('@', 1); out.append([w.lstrip('*'), float(t), w.startswith('*')])
    return out
CHUNKS = [_c(x) for x in [
 "Bakıda@0.0 bir@0.42 ailə@0.76 evində@1.26", "*şir@1.62 saxlayırdı.@1.88",
 "Şir@3.22 *öldürüldükdən@3.45 sonra@4.1 isə@4.38", "onun@4.78 yerinə@5.04 *başqasını@5.46 gətirdilər.@6.0",
 "Bu@7.29 qərar@7.42 illər@7.66 sonra@8.24", "ailənin@8.5 *faciəsinə@9.1 çevrildi.@9.86",
 "Hər@11.12 şey@11.3 *Bakı@11.5 *zooparkında@12.04 başladı.@12.68",
 "*Berberovlar@13.82 ailəsi@14.38", "anasının@14.82 imtina@15.52 etdiyi@16.04", "xəstə@16.54 *şir@16.96 *balasını@17.22", "evə@17.64 gətirdi@17.9",
 "və@18.34 ona@18.84 *Kinq@18.96 adını@19.6 verdi.@19.98",
 "Ön@21.08 ayaqları@21.25 işləməyən@21.58 *Kinq@22.26", "müalicədən@22.62 sonra@23.32", "*yeriməyə@23.62 başladı.@24.18",
 "Zamanla@25.38 ailənin@25.76 bir@26.32", "*üzvünə@26.62 çevrildi.@27.04", "Uşaqlarla@28.12 *oynayır,@28.6",
 "onlarla@29.36 eyni@29.96 *süfrədə@30.34", "yemək@30.74 yeyir,@31.12", "hətta@31.85 *Bakı@32.06 *küçələrində@32.56", "gəzintiyə@33.16 çıxırdı.@33.74",
 "Maraqlıdır@34.7 ki,@35.5 evdəki@35.78", "*balaca@36.28 *it@36.74 üstünə@37.02 hürəndə@37.44", "Kinq@37.92 *stolun@38.44 *altına@38.98", "girib@39.32 gizlənirdi.@39.64",
 "Tezliklə@40.91 Berberovlar@41.4", "bütün@42.14 *Sovet@42.44 *İttifaqında@42.94", "*məşhurlaşdılar.@43.64",
 "Kinq@45.05 isə@45.22 *filmlərə@45.56", "çəkilməyə@46.16 başladı.@46.64",
 "*1973-cü@47.79 ildə@49.1", "çəkilişlər@49.52 zamanı@50.18", "baş@50.62 verən@50.78 hadisə@51.16", "nəticəsində@51.56 *Kinq@52.48 *öldürüldü.@52.96",
 "Ailə@55.72 bir@56.14 müddət@56.36 sonra@56.78", "evə@57.0 *başqa@57.56 *bir@57.98 *şir@58.08 gətirdi.@58.36",
 "Ona@59.37 da@59.5 *Kinq@59.64 adını@59.96 verdilər.@60.4", "*İkinci@61.52 *Kinqin@61.84 xasiyyəti@62.32 isə@62.92", "tamam@64.0 *fərqli@64.25 idi.@64.86",
 "*1980-ci@65.86 il,@67.1", "*noyabrın@67.71 *24-də@68.1", "şir@69.04 ailə@69.54 üzvlərinə@70.02", "*hücum@70.56 etdi.@70.8",
 "On@71.8 dörd@71.9 yaşlı@72.1 *Roman@72.5", "həyatını@72.76 itirdi.@73.44", "Anası@74.38 *Nina@74.62 isə@74.92", "ağır@75.36 yaralandı.@75.86",
 "İllərlə@77.05 *televiziya@77.48 ekranlarında@78.02", "Berberovlar@78.76 ailəsinin@79.58", "şirlə@80.06 keçirdiyi@80.64", "*xoşbəxt@81.2 *anlar@81.8", "nümayiş@82.24 olunurdu.@82.68",
 "Bu@83.73 görüntülərin@83.86 arxasında@84.38", "yaşanan@84.88 *faciə@85.38 isə…@85.94",
 "kadr@86.97 xaricində@87.26 qaldı.@87.82"]]
SKIP_SUBS = set()
PAUSES = [(2.67,3.22),(6.7,7.29),(10.45,11.12),(13.33,13.82),(20.46,21.08),(24.85,25.38),(27.69,28.12),(31.6,31.85),(34.28,34.7),(40.4,40.91),(44.68,45.05),(47.25,47.79),(53.82,55.72),(58.94,59.37),(61.02,61.52),(63.48,64.0),(65.3,65.86),(67.42,67.71),(71.29,71.8),(73.97,74.38),(76.54,77.05),(83.29,83.73),(86.45,86.97),(88.26,88.68)]
CHUNK_END = []
for i, ch in enumerate(CHUNKS):
    nxt = CHUNKS[i + 1][0][1] if i + 1 < len(CHUNKS) else 88.26
    e = nxt
    for a, b in PAUSES:
        if ch[-1][1] < a < nxt + .01: e = a; break
    CHUNK_END.append(round(e, 2))
def load_audio(path, sr=48000, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    return a.reshape(-1, ch).copy() if ch > 1 else a.copy()
