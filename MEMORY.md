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

### 7. Kadr Xarici — «Fantaziya» hamamı (15 Nov 2026)
- **What:** third Kadr Xarici documentary Reel (92.2 s), 15 AI-animated clips of the abandoned
  bathhouse today (no reconstructed past scenes were supplied) + ElevenLabs voice-over. Archived in
  `kadr-xarici-fantaziya/` (MP4, SRT, thumbnail, stems, scripts, `CREDITS.md`).
- **Approach:** two worlds — present = cold, dusty, room tone/wind/footsteps; past = warm grade, light
  bloom, water and unintelligible murmur, evoked from the same footage without inventing people.
  Hook question on frame 0 ("Bura bir vaxtlar NƏ İDİ?"), "Mənbələrə görə" numbered list, quote card,
  one warm flash per word on "işıq, su, səs, insanlar" then a hard cut to near silence, past/present
  split screen, photo-slides-out ending. Music: "Lightless Dawn" by Kevin MacLeod (CC BY 4.0).
- **No feedback yet.**

### 8. Kadr Xarici — Şamaxı zəlzələsi, 1902 (22 Nov 2026)
- Exactly 50 s, no voice-over (text is the narrator), 8 AI-colorised/animated archival clips. Archived in
  `kadr-xarici-samaxi-1902/`. Music "Dark Walk" (Kevin MacLeod, CC BY 4.0). Correction during the edit:
  end on the logo alone, no "kadr xaricində qaldı" text. The Ümmü line is shown over rubble without
  people, so no stranger is implied to be her. Music: "Dark Walk" rejected ("Mahnı uyğun deyil"); the user
  wants "çox intense dark" and supplied their own TikTok phonk track (licence unverified), used in v2
  (`Samaxi_1902_Kadr_Xarici_v2_9x16.mp4`). Then: song from its very start, never cut abruptly
  (phrase-break ending + reverb tail, video extended to 57.4 s), closing sentence written on black in an epic
  serif (Cormorant Garamond Bold) before the logo. Normalised to −14.0 LUFS.

### 9. Kadr Xarici — Berberovlar və şir Kinq (27 Dec 2026)
- 94.5 s, 12 clips (1080×1920) and voice-over from a public Google Drive folder, music supplied by the user
  (AllenGrey, "The Dark, Mysterious Music Box"). In `kadr-xarici-kinq/`. New rules: no grain in any video, logo
  top centre, Baku in the first frame. User wanted "eerie vibe", "ilk saniyədən baxmalıdır", "viral".
- 12 Dec 2026: a Heydər Əliyev memorial Reel was started and stopped by the user (usage cost); nothing was made.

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

## Kadr Xarici: Azərbaycan kosmosdan (Jan 2027, `kadr-xarici-kosmosdan/`)
- Asked for a "bomba dynamic premium" film outside the usual format; first idea (president's New Year greetings) dropped because someone had already made it and YouTube blocks downloads here. Then: "Bakı kosmosdan", "Yeni il vibeli", "Bütöv Azərbaycanı et".
- Satellite data works from this container without a key: Microsoft Planetary Computer STAC + `data/v1/item/bbox` PNGs (Landsat 1988-, Sentinel-2), NASA GIBS WMS (night lights). Output height is capped at 2048 px and the picture is then squashed: always resize back to the bbox ratio. Sentinel-2 before 2022 has no +1000 offset. Label each picture with its true year.

## Kadr Xarici: Neft Daşları (Jan 2027, `kadr-xarici-neft-daslari/`)
- Check `kadr-xarici/README.md` "Topics already published" BEFORE suggesting a topic: Səbayel and Nargin were both suggested although already made ("Kadr xaricini araşdır da").
- Prompts must be complete and paste-ready, each in its own block; never "add this to the end of every prompt" ("HAZIR PROMPTLARI YAZ"). Same for voice-over texts: resend the full text after each change.
- No `[whispers]` in voice-over scripts ("Axırda whispers olmasın, cringe olur"). Write numbers as words for ElevenLabs.
- The user does not want an opposition/political tone: no hint of neglect or blame, mention memorials and what still works.
- Clips come from Google Omni 1.2 Flash (720x1280, 24 fps); their own sound is clean ambience and usable. The new channel voice was made with ElevenLabs Voice Design.

## Kadr Xarici: Sumqayıt (Jan 2027, `kadr-xarici-sumqayit/`)
- Real footage first: only one AI clip (the milk). Old 360p web copies look right as a wide panel with feathered edges over their own dark blur; full screen only for smoke, texture, drone, satellite, AI.
- First word and first frame name the place; the milk is revealed by a push from smoke to the glass on "süd".
- `fps=` contact sheets are off by up to half a step: check exact frames with cv2 seek before fixing in-points.
- Children's graves: blur face, name and dates completely; music stops, 1.5 s silence.
- Cover: first version rejected ("Sumqayıt görünmür"): the place name was a small line over the glass. For a well-known place the name must be the largest text on the cover and readable at profile-grid size.

## Kadr Xarici: Hadrut 1930 (Jan 2027)
- User asked for a tenser, scarier film that differs from the others, with real telegram and voice, translated. Done with: everything seen through an unsteady torch mask (`torch()` in render.py), red instead of gold, black frames before blows, telegram typed in Russian with translation, the son's original interview with Azerbaijani subtitles, no music box.
- Script lesson: the first version (short broken sentences, many names) was "not understandable". Write full, connected sentences, one hero, cause and effect; say "soviet" rather than "the state"; always deliver ElevenLabs tags with the text.
- faster-whisper here cannot open files itself (PyAV mismatch): pass a numpy array.
- Feedback on v1: "Diktorun sesi biraz zeifdi". Narrator must sit clearly above the score: voice at -16 dB RMS with 3:1 compression and +2.5 dB at 3.2 kHz, music ducked 8 dB under speech. Start new mixes from these numbers.

## Kadr Xarici: Səadət sarayı (Jan 2027)
- "Shekiller ile boring olacaq": build episodes from moving real footage, photos only for portraits. "Herseyi sen axtarib tapmalisan": never ask the user to film or find anything.
- YouTube that worked on 2 Jan 2027: `yt-dlp --js-runtimes node --extractor-args "youtube:player_client=web_embedded" -f "95/94/b[height<=720]/18" -N 4`, two at a time, up to 6 tries each (empty files and bot checks clear up on retry). mweb gave 403.
- Check "historic" footage for AI pictures before use (a Mədəniyyət TV film was full of them).
- Wikimedia Commons: search API works slowly; file downloads are rate-limited, one every 8 s or more.

### Kadr Xarici ep. 10, Hitler Bakını istəyirdi (2 Jan 2027)
- Topic chosen after "Boring" on the vanishing Caspian island. What worked: a world-famous name + Baku in the first second + real footage.
- User wants AI clips that look like a bystander's phone video; these four were the best so far.
- Run `scan.py` (source ranges) BEFORE the render: it found 9 stray cuts in a minute. On covers keep the face between y 250 and 450, or the 3:4 grid crop cuts it off.
- Hadrut teaser (10.8 s, `kadr-xarici-hadrut/project/teaser.py`): premiere 4 Jan 2027, 21:00, date given by the user; ends on "Qəbirləri KİM AÇIRDI?". Awaits feedback.
