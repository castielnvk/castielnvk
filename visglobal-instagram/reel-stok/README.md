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
./master.sh              # səs + video -> ../posts/01-tanitim-reels-stok.mp4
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

## Musiqi — Pixabay (Pixabay Content License: kommersiya istifadəsi pulsuz, müəllif göstərmək tələb olunmur)

Musiqi **Content ID qeydiyyatı olmayan** trekdən seçilib (Instagram-da müəllif hüququ şikayəti riski olmasın).
Musiqi montajı: video 3.0 s = trekin 26.69 s-dəki zərbəsi; 16.62 s-də 20 vuruş irəli (40.31 → 48.205 s)
keçilir ki, trekin öz sonluğu loqo kartının altında bitsin. Möhürlər ritmə düşür (3.395 / 4.185 / 4.974 s).

| audio/ faylı | Pixabay səhifəsi |
|---|---|
| music.mp3 | https://pixabay.com/music/future-bass-background-upbeat-version-4-happy-upbeat-599525/ (BombinSound) |

Səs effektləri: **Envato Elements** (müştərinin abunəsi ilə yüklənib, lisenziya Envato hesabında qeydiyyatdadır).
`audio/` qovluğu git-ə düşmür (lisenziya faylı ayrıca paylamağa icazə vermir); orijinal zip adları:

| audio/ faylı | Envato zip / fayl |
|---|---|
| stamp.wav | rubber-stamp → Rubber Stamp.wav |
| stamp2.wav | stamps-from-small-rubber-stamp → StampRubber_DIGIF5-73-04.wav (1.0 s-dəki zərbə) |
| shutter.wav | camera-shutter (5 variantlı) → Camera Shutter 2.wav |
| whoosh-in.wav | whoosh (7 variantlı) → Whoosh 01.wav |
| whoosh-fast.wav, whoosh-short.wav | whoosh (4 variantlı) → Whoosh 01.wav, Whoosh 04.wav |
| whoosh-big.wav | whoosh (3 variantlı) → Whoosh 2.wav |
| click.wav | ui-click → UI Click.wav |
| airplane.wav | airplane-flyby-low-altitude → AirplanePassingByOverhead01.wav |

Səsləri balanslamaq: `mix.py`-da hər effekt musiqiyə nisbətən dB ilə verilir (S(..., db)); son mastering `./master.sh`
(sabit gain -14 LUFS-a + limiter, effektlərin zərbəsini əzmir).

Alternativ (Content ID yoxdur): https://pixabay.com/music/corporate-corporate-corporate-music-651744/ (ViacheslavStarostin, korporativ).
