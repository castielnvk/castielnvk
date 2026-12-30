# Project memory — notes from earlier sessions

Read this before starting new work. It records what was already made, what the user liked or
rejected, and the technical lessons. Each entry was written by the session that did the work.

## Projects

Priority order (as the user stated): 1) Sözümün Canı, 2) radio show edits, 3) Kəşf Et and other
programmes, 4) everything else.

### 1. Sözümün Canı — word-of-the-day Reels (Nov 2026)
- **What:** cinematic 9:16 Reels (1080×1920, about 60–72 s) for the Araz Radio 103.3 FM segment
  "Sözümün Canı". Each episode explains one Azerbaijani word. The user supplies the narrated MP3
  (a radio mix with a music bed). Make a matching 1080×1920 Reel cover JPG for each episode.
- **Episodes delivered — all archived in `sozumun-cani/` (final MP4s, covers, source MP3s,
  editable projects, separated voice/music/SFX tracks; see `sozumun-cani/README.md`):**
  1. Müjgan (eyelash = arrow, Persian origin) → `Sozumun_Cani_Mujgan_v2_9x16.mp4`
  2. Məlal (Arabic origin; sorrow and heart-weariness) → `Sozumun_Cani_Melal_9x16.mp4`
  3. Zənəxdan (chin dimple; opens with Molla Vəli Vidadi's lines) →
     `Sozumun_Cani_Zenexdan_9x16_v4.mp4`
- **Intro rule:** only the first episode (Müjgan) keeps the series intro ("Sözümün canı", the proverb
  "Qulaq gündə bir söz eşitməsə kar olar", "qulağınız bizdə olsun"). Later episodes start
  directly on that day's word. "Quote ilə başlasın" means open on the quoted poem lines.
- **Music:**
  - Remove the original background song by separating out the voice, then add new music. Never
    layer music over the old song.
  - **Original music only.** The user doesn't want copyright issues, so no stock and no
    public-domain tracks (a CC0 Chopin piece was rejected).
  - Liked: calm felt piano with warm pads (Məlal); santur-like plucks in a Hijaz mode (Müjgan).
  - Rejected: busy synth guitar strumming, glockenspiel stabs and constant beats — "Mahnı çox
    pisdir, adamın başına düşür."
- **SFX:** varied and timed to the visuals, but soft and low-passed. Harsh hissy high frequencies
  were rejected ("saçlar tökülən səs çox harsh").
- **Logo:**
  - White Araz Radio PNG, small at top centre (y ≈ 150), large on the closing card.
  - On light backgrounds, recolour the logo itself dark (keeping transparency) and fade it to white
    as the background darkens. Never put a dark pill behind it.
- **Style:**
  - Procedural editorial motion graphics in an HTML canvas (animated type plus vector
    illustration). No AI or photo imagery.
  - Each episode gets its own palette and font:
    - Müjgan: gold on indigo, Cormorant Garamond.
    - Məlal: dusk slate, silver and amber; Playfair Display + Lora; rain and reflections.
    - Zənəxdan: dawn cream paper, peach and rose-gold; Fraunces; a "smile line" motif.
  - Captions: Inter 37 px, word-by-word highlight, dark gradient scrim, last line at y 1555.
  - Mix: voice at about −14 LUFS, music about 16 dB under with gentle ducking, final −14 LUFS /
    −1.5 dBTP.
- **Full permanent rules:** `sozumun-cani/CLAUDE.md` (workflow, layout numbers, audio gains,
  render, verification, cover and Instagram caption format). Copy `sozumun-cani/03-zenexdan/project/`
  as the template for new episodes.
- **Instagram captions:** don't repeat the narration. Use a hook, "Bu günün sözü: …", a teaser ending
  in "Cavab videoda.", "Qulağınız bizdə olsun." and hashtags. The series line says "mənasını və
  mənşəyini", never "hekayəsini".
- **Open questions (not yet answered by the user):**
  - Transcript readings: "dərman atırıq" vs "atıraq"; "gündəlik qayğılar".
  - Spellings: "zənəxdan" (pronounced zənəqdan); "yumşaldan" (spoken yumuşaldan).
  - Whether to remake Məlal's music.

### 2. Radio shows (100% Səhər Şousu, Qəbul Vaxtı, Biznes Mərkəzi, Reel covers)
_(notes pending)_

### 3. Kəşf Et — Gülay Zeynallı, "5 təəccüblü sual, 5 cavab" (7–8 Nov 2026)
- **What:** a celebrity-magazine 9:16 edit of the Kəşf Et (Araz Radio 103.3 FM) segment with
  singer Gülay Zeynallı.
  - Source: one iPhone clip, `IMG_7215.MOV` (85 s, HEVC HLG HDR, 120 fps, fixed camera), delivered
    through Google Drive.
  - Brand guide: `KESFET_PROJECT.pdf`. Font Archivo Expanded. Palette Deep Green, Berry Blush,
    Forest Mint, Aqua Breeze, Golden Peach and Ivory Sand.
- **Final:** `Gulay_Zeynalli_Kesf_Et_v2.mp4` (53.5 s), with an `.srt` and a project zip, delivered by
  file card. Nothing was pushed to GitHub. One caption is uncertain: "Hamısıyla münasibət çox
  gözəldir" (possibly "münasibətim").
- **User rejected v1** (88 s, elegant green/gold, ML-denoised voice). The complaints were:
  - the processed voice sounded worse than the source (metallic, filtered, over-compressed);
  - it was boring, repetitive and not trimmed enough;
  - the opening hook was repeated later in full.
- **What the user wanted instead:** a celebrity-magazine/paparazzi energy, with flash and shutter
  transitions, freeze frames, punchy headlines and a quiet energetic instrumental.
- **Logos:** the Araz logo must be a white PNG. The user then supplied a 1080×1920 overlay: Kəşf Et
  upper left, white Araz upper right. Use it 1:1 and unmodified; only a soft shadow is allowed.
- **Cut complaint, made twice:** "istəyire- kəsilir, İSTƏYİRƏM olmalıdır, söz tam
  səslənməlidir." Never clip a word ending; the user listens closely.
- **Approved v2 style:**
  - Structure:
    - cold open "Qəlbim artıq qırılmır. O, əvvəllər idi.";
    - a flash into a tilted white-border "press photo" freeze with the title;
    - question cards "SUAL 0X / 05" (category in Archivo Expanded ExtraBold, question in Playfair
      Display italic) over blurred, green-tinted footage, with shutter transitions;
    - freeze-frame headlines in her exact words, on berry/deep-green bars.
  - Captions: Archivo SemiBold 56 px, ivory with a shadow, near the bottom.
  - Music: original 120 BPM fashion-house, about 18 dB under speech. SFX: shutter clicks, flash
    whoosh, low thump.
  - Grade: HLG→SDR with zscale and hable tonemapping. Skin stays natural.
  - Editing: the journalist's voice was removed by editing alone, and the questions appear only as
    text.

### 4. Other: Victory Day vertical film — "Bir xəbər. Minlərlə xatirə." (7 Nov 2026)
- **What:** a 35-second vertical documentary for Victory Day (8 November). It was not made for a
  radio programme. Delivered as `bir_xeber_minlerle_xatire_1080x1920.mp4` (v2, 43 MB); v1 was
  `zefer_gunu_8noyabr_1080x1920.mp4`. The user has not yet given feedback on v2.
- **Sources (real archive only):**
  - President's address, 8 Nov 2020 ("Şuşa şəhəri işğaldan azad edildi!"), from the newstube.az
    copy embedded on Trend (newstube embed 118062). It matches YouTube 8q50s0FqAp8 and the
    president.az transcript.
  - Baku celebrations, 8 Nov 2020: newstube 98340 (a 480p phone video).
  - Shusha footage from the Ministry of Defence: mod.gov.az/videos/0_58.mp4, published 9 Nov 2020.
    Label it "Noyabr, 2020", never as 8 November.
- **User rejected v1** as "footage joined together" and asked for a full creative rebuild with motion
  graphics as a central storytelling layer, expressive typography and cinematic sound.
- **v2 style:**
  - colours: ivory paper #F4EFE4 with grain, ink #161820, flag colours as accents;
  - a recurring 6 px red line (#E22634) that links the scenes;
  - type: Inter Tight only, 72 px margins, scene labels "01 — XATİRƏ … 06 — EHTİRAM";
  - music: "Dreams Become Real" by Kevin MacLeod (CC BY 4.0, which must be credited in the post);
  - mix: −14.8 LUFS, original speech untouched;
  - export: 1080×1920, 25 fps.

### 5. Kadr Xarici — BUM / Tağıyev pasajı documentary Reel (14 Nov 2026)
- **What:** an 85 s 9:16 historical-mystery documentary for the user's own brand **Kadr Xarici**
  (not Araz FM). The user supplied 10 AI-generated 24 fps clips, an ElevenLabs Azerbaijani
  voice-over and the white `kadr.xarici` logo PNG. Archived in `kadr-xarici-bum/` (final MP4, SRT,
  stems, scripts, `CREDITS.md` with the timeline and licences).
- **Brief was in English and explicit:** for this brand the user asked for *existing licensed*
  music found online (not self-composed) — used "Echoes of Time v2" by Kevin MacLeod (CC BY 4.0,
  credit required) and CC0 sound effects from bigsoundbank.com (direct files at
  `bigsoundbank.com/UPLOAD/flac|bwf-en/<id>.<ext>`; Wikimedia Commons rate-limits this container).
- **Correction from the user:** do **not** put a "Sİ ilə canlandırma" (AI-generated) label on the
  video ("SI ile canlandirma yazma").
- **Style delivered (no feedback yet):** unified sepia/silver grade for historical clips, cool
  modern grade, Playfair Display year titles, Inter SemiBold 56 px subtitles with gold key terms
  and word-by-word brightening, small logo upper left, the final shot shrinks into a photograph and
  slides out of frame before "kadr xaricində qaldı." and the logo reveal.
- **Thumbnail (standing rule from the user, 14 Nov 2026):** "Həmişə hər videodan sonra bunu et.
  Stilistika eyni olsun" — after **every** video, also deliver a 1080×1920 cover for Instagram,
  TikTok and YouTube Shorts, eye-catching and in the same style as that video. BUM cover
  (`BUM_Kadr_Xarici_thumbnail.jpg`, script `project/thumb.py`): past frame on top, present frame
  below, dark band between; gold tracked label, huge Playfair Bold hook question (ivory + gold),
  italic teaser line, logo above the title. Keep all text inside the centre 1080×1080 so the
  Instagram grid crop keeps it.
- **Technical:** Python (OpenCV + PIL) frame renderer piped to ffmpeg, numpy audio mix. Whisper
  sentence starts were about 0.4 s early; snapping word starts to the voice energy onset fixed it.
  Film grain makes x264 files huge: CRF 22 with maxrate 8.5 Mb/s gave 87 MB (under GitHub's 100 MB).
  Never let two processes write the same output file (a leftover background job corrupted one).

### 6. Kadr Xarici — "Bakının yoxa çıxan tramvayları" (14 Nov 2026)
- **What:** second Kadr Xarici documentary Reel (102.5 s), 11 AI-animated clips + ElevenLabs
  voice-over. Archived in `kadr-xarici-tramvay/` (MP4, SRT, thumbnail, stems, scripts, `CREDITS.md`).
- **Same house style as BUM** (reuse `kadr-xarici-bum/project` pipeline): Playfair year titles,
  Inter subtitles with gold key terms, small logo upper left, photo-slides-out-of-frame ending,
  logo reveal, no AI label. New here: opens on the moving tram with a bell from frame 1 (no fade),
  hard cut to modern Baku, schematic route line (not a map), km counter, shots shown as tilted
  photo prints for "köhnə fotolarda", tram-bell motif ending in a single last strike and near-silence.
- **Audio:** "Colorless Aura" by Kevin MacLeod (CC BY 4.0, credit required); CC0 tram, bell and
  street sounds from bigsoundbank.com.
- **User feedback (14 Nov 2026):** asked "How to make it better? More engaging", then said the core
  of the video is the question **"Bakıda tramvaylar niyə yox oldu?"**. When I started changes right
  after asking which options to apply, the user stopped me: "Bir dayan da. Mən başla dedim?" — if
  I ask a question, wait for the answer before starting. They then said "Do all of them. Sənə
  buraxıram."
- **v2 (`Tramvay_Kadr_Xarici_v2_9x16.mp4`, 101.3 s):** hook question on frame 0 and on the
  thumbnail, then/now split screen with a 117 → 0 km counter, punch-in cuts inside long shots,
  half-second music drop plus teaser line mid-video, 70 px subtitles, shorter logo outro.
  My reading: for Kadr Xarici, lead with the central *question* on screen from the first frame.

## User preferences (across all projects)
- Use only real footage. Never fabricate archive material, reactions, voices or historical scenes,
  and never use cloned or generated voices.
- Always deliver a real, verified MP4, never an HTML preview. Never claim success before checking
  the file.
- Inspect sources before editing: contact sheets, transcription and real timecodes. If a source is
  inaccessible, say exactly which one before changing the story.
- Don't stretch low-resolution footage; use intentional framed windows instead.
- Avoid these:
  - aggressive zooms or fake camera shake;
  - particles or fake scratches;
  - generic templates or rounded cards on every scene;
  - cheap synthesised beeps.
- Graphics and typography should tell the story, not just caption it.
- **Audio:** keep the original voice with only minimal level balancing. Never use heavy ML denoising
  (DeepFilterNet etc.), which the user rejected as metallic.
- **Cuts:** never clip a word or its ending. Use about 12 ms fades at cut points; longer fades eat
  syllables. Bring SFX and music swells in after the last word.
- **Editing:** keep it as short and punchy as the story allows. Don't repeat the opening hook later.
- **Logos:** use the user's supplied overlays exactly as provided.
- **Don't start work on options I've just asked about** until the user answers (14 Nov 2026).
- **Thumbnail with every video:** always deliver a matching 1080×1920 cover image after each video,
  without being asked (user's instruction, 14 Nov 2026).
- **Music:** prefer original, self-composed music. The user wants no copyright issues and dislikes
  busy or annoying tracks.

## Technical lessons (cloud environment)
- YouTube downloads usually fail here: bot checks, 429 errors, and 403 on media requests even with
  PO tokens. Look for another copy of the same broadcast (for example newstube.az or the
  publisher's own site), or ask the user for the file.
- New download hosts must be added to the environment's network allowlist.
- FFmpeg ignores the proxy, so download with curl or yt-dlp first and process locally. For flaky
  hosts like mod.gov.az, use `curl -C -` with retries.
- Transcription: faster-whisper. Set `HF_HUB_DISABLE_XET=1` and pass audio as a numpy array. It
  hallucinates on silence ("Altyazı M.K.", repeated lines), so check levels.
- Fonts: get TTFs from npm `@expo-google-fonts/*` or `@fontsource/*`; the npm registry is
  reachable, while Google Fonts and GitHub raw may be blocked. Merge the latin and latin-ext
  subsets with fontTools to get ə.
- Google Drive files download via `drive.usercontent.google.com/download?id=…&confirm=t`.
- Whisper word timestamps drift 0.3–0.6 s. Verify cut points with a 10–20 ms energy envelope.
  large-v3 is the best model for Azerbaijani.
- Use opencv-python-headless 4.10; 5.x lacks CascadeClassifier.
- Voice/music separation: Demucs `htdemucs_ft --two-stems=vocals --shifts 2` works well.
- For long files, transcribe in windows, because whole-file runs drop tail segments. Don't use
  initial_prompt on music-heavy parts.
- HTML-canvas rendering: Playwright Chromium, 4 parallel pages, PNG frames piped to ffmpeg
  libx264. It takes about 25 min per minute of video. Embed logos as base64 data URLs, because
  file:// images taint the canvas.
- Music downloads: Pixabay and chosic are blocked. archive.org, FMA and incompetech are reachable.
- HDR iPhone footage: convert HLG→SDR with zscale + `tonemap=hable` (npl=100).
- Review contact sheets of design frames and transitions before delivering. They catch empty
  frames, gaps and muddy dissolves.

### 7. Bir Axşam — anons Reels (1 Dec 2026)
- **Format** (from 4 user-supplied examples, all 14.1 s, same music): animated comic-style AI
  illustration (supplied by the user, Gemini video), dark maroon top band with logos (Bir Axşam
  upper left, Araz upper right), orange comic starburst with the topic question (cream text, dark
  outline, middle line on a cream banner), optional "Qonaq: …" bar, cream bottom with an animated
  alarm clock + "Həftəiçi 5 gün Araz FM-də 18:00–20:00". User wants **10 s** versions.
- Delivered `bir-axsam/01-sukan-arxasinda/` — "Sükan arxasında kişilər qadınlara qarşı
  aqressivdir? Niyə?" (no guest for this episode — user: "Qonaq yoxdur, olanda göndərirəm"; omit the guest bar unless a name is given). Pipeline in `project/`: the clock
  badge is lifted pixel-exact from the 4 examples (median + agreement mask, `tmpl.py`); music =
  the examples' own music track (first 10 s) + the Gemini clip's street/horn audio; burst shakes on
  the horn (3.4 s). Bir Axşam logo alpha recovered by two-background matting (`matte.py`), saved in
  `logos/individual/bir-axsam_rgba.png`.
- **Font lesson:** Rubik has no ə; Baloo 2's single-storey "a" looks like "ə" — rejected by me.
  Use Nunito Black Italic (has ə, clear a/ə).
- **Feedback on v1 (1 Dec 2026):** "15 saniyə olmalıdır" — Bir Axşam anons = **15 s**. Headline
  "heç bəyənmədim… orijinaldakı kimi deyil… looks so empty". I sent 4 whole-poster concepts
  (`project/variants/`); user chose **2 = film afişası**: illustration on top, solid maroon band
  with staged text (orange "SÜKAN ARXASINDA" tag → cream lines → huge yellow "NİYƏ?" slam), cream
  strip only behind the clock badge. Delivered as `…_anons_v2_15s_9x16.mp4` (`project/render2.py`).
  Gemini clip slowed 1.5× with minterpolate to fill 15 s; music looped by its 5.818 s period.
- Original headline font ≈ **Fira Sans Condensed Black Italic** (tight tracking, 3D dark extrusion).
- Previews ("3-4 preview göndər") = still JPGs; wait for the choice before animating.
- **Music change (1 Dec 2026):** user: "mahnını dəyiş. Funky night show tərzi. Özün yaratma" — for
  Bir Axşam use existing licensed funk: **"Funkorama" – Kevin MacLeod (CC BY 4.0, credit in post)**,
  from 6.895 s (first band hit lands at 0.25 s). See `bir-axsam/CREDITS.md`. (Overrides the general
  "self-composed music" preference for this show.)
- **Ep 2 «Brend geyinən zövqlüdür, yoxsa özünü göstərməyə çalışır?»** — guest "Dizayner Zümrüd
  Mirzəliyeva" (orange ribbon). Source Gemini clip only 5 s → user: "Loop et 5-5-5": 3 loops with
  0.4 s crossfades (slowed to 0.952×). `bir-axsam/02-brend-geyinen/`, script `project/render_ep2.py`.
- **Correction (1 Dec 2026):** "Bu qədər qaraltma. Yazı bəsdir, arxasına fon vermə. Poster çox
  örtülür." → no dark band behind the headline; text sits directly on the illustration (own stroke +
  3D extrusion + faint soft shadow only). Keep only the template's top dark band and the cream strip
  behind the clock. Current finals: ep1 `…_v4_15s`, ep2 `…_v2_15s`.
- Ep2 v3: user asked for SFX when the texts appear → CC0 whoosh/cork-pop/punch from bigsoundbank (see CREDITS.md), mix script `project/sfxmix.py`. bigsoundbank direct files: `UPLOAD/flac/<id>.flac` works for newer ids (≥1000), older ids only `UPLOAD/bwf-en/<4-digit id>.wav`.
- SFX feedback: "Bəyənmədim sfxləri… o tap-tap səsi çox erotik, pis səsləndi" → never use punch/slap sounds for text hits. v4 uses camera shutter/paparazzi clicks + quiet whooshes (no feedback yet).
- **Ep 3 «İnanmasanız da, hansı batil inanca əməl edirsiniz?»** (no guest) → `bir-axsam/03-batil-inanc/`. Key subject (black cat) sits low-right, so the headline went to the TOP (y≈300–780) over sky/walls — place text where it does not cover the clip's subject. SFX: only two quiet whooshes (camera clicks did not fit the topic).
- **Ep 4 «Bəzi insanlar niyə danışdıqca gözdən düşür?»**, guest "Cəlalə Nəzəroğlu – natiqlik təlimçisi" → `bir-axsam/04-gozden-dusur/`. Faces at top/middle, so headline lower (y≈1085–1590). SFX: three quiet whooshes.
- **Ep 5 «Qaş düzəldən yerdə göz çıxarırıq?»**, guest "Dr. Sevinc Abdullayeva – həkim-kosmetoloq" → `bir-axsam/05-qas-duzelden/`. Faces high, headline low (y≈1175–1585); one yellow line only ("çıxarırıq?").
- **Ep 6 «Hansı bürclər 2027-də pul, sevgi və şöhrət qazanacaq?»**, guest "Aytən Salami – astroloq" → `bir-axsam/06-burcler-2027/`. Spinning zodiac wheel centre kept clear; headline y≈1235–1600.
- **Ep 7 «Mövsümi respirator infeksiyalar və antibiotiklər: cəmiyyətdəki yanlış təsəvvürlər»**, guest "Dr. İbrahim Rufullayev – infeksionist" → `bir-axsam/07-antibiotikler/`. Long title fit in 3 rows (orange tag / cream / yellow), pill pack kept clear.
- **Bug fixed (ep7, 10 Dec 2026):** user saw "yazıların yuxarı hissəsində xırda kəsiklər" — text sprites were drawn at y=0 of their canvas, so stroke/ascender tops were clipped flat. Fix: pad 60 px above (see `sprite()` in `07-antibiotikler/project/render_ep7.py`). Ep1–ep6 files still have this clipping; user said fix only ep7 ("Hamısı yox, birdənə bunu"). Use the padded `sprite()` for all new episodes.
- **Ep 8 «İşin içindən iş çıxır?»** (no guest) → `bir-axsam/08-isin-icinden/`. Short title: only two rows (cream "İşin içindən" + yellow "iş çıxır?"), no orange tag; over the lower boxes, faces clear. Padded sprite (no clipping).
- **Ep 9 «Hansı mövzuda hər kəsin yalan danışdığını düşünürsünüz?»**, guest "Təbriz Hacınski – profayler və yalan üzrə ekspert" → `bir-axsam/09-yalan/`. Source was 704×1280 (not 1248): scale by width and crop (VSH=120) instead of stretching. Headline mid-frame (y≈795–1190) so faces and the polygraph + empty plate stay visible. Check line spacing when a line has ascenders/ğ under an orange tag (they overlapped at 95 px gap; 125 px is clean).
- **Ep 10 «Yol hərəkəti qaydalarını ən çox kim pozur: sürücülər yoxsa piyadalar?»** (no guest) → `bir-axsam/10-yol-qaydalari/`. Picture moved DOWN 150 px (VDN) so the pedestrian signal clears the dark top band; 4 rows (orange / cream / yellow / yellow) over the man and car hood, y≈1090–1590.
- **Ep 11 «Bir insanın çox zövqsüz olduğunu hansı detalından dərhal bilirsiniz?»**, guest "Zümrüd Mirzəliyeva" (name only this time, as given) → `bir-axsam/11-zovqsuzluk/`. Source was 10 s (720×1280): played once, then 0.4 s crossfade into its first 5 s (no slow-down). Jewellery (earrings, chain, brooch) kept clear; headline y≈1160–1572.
- **Ep 12 «Qohumların ən çox verdiyi bezdirici sual hansıdır?»** (no guest) → `bir-axsam/12-qohumlar/`. Picture moved down 150 px so the bride & groom (the punchline the aunt points at) clear the dark top band; headline y≈1250–1600.
- **Ep 13 «Bir daş üçün sərvət xərcləməyə dəyərmi?»**, guest "Aslan Abbaszadə" + "Dəyərli və yarıdəyərli daşlar üzrə mütəxəssis, sahibkar" → `bir-axsam/13-bir-das/`. 10 s source (play + crossfade into first 5 s), picture moved UP 150 (VSH) so the emerald tray and the money stack sit mid-frame; headline between faces and table; long guest title → new TWO-LINE ribbon (`ribbon(txt, txt2)` in `project/render_ep13.py`), like the original "Qonaq: Lalə Kərimli / Terapist…" bar.
- **Ep 14 «Gənclərin uğurlu olmaq üçün nəyə ehtiyacı var?»**, guests "Tofiq Hacıyev, Könül Manel" → `bir-axsam/14-gencler-ugur/`. Source 6.84 s .mov → generic loop (STARTS every SEGLEN−0.4 s until 15 s). Two text rows only (orange tag + yellow), no cream line; low (y≈1318–1566) so all three faces stay clear.
- **Ep 15 «Tıxacda başınıza gələn ən qəribə və gülməli hadisə nə olub?»** (no guest named; the user also sent a photo of two people but then re-sent the message with only the video, so the photo was not used) → `bir-axsam/15-tixac/`. 10 s clip, picture up 110 px; headline on the car bonnets (y≈1270–1600), bear + drivers clear.
- **Ep 16 «Milli dəyərləri qoruyuruq yoxsa itiririk?»**, guest "Nigar Aslanova – tarixçi, sahibkar" → `bir-axsam/16-milli-deyerler/`. The standing woman's face was high in the frame, so the top dark fade was shortened (y 250→360 instead of 510) and the picture moved down 60 px; headline mid-frame (y≈1030–1422) so the unrolling carpet stays visible below it.
- **Ep 17 «Pulunuz hara gedir?»** (no guest) → `bir-axsam/17-pulunuz/`. Two rows, no orange tag (short title). Picture down 150 px + short top fade so the raised coffee cup and receipt are clear; the empty wallet at the very bottom of the source falls behind the cream strip.
- **Ep 18 «Sizi hansı aktyor və aktrisaya bənzədirlər?»**, guest "Sənan Əlləz – aktyor" → `bir-axsam/18-kime-benzedirler/`. 10 s source (play + crossfade into first 5 s), picture not shifted, short top fade; headline low (y≈1238–1588) so the face on the cinema screen and both friends stay clear. Cover frame at 5 s (surprised look).
- **Ep 19 «Yeni il tətilində uzaq səfər: Avtomobillə yola çıxmazdan əvvəl nələrə diqqət etməliyik?»** (no guest) → `bir-axsam/19-yeni-il-seferi/`. 10 s source moved DOWN 190 px (the young man stands up mid-clip, so check the head height over the whole clip, not one frame); long title in 3 rows at y≈1365–1562, tyre tops stay visible. Faster render: `N0`/`N1` env vars render frame ranges; run 3 in parallel (0–125, 125–250, 250–375) and join with ffmpeg concat.
- **Ep 20 «Yeni ildə özünüz üçün nəyin olmasını gözləyirsiniz?»** (no guest; the user wrote "30.12.2026", taken as the air date and not put on the poster) → `bir-axsam/20-yeni-il-gozlentileri/`. 8 s source played twice (crossfade at 7.6 s), ends on the fireworks. Picture down 150 px for the thought bubbles; 3 rows at y≈1382/1470/1582 with sizes 70/96/120 (138 px yellow overlapped the cream row). Preview one frame with `N0=65 N1=66` before the full render.
