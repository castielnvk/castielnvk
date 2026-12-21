# Tanıtım Reels — stok videolu versiya

Nəticə: `../posts/01-tanitim-reels-stok.mp4` (1080×1920, 30 fps, 22 s, H.264 + AAC, ≈ -14 LUFS),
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
python3 mix.py            # mix.wav: musiqi + səs effektləri (audio/ qovluğu, aşağıdakı siyahı)
node render.js --stills   # yoxlama kadrları
node render.js            # video-silent.mp4
ffmpeg -i video-silent.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.82:level=false" -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart \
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
Şrift: Inter (SIL OFL).

## Musiqi və səs effektləri — Pixabay (Pixabay Content License: kommersiya istifadəsi pulsuz, müəllif göstərmək tələb olunmur)

Musiqi **Content ID qeydiyyatı olmayan** trekdən seçilib (Instagram-da müəllif hüququ şikayəti riski olmasın).
Musiqi montajı: video 3.0 s = trekin 26.69 s-dəki zərbəsi; 16.62 s-də 20 vuruş irəli (40.31 → 48.205 s)
keçilir ki, trekin öz sonluğu loqo kartının altında bitsin. Möhürlər ritmə düşür (3.395 / 4.185 / 4.974 s).

| audio/ faylı | Pixabay səhifəsi |
|---|---|
| music.mp3 | https://pixabay.com/music/future-bass-background-upbeat-version-4-happy-upbeat-599525/ (BombinSound) |
| stamp.mp3 | https://pixabay.com/sound-effects/film-special-effects-traditional-stamp-44189/ |
| shutter.mp3 | https://pixabay.com/sound-effects/technology-camera-shutter-6305/ |
| swoosh-air.mp3 | https://pixabay.com/sound-effects/film-special-effects-air-swoosh-352049/ |
| swoosh-fast.mp3 | https://pixabay.com/sound-effects/film-special-effects-fast-swoosh-383967/ |
| whoosh-simple.mp3 | https://pixabay.com/sound-effects/film-special-effects-simple-whoosh-382724/ |
| whoosh-cinematic.mp3 | https://pixabay.com/sound-effects/film-special-effects-whoosh-cinematic-376875/ |
| click.mp3 | https://pixabay.com/sound-effects/film-special-effects-pop-click-312649/ |
| airplane.mp3 | https://pixabay.com/sound-effects/city-airplane-fly-by-26222/ |

Alternativ (Content ID yoxdur): https://pixabay.com/music/corporate-corporate-corporate-music-651744/ (ViacheslavStarostin, korporativ).
