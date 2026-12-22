# «İlk dəfə "Araz"da dinlə» — premyera Reels şablonu (v5 — motion design, Araz teal)

Araz Radio 103.3 FM-in eksklüziv mahnı premyeraları üçün 9:16 Reel şablonu.

## Qəti qaydalar (istifadəçinin sözləri ilə)

- **Mətnlər yalnız orijinal promodakı kimidir, heç nə əlavə edilmir və dəyişdirilmir:**
  `TARİX` (məs. 2 NOYABR) · `11:00 – 12:00` · `İLK DƏFƏ` · `“ARAZ”DA` · `DİNLƏ` + Araz loqosu
  aşağıda ortada. Müğənni adı, mahnı adı, «təqdim edir», «premyera» kimi öz mətnlərini YAZMA.
- Saat və yazılar hər dəfə eynidir; yalnız tarix dəyişir.
- Video **18 saniyə**dir (səs yazısının ilk 18 s-i, sonda 0.5 s fade).
- Hər AI videodan **fərqli kəsitlər** istifadə olunur, kəsimlər mahnının ritminə düşür.
- v2 (zərif qızılı serif, ad kartları, «təqdim edir») bəyənilmədi — qaytarma.

## İstifadəçi hər dəfə göndərir

1. Səs yazısı (MP3) — müğənni özünü təqdim edir, sonra mahnı başlayır.
2. Grok AI videoları (adətən 3 ədəd, 816×1104, 15 s).
3. Tarix.

## Diza## Dizayn (v5) — motion design, Araz rəngi

- Rədd edilənlər: v2 (qızılı serif, uydurma mətnlər), v3 (Big Shoulders, «cringy»), v4 (orijinalın
  diaqonal qutusunun kopyası, «motion design 0»).
- **Rəng:** Araz Radio teal **#095d6a** (+ onun açıq/tünd çalarları; parlaq aksent #3FC1CF). Narıncı yoxdur.
- **Şrift:** Montserrat 900/800/600, ağ.
- **Lockup:** «kino çərçivəsi» (`lockupStyle: "frame"`) — videonun ətrafında öz-özünə çəkilən teal
  çərçivə + yazıların solunda teal xətt. Orijinalın diaqonal qutusu istifadə olunmur.
  Alternativlər şablonda var: `glass` (şüşə kart), `chips` (pill + xətt), `slash` (köhnə).
- **Hərəkət xoreoqrafiyası** (anchors-a bağlı, hər epizodda eyni):
  1. açılış: üç qatlı teal slash pərdə; böyük yazı zolaqları müğənninin **arxasında** axır (dərinlik maskası);
  2. «və biz … qrupu» anında ekran 3 diaqonal hissəyə bölünür, hər birində bir üzv (split);
  3. kinetik sözlər bitlərlə: İLK DƏFƏ (teal blok) → “ARAZ”DA (echo) → DİNLƏ (parlaq teal);
  4. sözlər uçub lockup-a düzülür (FLIP), tarix hərf-hərf, saat rəqəmləri sayğac kimi fırlanır;
  5. mahnının girişində teal pərdə + zərbə; insanların arxasında nəhəng yazı zolaqları;
  6. keçidlər: **siluet keçidi** (yeni kadrın insanları əvvəl görünür), **whip** (istiqamətli, motion blur);
  7. finalda yenə pərdə, qrup pozası, yazı zolağı başların üstündə; “ARAZ”DA üzərində parıltı.
- **Ritm:** güclü bitlərdə çərçivə və yazılar 1–2% «nəfəs alır» (`beats`).
- **Qreyd:** kölgələrdə yüngül teal (`grade.amount`), dəri təbii qalır.
- **Səs dizaynı:** öz sintez etdiyim whoosh / sub-zərbə / riser (heç bir sample yox), low-pass,
  musiqidən ~17 dB aşağı (`sfx`, `sfx_db`). Mahnının özü toxunulmur.
- **Dərinlik maskaları:** BiRefNet_lite (MIT) — `segment.py`; yalnız arxasında yazı olan kadrlar üçün.

## Grok image-to-video promptları (istifadəçi üçün)

Hər posterdən 3 video (10 s, 9:16), hər biri fərqli promptla; poster yazısız olsun.

1. **Yavaş push-in (hər posterə):** `Cinematic slow push-in toward the subject, smooth and steady camera, no cuts. The person stays exactly the same: same face, same outfit, same pose, same lighting. Subtle natural life: gentle breathing, a slow blink, a small head tilt, hair moving softly. Soft studio light, shallow depth of field, premium music-video look. Vertical 9:16, 10 seconds.`
2. **Yan qövs + işıq:** `Slow cinematic camera arc from left to right around the subject, smooth parallax between subject and background, no cuts. The person keeps the exact same face, outfit and pose, only small natural movements: a slight turn of the head toward the camera, a confident look into the lens, fabric and hair moving gently. A warm light sweep slowly passes across the background. High-end fashion editorial feel. Vertical 9:16, 10 seconds.`
3. **Qrup (2–3 nəfər):** `All people are already in the frame from the first second and stay in their positions the whole time. No one enters, leaves, appears or disappears; faces never blend or change. Slow steady push-in, subtle natural movements only: breathing, blinking, small head turns, a soft smile. Consistent studio lighting, sharp faces, premium album-cover look. Vertical 9:16, 10 seconds.`

## Montaj qaydası

Kadrlar AI videosundakı orijinal ardıcıllıqla gedir (geri-irəli tullanma yoxdur). Fərqli səhnələr
arasında yumşaq keçid: `trans: {"type": "fade", "dur": 0.5}`.

## Lüks rejim (xüsusi qonaqlar üçün, məs. Xalq artistləri)

Config-də açılır, standart epizodlara təsir etmir:
`lockupStyle: "lux"` (incə qızılı çərçivə + künc bucaqları), `displayFont: "P"` (Playfair Display 900),
`goldText: ["“ARAZ”DA"]`, `palette` (qızılı çalarlar), `mast` (jurnal üz qabığı kimi nəhəng qızılı söz
insanın arxasında), `wipes[].type: "glow"` (qızılı işıq keçidi), `opening.type: "lux"` (qaranlıqdan açılış +
qızılı xətt), `shineRGB: "255,240,210"`.
Əlavə lüks elementlər: `captions` (qonağın öz sözləri, hərf-hərf, qızılı xəttlə), `l2mast` (“ARAZ”DA ortadan
insanın başının arxasına keçir), `letterbox` (danışıqda kino zolaqları → musiqidə tam kadr), `film`
(`warm`, `halation`), `endCard` (sonda lockup ortaya, loqo böyüyür), `fadeOut`, səs `shimmer`. Səs effektləri yumşaq (`sfx_db: -22`, zərbəsiz).

## Sürət qeydləri

- Fayllar gələn kimi maskaları arxa planda başlat: `SEG_RES=512x384 python3 -I segment.py …` (~2 s/kadr, 768x576-da ~3.5 s).
- AI materialı videodan qısadırsa, `shots[].speed` (məs. 0.75) ilə slow-motion — kəsitlər təkrarlanmasın.
- `render.py` hər hissənin kadr sayını yoxlayır; yarımçıq video yazmır.
- Səs: −2 dB + sürətli limiter (≈ −2 dBTP AAC-dən sonra). İsti master-lər AAC-də ~3 dB «aşır».
- Açıq/ağ geyim üzərində yazılar üçün `scrim` (aşağı tündləşdirmə, default 0.5).

## Avtomatlaşdırma (`prepare.py`)

`python3 prepare.py episodes/<qovluq> --date "9 NOYABR"` — bitlər və mahnı girişini tapır, bütün
anchor-ları bitə bağlayır, AI kadrlarını skan edir (morf/ghost/bulanıq kadrları işarələyir), hər slot
üçün təmiz və fərqli kəsit seçir, split üçün 3 sifəti tapır, `config.json` + `auto_shots.jpg`
(kontakt vərəq) yazır və maskaları hesablayır. Kontakt vərəqə bax → `python3 render.py …`.

 epizod — addımlar

1. `episodes/<tarix>_<ifaçı>_<mahnı>/source/` qovluğuna MP3 və AI videolarını qoy.
2. Bitləri ölç (librosa `beat_track`); kəsimləri bitlərə qoy. Hər klipdən fərqli hissə seç
   (morf/ghost keçid kadrlarından qaç — kontakt vərəqlə yoxla).
3. Əvvəlki `config.json`-u köçür, dəyiş: `lockup.date`, `shots`, `wipes`, `lockup.style.l2.shine`, `glints`.
   `lockup.time`, `l1`, `l2`, `l3` dəyişmir.
4. Önizləmə: `python3 render.py episodes/.../config.json --preview 4.1,6.5,12,17.5`
5. Tam render: `python3 render.py episodes/.../config.json` (≈1–2 dəqiqə).
6. Yoxla: kontakt vərəq, səs sinxronu, Ə/İ hərfləri, yazı ekrandan çıxmır, loqo.

Tələblər: `pip install playwright librosa`; Chromium `/opt/pw-browsers/chromium` (və ya `CHROME=`).

`shots`: `start` (çıxış saniyəsi), `clip`, `src` (klipdə başlanğıc), `z` [başlanğıc, son] miqyas
(1.0 = 1920 hündürlüyə doldurur; <1 olanda kənarlar qaraya əriyir), `cx`/`cy` fokus (0–1).

## Epizodlar

| Qovluq | Mahnı | Tarix | Nəticə |
|---|---|---|---|
| `episodes/2026-11-02_donge_son-qerar` | İradə İbrahimova & Döngə — «Son Qərar» | 2 Noyabr | `Donge_Son_Qerar_Ilk_Defe_Araz_9x16.mp4` (18 s, v4) |
| `episodes/2026-11-11_benay_indi-bax` | Benay — «İndi bax» | 11 Noyabr | `Benay_Indi_Bax_Ilk_Defe_Araz_9x16.mp4` (16 s, v5; solo, ağ fon → teal yazı zolaqları) |
| `episodes/2026-11-13_ayan_o-tek` | Ayan — «O tək» | 13 Noyabr | `Ayan_O_Tek_Ilk_Defe_Araz_9x16.mp4` (18 s, v5; cəmi 15 s AI material → speed ramp 0.62–0.92×) |
| `episodes/2026-11-16_asiq-samire` | Aşıq Samirə Əliyeva — «Azərbaycan övladıyam» | 16 Noyabr | `Asiq_Samire_Ilk_Defe_Araz_9x16.mp4` (17.5 s, v5; saz çalan AI kadrı mahnı hissəsində və finalda) |
| `episodes/2026-11-18_yapon-sen-bakisan` | Yapon — «Sən Bakısan» | 18 Noyabr | `Yapon_Sen_Bakisan_Ilk_Defe_Araz_9x16.mp4` (17 s, v5; qırmızı fon, ağ kostyum → `scrim: 0.82`, qızılgül anı) |
| `episodes/2026-11-19_sivva-serab` | Sivva — «Sərab» | 19 Noyabr | `Sivva_Serab_Ilk_Defe_Araz_9x16.mp4` (18 s, v5; teal neon fon → ağ arxa zolaqlar, qreyd 0.1) |
| `episodes/2026-11-23_ayten-meherremova` | Aytən Məhərrəmova — «Gecikmiş məhəbbət» | 23 Noyabr | `Ayten_Meherremova_Gecikmis_Mehebbet_Ilk_Defe_Araz_9x16.mp4` (15.8 s, v5; tək 15 s klip, ardıcıl + fərqli kadr ölçüləri) |
| `episodes/2026-11-24_zulfiyye-xanbabayeva` | Zülfiyyə Xanbabayeva (Xalq artisti) — «Bir nəfəs qədər» fonda | 24 Noyabr | `Zulfiyye_Xanbabayeva_Ilk_Defe_Araz_9x16.mp4` (18.9 s, **lüks rejim A «Gold Couture»**) |
| `episodes/2026-11-24_zulfiyye-xanbabayeva` (`config_devet.json`) | Zülfiyyə Xanbabayeva — efirə dəvət («Sabah saat 11-də…») | 24 Noyabr | `Zulfiyye_Xanbabayeva_Devet_9x16.mp4` (23.7 s, lüks A + letterbox, masthead, halation, ortada son kart) |
| `episodes/2026-11-27_zemine-cox-sevmisem` | Zəminə — «Çox sevmişəm» | 27 Noyabr | `Zemine_Cox_Sevmisem_Ilk_Defe_Araz_9x16.mp4` (20.7 s, v5; tünd vintaj otaq, 4 qısa klip) |
| `episodes/2026-11-30_melay-bambaska` | Melay — «Bambaşqa biri» | 30 Noyabr | `Melay_Bambaska_Biri_Ilk_Defe_Araz_9x16.mp4` (17.5 s, v5; dağ / qırmızı iplər / gecə bağı, 4 klip) |
| `episodes/2026-12-01_elgun-sabina-canim` | Elgün & Sabina — «Canım» | 1 Dekabr | `Elgun_Sabina_Canim_Ilk_Defe_Araz_9x16.mp4` (15.8 s, v5; duet, qırmızı studiya, 4 klip) |
| `episodes/2026-12-03_azad-cin-mesdibad` | Azad & Cin — «Məşdibad» | 3 Dekabr | `Azad_Cin_Mesdibad_Ilk_Defe_Araz_9x16.mp4` (19.4 s, v5; cizgi üslubunda rəqs, 2 klip) |
| `episodes/2026-12-04_ferqane-qasimova` | Fərqanə Qasımova — «Bu ev dolmur» | 4 Dekabr | `Ferqane_Qasimova_Ilk_Defe_Araz_9x16.mp4` (18.4 s, v5; bir 20 s klip, ghost keçidlər atlanıb) |
| `episodes/2026-12-08_amir-sevmeye-mecbur` | Amir — «Sevməyə məcbur» | 8 Dekabr | `Amir_Sevmeye_Mecbur_Ilk_Defe_Araz_9x16.mp4` (20.4 s, v5; sahil → gecə şəhəri, xronoloji + fade) |
| `episodes/2026-12-18_ilqare-kazimova_indi-bilirsen` | İlqarə Kazımova — «İndi bilirsən» | 18 Dekabr | `Ilqare_Kazimova_Indi_Bilirsen_Ilk_Defe_Araz_9x16.mp4` (22.8 s, v7; gecə + studiya növbə ilə, ~2 s kəsiklər, zoom yox) |
| `episodes/2026-12-22_camal_cek-gozunu-menden` | Camal — «Çək gözünü məndən» | 22 Dekabr | `Camal_Cek_Gozunu_Menden_Ilk_Defe_Araz_9x16.mp4` (19.2 s; 2 klip növbə ilə, ~1.2–2 s kəsiklər, fade, zoom yox) |
| `episodes/2026-12-23_gunay-ibrahimli-ceyhun-qala_yolumu-azdim` | Günay İbrahimli & Ceyhun Qala — «Yolumu azdım» (duet) | 23 Dekabr | `Gunay_Ibrahimli_Ceyhun_Yolumu_Azdim_Ilk_Defe_Araz_9x16.mp4` (22.4 s; 4 klip + 2 slow-mo, 16 kadr ~1.3 s, fade, zoom yox) |
