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

### 7. Dərdə Dərman — new radio programme, logo concepts (15 Dec 2026)
- **Show facts (from the user):** presenter **Aytən Səfərova**, airs **weekdays (həftə içi hər gün), 16:00–17:00**. Final logo: **DD-kapsul** (confirmed again after concepts 16–25: "DD'də qalaq"). The brand package and the PDF deck are in `derde-derman/`
  (`brend-paketi/`, `Derde_Derman_brend_teqdimati.pdf`).
- **Latest direction (17 Dec 2026):** after concepts 26–58 (neutral, letter-based, navy monoline in the
  «Dərdə Çarə» style) the client liked a photo of their own on-air graphic: **two D's facing each other
  with a cardiogram (ECG) line in the middle**, green, caps "DƏRDƏ DƏRMAN". The user asked to copy its
  colour and logo. I first misread the middle as a chain link; it is an ECG ("ortasında kardioqramdır").
  The clean redraw is in `derde-derman/loqo-yasil/` (green #178056, Montserrat 800 caps). Here the client
  explicitly wants the ECG, which overrides the earlier "no ECG" lesson.
- **17 Dec 2026 — FINAL LOGO CHOSEN by the client** (they sent the files: `derde-derman/secilmis-loqo/`).
  Two capsule-like D's on a −40° diagonal, **lower-left D dark green #103D28, upper-right D sage #79957E**,
  a thin ECG line crossing between them; wordmark caps "DƏRDƏ" (dark green) / "DƏRMAN" (sage), two lines.
  Their typography deck: **Montserrat Bold/ExtraBold for logo/headings, Inter Regular/Medium for body**.
  The client then sent the **vector source** (`derde-derman-logo.ps`, actually a cairo PDF, 3 colour paths:
  dark #0E3C25, sage #739677, ECG #427156). Exact paths reused, not redrawn → `derde-derman/loqo-yekun/`
  (PNG 3000×3000 + SVG; yan/üst/işarə/profil; white and dark-bg variants; dark bg uses white + #8FB89B
  like their own deck). Gotcha: keep each colour's subpaths in ONE evenodd path, or letter counters fill in.
  `loqo-yasil/` (my redraw) is superseded.
- **17 Dec 2026 — the show is ONLY for doctors** ("Həkimlərə aiddir ancaq"). This overrides the earlier
  "neutral, ustalar too" brief: guests are always doctors, medical topics, "Dr." + specialty.
- **Poster style the client wants (21 Dec 2026):** like their «Dərdə Çarə» poster — blurred clinic-corridor
  background, guest (doctor) left in front, presenter right, large cut-outs to the bottom edge, frosted-glass
  name cards (caps name + long title; presenter card higher), glass date|time bar with calendar/clock icons,
  ECG line + glass crosses. Template: `poster-ve-lockup/menbe/poster2.html` (node rp2.js); real photos go in
  `menbe/img/qonaq.png` and `img/aparici.png` (background-removed PNG), else silhouettes are drawn.
  Presenter photo supplied 21 Dec (black suit, curly hair) → `menbe/img/aparici.png`, reuse it every time.
  First real poster: guest Natəvan Axundova (ATU I Mamalıq-Ginekologiya kafedrasının professoru…) — date moved to 7 Yanvar on 25 Dec (Kərimov is 5 Yanvar).
  UPDATE 21 Dec: the user now WANTS a topic on the capsule poster ("özündən mövzu yaz") — capsules shrunk
  (fw 400, fh 730), topic big and CENTRED in a frosted panel above the date line ("MÖVZU" pill + 2 lines, 62 px,
  2nd line sage) so it stands out; a small one-liner was rejected ("Fərqlənsin"). Invented topic for 5 Yanvar:
  "Hormonlar və qadın sağlamlığı" (EP.topic in poster.html). Capsule poster = the approved style.
  Animation (`menbe/anim2.js`, `node render_anim.js <dir> 30 all "poster.html?v=D&r=1&a=1"`): everything must be
  open by ~2 s ("adamın səbri daralır"). Music: "Inspired" — Kevin MacLeod, CC BY 4.0 (credit in the post);
  user said "DO NOT COMPOSE, FIND A SONG" for poster animations. SFX `menbe/audio/sfx.py <out> kapsul`.
  CLIENT FEEDBACK 21 Dec (voice notes) on capsule v2 → v3: NO light sweep/sheen over the poster ("heç bəyənmədim");
  flat green "like chroma key" hurts the eyes → background must have texture: medical icon pattern (cross,
  capsule, heart, ECG) at ~9% + colour glows, capsule interiors gradient + fine plus pattern, logo ECG line in
  the empty space under the presenter; too much empty space → bigger capsules/photos (fw 480, fh 850); info text
  was too small → names 44 px, titles 31 px (Inter), date/time 48 px. Template: D REAL+topic branch in poster.html.
  FINAL STYLE (21 Dec, client's 2nd reference, "sırf bu şəkildəki tərzdə et, digərini unut"): minimal —
  dark green #0F3323, big soft corner shapes (#1A4631) + thin sage outlines, flat sage (#8DB098) capsules with a
  single thin outline, host name + outlined "Aparıcı" pill, guest name + full title, topic in a thin-outlined
  pill panel (user: keep the topic), footer "5 YANVAR —— 16:00 – 17:00". NO texture, leaf, ECG, "CANLI YAYIM"
  (user: delete it), sheen. Template `menbe/poster4.html` (still: `node rp4.js`; animation `?a=1`, open by ~2 s).
  poster4.html takes ?ep=<key> (EPS table: guest, role lines, topic or null, date, photo {src,bx,ty,k}, partner).
  SCHEDULE (2 Jan, latest, overrides dates below): 5 Axundova (first broadcast), 6 Tağıyeva AND İsmayılova (unresolved clash),
  7 EMPTY, 8 Hüseynov, 11 Mustafayeva, 12 Kərimov (moved from 5, his request). One command for still + animation +
  cover + checks: `menbe/mk.sh <ep> <date_name>` (needs Inspired.mp3 and sfx_kapsul.wav in the scratchpad).
  6th guest (30 Dec): Elnurə Mustafayeva, "Sonsuzluq üzrə mütəxəssis, cərrah mama-ginekoloq", 11 Yanvar, no topic, no partner;
  ready cut-out PNG supplied.
  5th guest (30 Dec): Dr. Fuad Hüseynov, "Uşaq cərrahiyyəsi və urologiyası uzmanı" (user's wording), 8 Yanvar, topic "Uşaqlarda
  anadangəlmə cərrahi qüsurlar" + sub "Hansı hallarda əməliyyat qaçılmazdır?"; ready cut-out PNG supplied.
  Kərimov topic ADDED on request (30 Dec): "Varikoz, tromboz və tromboflebit" + smaller line "Müasir müalicə üsulları,
  risklər və fəsadlar" (EPS `sub`, for long topics). This replaces the earlier no-topic version below.
  2nd guest (25 Dec): Prof. Məhəmməd Kərimov, "Tibb elmləri doktoru, professor / Damar cərrahı, fleboloq", 5 Yanvar,
  NO topic ("mövzusuzdur" — only add a topic when the user asks), partner logo Bakı Sağlamlıq Mərkəzi. User wanted
  the partner logo as a plain PNG (no white card); navy text vanished on dark green → user chose a WHITE monochrome
  version (img/baki-saglamliq_ag.png, made from their PNG's alpha). Photo cut out with rembg birefnet-portrait.
  3rd guest (28 Dec): Elvira Tağıyeva, "Radioloq, USM mütəxəssisi", 6 Yanvar, no topic, no partner. With neither
  topic nor partner the capsules are taller (BARE layout) so no empty band remains. User flagged empty background
  beside the guest's arm → photo scaled so the body fills the capsule bottom (k 1.22), interior gaps between arm
  and body filled with nearby coat colour. ALWAYS check that the cut-out fills the capsule bottom edge to edge.
  4th guest (30 Dec): Ləman İsmayılova, "Klinik psixoloq", 6 Yanvar (same date as Tağıyeva: asked the user which
  is right). Dark curly hair on a dotted wall: first cut was rejected ("cox pis kesilir":
  jagged hair). My recut was still
  worse than the ready transparent PNG the user then sent, which is what the poster uses (bx 463, ty 111, k 0.665).
  For hair on a patterned wall, ask for a ready cut-out early; check hair at 2x zoom before sending. Photo lifted with gamma 0.86 to match the presenter.
  (Older rule, now superseded for topics:) Dərdə Dərman posters had NO topic headline and the guest's FULL title is always
  written out in full, never shortened, DIRECTLY UNDER the guest's name in exactly the same style as "Aparıcı"
  under the presenter's name (same font/size/colour) — not as a separate big block.
  Photo placement params in poster2.html: {k:scale, cx:target x of body centre, bx:body centre in photo, y}.
- **vMix (17 Dec 2026):** `derde-derman/vmix/` + `Derde_Derman_vMix.zip`, modelled on the Biznes Mərkəzi on-air
  layout (two camera frames, bottom bar: Araz cell | "Mövzu:" + contacts row | separate light box where the
  sponsor (OBA) sits → user wants DD logo INSIDE the same bar, right cell, white like Araz — no separate box). Ad-break screen like theirs (Araz top, logo, "HƏFTƏ İÇİ HƏR GÜN",
  white pill 16:00–17:00, www.arazfm.az). 25 Dec edit: title bar top row EMPTY — no "Mövzu:" label, no topic, XAML removed.
  Montserrat TTFs from fontsource have broken names ("Montserrat Thin") — rename the name table before shipping.
  The old DD-kapsul package, intro/outro, PDF, ZIP and `loqo-yasil` were deleted from the repo (git history only).
- **9:16 video overlays (17 Dec 2026):** `logos/overlays/derde-derman_overlay*.png` (normal / all-white / with top
  shade), same positions as the other show overlays. Source: `derde-derman/poster-ve-lockup/menbe/overlay.html`.
- **Posters + Araz lockup (17 Dec 2026):** `derde-derman/poster-ve-lockup/` — 4 guest posters 9:16 (A studio
  rings, B −40° diagonal, C light bg + ECG, D capsule frames), presenter always on the RIGHT, silhouettes
  are placeholders for real cut-out photos; sample guests are all doctors (therapist, orthopaedist, neurologist, paediatrician).
  Lockups Araz × Dərdə Dərman: 1920×1080 (dark/transparent), 1080 square, 9:16 story. All on dark green
  because the Araz logo exists only in white (486 px) — need a large colour Araz logo for light backgrounds.
  User was annoyed at being asked again about the old logo: the DD-kapsul is dead, never mention it.
  Everything in the old package (posters, vMix, intro/outro, PDF) must be rebuilt with this logo once asked.
- **17 Dec 2026 — DD-kapsul REJECTED** ("Logo bəyənilmədi"). New brief: the logo must be **neutral**, not
  medical. Guests are not only doctors (craftsmen/ustalar etc. too), so no capsules, hearts, crosses or
  pills. Neutral concepts 26–31 (untangled knot, speech-bubble key, ?→✓, two speech bubbles, puzzle,
  bulb in a bubble) are in `derde-derman/logo-konseptleri/neytral/`. The brand package, posters, vMix
  templates and intro/outro are still built on DD-kapsul and must be redone once a new logo is chosen.
- **Rejected later:** neon, sticker and emblem ("cringe"); minimal serif/sans wordmarks ("belə
  yox"). Never leave placeholder text such as "Başlığı buraya yazın" in a design; the user found it
  confusing.
- **Caps Ə:** in Plus Jakarta and Montserrat, a capital Ə in tracked caps looks lowercase. Use
  normal case for labels containing ə.
- **What:** a new Araz Radio show (health/remedy theme). The user asked for logo examples first, then
  the project itself. Brief: turquoise gradient; heart, capsule and similar motifs.
- **Corrections from the user:**
  - Text only: "Dərdə Dərman". No microphone, tagline or extra words.
  - Always spell it **"Dərdə Dərman"**, with a capital D in both words.
  - Wants "more creative" and "high quality": every logo 1:1, delivered at 3000×3000.
  - "Gəşəy deyil" about the first flat/clip-art set.
  - Also rejected a third party's logo: a navy "D" with a medical cross and an ECG line. Avoid the
    generic clinic look (crosses, ECG lines).
- **Delivered:** 6 concepts in `derde-derman/logo-konseptleri/`, each as a background PNG and a
  transparent PNG. Sources are `logolar.html` and `logolar_2.html`.
  1. tablet-ə letters;
  2. heart made of two capsules;
  3. D with a heart counter;
  4. blister pack;
  5. debossed tablet medallion;
  6. Dancing Script with a capsule.

  The user rejected all six ("Heçbirini bəyənmədim") and said ə looks different across fonts.
  Round 3 (7–9: DD capsule monogram, capsule speech bubble with heart, light→bold stack) is flat
  Sora, with every ə drawn as the font's own `e` rotated 180°, so it always matches the font.
  User picked **7 (DD-kapsul)** "hələlik", asked for more options (10–12: ə symbol with capsule
  bar, leaf-capsule, two-tone line heart) and said not to build the full logo package yet.
  **DD-kapsul is APPROVED.** I twice misread "başqa variantlar / fərqli tərzdə" as variations
  of DD or more symbol-plus-text layouts, and the user got angry ("AY İNSAN… TAMAMİLƏ BAŞQA
  TƏRZ"). Once something is approved, "other variants" means completely different styles.
  Round 5 (13 neon, 14 apothecary emblem with mortar, 15 sticker) uses fonts that really contain
  ə/Ə: Playfair, Cormorant, Fraunces, Dancing Script, Kaushan, Baloo 2, Lexend, Poppins.
- **Font lesson:** never trust a font's ə. Draw it as the same font's `e` rotated 180° (lowercase
  only), and lay text out only after `document.fonts.load`. Outfit's fontsource files lack a capital Ə (U+018F), so Chromium falls back to a
  thin font. Montserrat has a proper Ə, but it is rounded and looks lowercase. Fonts load lazily, so
  preload hidden glyphs before screenshots.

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
