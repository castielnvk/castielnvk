# Kadr Xarici — documentary Reels archive

Style and workflow rules: `CLAUDE.md` (this folder). Reusable pipeline: `template/`.
The episode folders sit at the repository root and are kept exactly as delivered.

| # | Episode | Folder | Final video | Length | Status |
|---|---|---|---|---|---|
| 1 | BUM / Tağıyev pasajı — the forgotten 1907 cinema | `../kadr-xarici-bum/` | `BUM_Kadr_Xarici_9x16.mp4` | 85.0 s | Delivered. "Sİ ilə canlandırma" label removed on request. Thumbnail added afterwards. No other feedback. |
| 2 | Bakının yoxa çıxan tramvayları (1924–2004) | `../kadr-xarici-tramvay/` | `Tramvay_Kadr_Xarici_v2_9x16.mp4` | 101.3 s | v1 (102.5 s, quiet opening) → user asked for "more engaging" → v2 with the question hook, split screen, 117 → 0 counter, punch-ins, mid-hook and 70 px subtitles. v2 awaits feedback; v1 survives only in git history. |
| 3 | «Fantaziya» hamamı — abandoned bathhouse | `../kadr-xarici-fantaziya/` | `Fantaziya_Kadr_Xarici_9x16.mp4` | 92.2 s | Delivered, awaits feedback. No past-scene clips were supplied; the past is evoked by grade and sound only. |
| 4 | Şamaxı zəlzələsi, 1902 — no voice-over, text as narrator | `../kadr-xarici-samaxi-1902/` | `Samaxi_1902_Kadr_Xarici_v2_9x16.mp4` | 57.4 s (was 50 s; extended so the song is not cut) | Ending: epic closing text then logo (user's latest correction). v1 music "Dark Walk" rejected ("Mahnı uyğun deyil"); user wanted "çox intense dark" and supplied their own track (TikTok, @the_phonkface, licence unverified) → v2. Awaits feedback. |
| 5 | Berberovlar və şir Kinq | `../kadr-xarici-kinq/` | `Kinq_Kadr_Xarici_9x16.mp4` | 94.5 s | Delivered, awaits feedback. Newest pipeline (eerie grade, no grain, parallel render): start new episodes from its `project/`. |
| 6 | Neft Daşları: Bu şəhərin altında nə yatır? | `../kadr-xarici-neft-daslari/` | `Neft_Daslari_Kadr_Xarici_9x16.mp4` | 95.5 s | Delivered 1 Jan 2027, awaits feedback. Newest pipeline: real satellite flight opener, original score timed to measured pauses. Start new episodes from its `project/`. |
| 7 | Sumqayıt: Fəhlələrə niyə süd verirdilər? | `../kadr-xarici-sumqayit/` | `Sumqayit_Kadr_Xarici_9x16.mp4` | 86 s | Delivered 1 Jan 2027, awaits feedback. Archive-footage pipeline: panel layout for 360p sources, scale line on satellite picture, `GAPS` for silences. |
| 8 | Hadrut, 1930: Qəbirləri kim açırdı? | `../kadr-xarici-hadrut/` | `Hadrut_Kadr_Xarici_9x16.mp4` | 147.4 s | Delivered, awaits feedback. Torch-light look, red accent, real telegram text and the real voice of Zilber's son |
| 9 | Səadət sarayı: Burada nə baş verib? | `../kadr-xarici-seadet-sarayi/` | `Seadet_Sarayi_Kadr_Xarici_9x16.mp4` | 97.4 s | Delivered, awaits feedback. Almost all moving real footage; warm gold turning cold and red in 1920; the 1920 riders ghosted over today's hall |
| 10 | Hitler Bakını niyə istəyirdi? | `../kadr-xarici-hitler-baki/` | `Hitler_Baki_Kadr_Xarici_9x16.mp4` | 91 s | Delivered, awaits feedback. Colourised archive plus 4 phone-style AI clips; `scan.py` finds stray source cuts before rendering. Newest pipeline: start here |

Each episode folder contains the MP4, thumbnail, SRT, `CREDITS.md` (music, SFX, licences, timeline),
`project/` (`render.py`, `common.py`, `mix.py`, `thumb.py`, voice-over MP3) and `stems/`.
Source clips and downloaded music and SFX are **not** stored; they are listed in `CREDITS.md` and
must be uploaded or downloaded again to re-render.

## `template/`

| File | Purpose |
|---|---|
| `render.py` | Frame renderer (OpenCV + PIL → ffmpeg). Copied from Fantaziya, the most complete version: warm/cold `k` grade with bloom, bloom/dissolve/cut transitions, split screen, titles, word-highlight subtitles, photo-slide ending, logo watermark and end card. Edit `SHOTS`, `SPLIT_*`, `END_*` and `TITLES` per episode. |
| `common.py` | Subtitle data: `CHUNKS`, `PAUSES`, `SKIP_SUBS`, `OFF`, `DUR`. Replace per episode. |
| `mix.py` | Voice chain, music bed with side-chain ducking, SFX placement helpers (`place`, `seg`, `lp`, `hp`, `thump`). Replace the cue list per episode. |
| `thumb.py` | Past/present thumbnail with the hook title. |
| `tools/` | `setup.sh`, `contact_sheets.sh`, `transcribe.py`, `pauses.py`, `stills.py`, `srt.py`, `finalize.sh`. |
| `brand/kadr_xarici_logo.png` | The user's original logo upload (960×960 white on transparent), unaltered. |

For the BUM-style sepia/silver grades (`sepia`, `sepia_soft`, `silver`, `soviet`, `ninety`, `today`,
light leaks, projector flicker, km counter, route line), see `../kadr-xarici-bum/project/render.py`
and `../kadr-xarici-tramvay/project/render.py`; their `grade()` function contains every preset.

## Special: Azərbaycan kosmosdan (1 Jan 2027)
`../kadr-xarici-kosmosdan/`: 51.5 s New Year film from real satellite imagery (38 years of Baku, 8 places then/now, Karabakh night lights 2019/2026, the Caspian retreating). Text only, original score. Delivered, not yet reviewed.

## Topics already published (YouTube @kadrxarici Shorts, checked 1 Jan 2027)
Check this list, and re-run `yt-dlp --flat-playlist --print "%(id)s | %(title)s" https://www.youtube.com/@kadrxarici/shorts`, BEFORE suggesting a topic. Instagram and TikTok lists were not readable, so they may hold more.

- on96PpmRyco | Azərbaycan kosmosdan: 38 ildə nə dəyişdi? | Yeni iliniz mübarək, 2027!
- 5VxwmJyi8CQ | Bakıda evində şir saxlayan ailənin DƏHŞƏTLİ SONU!
- JOiv-5nLoxM | 1902-ci ildə Şamaxını dağıdan zəlzələ | Real arxiv görüntüləri
- u6IYQ2gfFi4 | Bakının tərk edilmiş “Fantaziya” hamamı
- Ev4yrTev3cA | Bakının tramvayları niyə yoxa çıxdı?
- MJ6nZbafNgk | BUM binasında bir vaxtlar kinoteatr olub?
- fMjoGCWKRcM | 100 İldən Çox Fəaliyyət Göstərmiş 1 Saylı Təcridxana: Bayıl Türməsi
- yUit2cHJZk0 | Zülmət Qaranlığa Təslim Olan Mühəndislik Abidələri: Ovdanlar
- MKnix1HAOyk | Tərk Edilmiş Qızıl Qum Sanatoriyası
- 1g1_iSJnFtE | Tərk Edilmiş Gindes Sanatoriyası
- 68r7l83KC0Y | 20 İl Əvvəl Bağlanan Hamam: Məşhur "Банный двор”
- 6sU38CFtyxQ | Tərk Edilmiş Tibb Ocağı: 27 Saylı Poliklinika
- dkZ-SZjoLAs | Bakı Makaron Fabriki
- JvidBiG07Xk | Şəhərin Səssiz Sakinləri: Bakı Küçələrinin Unudulmuş Canları
- 39JRbqmrVqg | Bakının Xəritədən Silinən Ən Məşhur Binası: Qarabağ Mehmanxanası
- gmSWGNLwUXo | 30 İllik Sığınacaq: Tərk Edilmiş "Gənclik" Sanatoriyası
- gsLB3Mm14cM | Nargin Adasının Qaranlıq Tarixi
- gZ9kKeUGdNs | Xəzərin Atlantidası: Bakının Gizli Sualtı Qalası
- L0Q97uLb4vM | Saxta Diplomlar və Orqan Alveri: ABU Niyə Bağlandı?
- JHoaGas27RE | Dağüstü Parkın Altındakı Gizli Qəbiristanlıq
- 05ym4lk1mfc | Qəbələdə Dünyanı İzləyən Nəhəng Tərk Edilmiş Radar (Qəbələ RLS)
- XuddQ5qdeDk | Gizlədilən Tarix: 1918-ci il 31 Mart Soyqırımı
- pE6vtFNcpdM | Naxçıvandakı Mistik Dağların Altında Nə Var?
- iSx3zViefPs | İçərişəhərin Altındakı Gizli Tunellər
- OjA2TLLdJEQ | Azərbaycanın altındakı qotik şəhər
