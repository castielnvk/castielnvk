# Tanıtım Reels — stok videolu versiya

Nəticə: `../posts/01-tanitim-reels-stok.mp4` (1080×1920, 30 fps, 22 s, H.264 + AAC, ≈ -16 LUFS),
örtük `../posts/01-tanitim-reels-stok-cover.png`, mətn `../posts/01-tanitim-reels-stok-metn.txt`.

| Vaxt | Kadr | Yazı |
|---|---|---|
| 0–3 s | təyyarə pəncərəsi | "Xaricə getməyi planlayırsınız?" |
| 3–6 s | qlobus + çamadan | "Hansı viza?" + SƏYAHƏT / TƏHSİL / BİZNES möhürləri |
| 6–10.5 s | Nyu-York, London, Paris | ABŞ / UK / Şengen + "viza dəstəyi", bayraq çipləri |
| 10.5–14 s | sənədlər | "Nə edirik?" 4 xidmət |
| 14–16 s | təyyarə körpüsü | "Sənədlər bizdən, səyahət sizdən!" |
| 16–22 s | qalxış → brend kartı | təyyarə V loqosunu çəkir, CTA, @visglobal.azerbaijan, ünvan |

## Yenidən qurmaq

```
# clips/ qovluğuna aşağıdakı faylları yükləyin (adlar: window, globe, ny, london, paris, docs, walk, wing .mp4)
python3 music.py          # music.wav (sintez, üçüncü tərəf audio yoxdur)
node render.js --stills   # yoxlama kadrları
node render.js            # video-silent.mp4
ffmpeg -i video-silent.mp4 -i music.wav -map 0:v -map 1:a -c:v copy \
  -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart \
  ../posts/01-tanitim-reels-stok.mp4
```

Montaj (klip, başlanğıc, uzunluq) `edl.json`-dadır.

## Stok videolar — Pexels (pulsuz kommersiya istifadəsi, müəllif göstərmək tələb olunmur)

| Fayl | Pexels | Yüklənən fayl |
|---|---|---|
| window | https://www.pexels.com/video/18749262/ | 18749262-hd_1080_1920_60fps.mp4 |
| globe | https://www.pexels.com/video/7009541/ | 7009541-uhd_1440_2560_25fps.mp4 |
| ny | https://www.pexels.com/video/29989204/ | 12867976_1080_1920_30fps.mp4 |
| london | https://www.pexels.com/video/29808462/ | 12805762_1080_1920_60fps.mp4 |
| paris | https://www.pexels.com/video/31513525/ | 13434558_1080_1920_30fps.mp4 |
| docs | https://www.pexels.com/video/7247862/ | 7247862-hd_1080_1920_30fps.mp4 |
| walk | https://www.pexels.com/video/8044819/ | 8044819-hd_1080_1920_25fps.mp4 |
| wing | https://www.pexels.com/video/14633961/ | 14633961-hd_1080_1920_30fps.mp4 (faktiki 720×1280) |

Lisenziya: https://www.pexels.com/license/ — videoları olduğu kimi satmaq və ya şəxsləri
məhsulu təsdiqləyən kimi göstərmək olmaz; reklam montajında istifadə sərbəstdir.
Musiqi və səs effektləri `music.py` ilə sıfırdan sintez olunub. Şrift: Inter (SIL OFL).
