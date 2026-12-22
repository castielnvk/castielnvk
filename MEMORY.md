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

### 3b. «İlk dəfə "Araz"da dinlə» — song-premiere Reels (8 Nov 2026, template v3)
- **What:** recurring promo for exclusive song premieres. Each time the user sends ONLY: the
  recording MP3 (artist introduces themself, then the song), Grok AI videos (816×1104, 15 s) and the
  date. Template + rules: `ilk-defe-araz/README.md`.
- **Hard rules from the user's corrections:**
  - Texts are exactly the original promo's: date, «11:00 – 12:00», «İLK DƏFƏ», «“ARAZ”DA», «DİNLƏ»,
    plus the Araz logo bottom centre. "Özündən mətn yazma" — v2 invented name cards, «ARAZ FM
    TƏQDİM EDİR», «PREMYERA» etc. and was rejected ("Təqdim edir nədi?").
  - Length 18 s (first 18 s of the recording). Use different sections of each AI video.
  - The style may be new and cinematic, but the text content must not change.
- **v2 rejected** (gold Cormorant serif, invented texts). **v3 rejected** ("çox pisdir, qarışıqdır",
  Big Shoulders font "çox cringy", "looks so poor"). The user wants a STABLE template close to the
  original, but "fully premium" motion design, and only the best (non-glitchy) parts of the AI videos.
- v4 rejected: "premium vibe vermir, motion design 0"; then "orijinaldakı box-a oxşayır" (the
  diagonal box copied the original). **Brand colour from the user: Araz teal #095d6a** ("narıncıda
  qalmaq məcburiyyətində deyilsən").
- **v5 (current):** Araz teal, Montserrat, "cinema frame" lockup (user picked option 3 of glass /
  chips / frame), depth typography behind people (BiRefNet_lite masks), member split-screen,
  kinetic words → FLIP into lockup, rolling clock digits, person-silhouette and whip transitions,
  beat "breathing", teal shadow grade, self-synthesised soft SFX. User asked for these extras:
  sound design, teal grade, beat-reactive design, smarter cuts, automation (prepare.py).
  Previewing stills first is appreciated ("25 dəqiqə çoxdur, bəlkə bəyənmədim").
- First episode: İradə İbrahimova & Döngə — «Son Qərar», date 2 Noyabr (taken from the old
  promo, same song) → `ilk-defe-araz/episodes/2026-11-02_donge_son-qerar/`.
- Episode 2: Benay — «İndi bax», 11 Noyabr, 16 s recording ("QISA"), 2 AI clips, solo, WHITE
  background → teal rows (white outline invisible on white), kinetic centre moved down (centerY 1380)
  so faces stay clear, lighter teal grade (0.35), words synced to her own «ilk dəfə» / «Araz».
  prepare.py's song-entry detection was wrong here (fixed: drop can't precede the lockup; --words/--drop overrides).
- Episode 3: Ayan — «O tək», 13 Noyabr, 18 s; two short AI clips (5 s + 10 s, full-body, light grey
  bg). Used speed ramps (0.62–0.92×) so no segment repeats; “ARAZ”DA/DİNLƏ synced to her «Araz FM» /
  «dinləyin». A clip-end frame overrun once truncated a render — template now clamps, render.py checks.
- Episode 4: Aşıq Samirə Əliyeva — «Azərbaycan övladıyam», 16 Noyabr, 17.5 s; three 10 s clips made
  with the prompts I wrote for the user (README): push-in, saz-playing, arc. Saz-playing clip came
  out clean (used for the song section + finale); clip 3's face drifts after ~5 s (skipped). She says
  «xüsusi olaraq Araz FM-də» (no «ilk dəfə») → İLK DƏFƏ on «xüsusi», “ARAZ”DA on «Araz». The user
  now asks me for Grok prompts per poster and wants 10 s clips.
- Episode 5: Yapon — «Sən Bakısan», 18 Noyabr, 17 s; four clips (red velvet stage, white suit, rose).
  White suit made white text hard to read → configurable lower `scrim` (0.82). True peak was +0.3/+1.9
  dBTP after AAC on this hot master → render.py now does −2 dB + fast limiter (export ≈ −2 dBTP).
- Episode 6: Sivva — «Sərab», 19 Noyabr, 18 s; three clean 10 s clips, red jacket on a teal/cyan
  neon background → rows switched to WHITE (teal rows vanish on teal), grade 0.1. Rule of thumb:
  rows teal on light/neutral bg, white on dark or teal bg.
- Episode 7: Aytən Məhərrəmova — «Gecikmiş məhəbbət», 23 Noyabr, 15.8 s; a single clean 15 s clip
  (wooden veranda, red kəlağayı, slow push to close-up). Used it in order, cutting on beats with
  different framings (wide / medium / close) for a multi-camera feel; slow-mo 0.66× only at the end.
- Episode 8 (special): Zülfiyyə Xanbabayeva (Xalq artisti, «qonağımız»), 24 Noyabr, 18.9 s. NOT a
  song-premiere recording: one AI clip + a YouTube screen recording of «Bir nəfəs qədər» used only
  as background-music audio. User wanted "premium luxury", same «İLK DƏFƏ … DİNLƏ» texts, and said
  "okeyləmədən heç nə render etmə" → I showed A/B preview stills; user picked **A «Gold Couture»**
  (black + champagne gold, Playfair Display, gold masthead behind her head, glow wipes, lux frame).
  Luxury mode is opt-in in config (see README). Don't add her name unless asked (offered, no answer).
- Episode 8b: Zülfiyyə Xanbabayeva invitation, 24 Noyabr, 23.7 s (`config_devet.json`). Her own voice:
  «Sabah saat 11-də dalğalarınızı Araz FM-ə kökləyin. Gözəl anlar, səmimi söhbətlər və ən sevdiyiniz
  mahnılarla görüşənədək», then the «Bir nəfəs qədər» chorus. User asked for texts matching the voice →
  captions in her exact words (SABAH / “ARAZ”DA / GÖZƏL ANLAR / SƏMİMİ SÖHBƏTLƏR / ƏN SEVDİYİNİZ
  MAHNILARLA / GÖRÜŞƏNƏDƏK; end: 24 NOYABR · SAAT 11:00). User said the FIRST AI clip was a mistake →
  deleted (ai1); the earlier «İlk dəfə» Zülfiyyə video was built from it (asked whether to redo; no answer
  yet). "How to make it better?" → user said "do everything": letterbox→full frame, “ARAZ”DA moves behind
  her as masthead, halation + warm film look, shot variety incl. hand detail, centred end card, shimmer SFX.
  Then the user sent a replacement clip (calm, seated, hand at chin, slow push-in) → swapped in as ai3,
  same design; approved with «Ok». Open question: «anlar» vs «anılar» spelling.
- Episode 9: Zəminə — «Çox sevmişəm», 27 Noyabr (date sent separately after the files), 20.7 s (whole
  recording so no sung word is cut); four short clips (7+7+7+4 s), dark vintage room. DİNLƏ lands on
  «dinləyiciləri». Standard v5 teal treatment, white/teal rows.
- Episode 10: Melay — «Bambaşqa biri», 30 Noyabr, 17.5 s; four clips (mountains ×2, red-string set,
  night-garden desk). One mountain clip's face drifts after ~2.5 s (AI identity drift) → used only its
  first 2.5 s. User then sent a new desk clip (replace), a new mountain clip (prettier; replaced the
  drifting one) and a landscape red-string close-up (cropped to 9:16, inserted at 10.54 s). Masks: compute only the depth-shot frames (computing every frame cost 2–3× the time).
- Episode 11: Elgün & Sabina — «Canım» (duet), 1 Dekabr (date asked; user answered after preview),
  15.8 s; four clips on red studio bg (one 10 s, three 2–3.5 s); clip 4 has an internal cut + a
  white-out flare at the end → used only its two clean parts. When no date is given: build everything,
  preview with «TARİX» placeholder, ask, render on answer.
- Episode 12: Azad & Cin — «Məşdibad» (duet, upbeat), 3 Dekabr, 19.4 s; two 10 s cartoon-style
  dance clips on a disco stage. User rejected them («ağızları video boyu açılır, çox pis görünür») and
  sent two purple-bg clips → rebuilt; skipped open-mouth shouting and the spin-blur part. Watch for
  constantly open/talking mouths in AI clips (looks like fake lip-sync). DİNLƏ on «xoş dinləmələr»; drop on «Oooo Məşdibad» (9.66 s).
- Episode 13: Fərqanə Qasımova — «Bu ev dolmur», 4 Dekabr, 18.4 s; one 20 s clip that is really
  several scenes joined by ghost dissolves (plus an empty-room and a tree-occlusion stretch) → used
  only clean segments with slow-mo. Found/fixed a template bug: fpath clamped frame numbers to 361
  (15 s), so frames of longer clips showed the wrong moment.
- RULE (user, after Fərqanə): keep shots in the SOURCE clip's chronological order; jumping back and forth
  between scenes «birdən-birə keçidlər errora oxşayır». Between different scenes use a soft crossfade
  (`trans: {"type":"fade","dur":0.5}`), not hard cuts.
- Episode 14: Amir — «Sevməyə məcbur», 8 Dekabr, 20.4 s; two multi-scene clips (beach; night city/car).
  Chronological per clip, beach for the intro + song entry, one teal wipe to the night scene, fades
  inside scenes. He says no «dinlə» → DİNLƏ lands right after «Araz FM-də».
- Speed: person masks cost ~3.5 s/frame on this 4-core CPU (≈19 min/episode). User will send Mac and
  Windows specs to pick a GPU machine (Remote Control); also asked about connecting the Grok
  (xAI grok-imagine-video) API — needs an api.x.ai key via request_credential, user hasn't decided.
- Fonts lacking ə/Ə: Bodoni Moda, DM Serif, Gloock, Instrument Serif, Syne, Manrope, Outfit, Sora.
  Anton lacks all Azerbaijani capitals.
- Episode 15: İlqarə Kazımova — «İndi bilirsən», 18 Dekabr, 22.8 s (whisper heard "İlqara"; spelling
  İlqarə not yet confirmed by the user). Four clips: ai3 bokeh sweater (intro + depth rows), ai1 fur coat
  2.5 s at 0.44× under the kinetic words, teal wipe at the song entry 10.08 → ai4 night (3 scenes),
  ai2 1.8 s smile at 0.75×, ai4 front for the finale. ai1 has a tiny green dot on the wall (from the source).
- New container setup (~6 min): pip torch/torchvision (cpu index) + transformers timm kornia einops
  faster-whisper librosa playwright opencv-python-headless==4.10.0.84; render.py extracts 1-based frames
  itself (don't pre-extract with start_number 0). Masks: 449 frames ≈ 15 min at SEG_RES=512x384.
  Preview filenames are rounded to frame times (t019.21.png, not t019.20.png).
- User feedback (İlqarə v1): "Cutout pis görünür, glitchlər var". Causes and fixes (apply EVERY episode):
  1. Raw masks leave a soft dark halo round hair and flicker → run `mask_post.py` (temporal smoothing,
     smoothstep, 1 px erode) after segment.py, before rendering.
  2. Montserrat woff2 had overlapping contours → outline rows showed stray lines inside letters. Fonts
     in `fonts/` are now overlap-removed (fontTools removeOverlaps + skia-pathops). Keep them that way.
  3. A fade shows the OUTGOING shot for `dur` more seconds → make sure that tail doesn't cross a scene
     cut inside a multi-scene Grok clip (detect cuts by frame difference) or the clip's end (freeze).
- İlqarə v3/v4: the singer sent a voice note ("1-ci və 2-ci kadrı heç bəyənmədim, 3-cü və 4-cü çox gözəl,
  ancaq 3-ü və 4-ü"). v3 wrongly read the numbers as upload order. User: "o sıra deyil, hazır videonu
  atmışdım" → numbers = SHOTS AS SEEN IN THE FINISHED VIDEO. v4 uses only ai4 scene 1 (night 3/4 view)
  + scene 2 (profile, usable to src 8.7 s; hair morphs after). Too little footage → 3× slow-motion with
  ffmpeg minterpolate (mci/aobmc/bidir, scd=fdiff) saved as source/ai4_slow.mp4 — looks clean on slow
  portraits; prefer it over speed <0.5 frame repeats. Reframe cuts (punch-in on the same continuous time)
  add variety without breaking chronology.
- İlqarə v5 (final so far): the voice note was half RUSSIAN — transcribe artist notes with language auto/ru
  too, not only az. Full meaning: "1-ci (iri plan üz) və 2-ci (xəz paltoda) kadrı dəyişin, 3-cü və 4-cü
  kimi" → replace shots 1–2 with night footage, KEEP the rest. v5 = ai4 slow (scene 1 + profile) for
  0–18 s, then ai2 smile and ai4 front as in v2. Don't drop shots the artist didn't mention.
- User feedback on v5: "Kadrlarda dəhşət çox qalır" — one 15 s shot was far too long. RULE: cut every
  ~2–2.5 s on beats (e.g. 2.46, 4.42, 5.76, 7.85, 10.08, 12.28, 15.4, 17.9, 20.06). With little footage, use
  strong reframes of the same continuous time (z 1.0 ↔ 1.4–1.6, different cx/cy) joined by a 0.3 s `push`
  transition — BUT the user then said "ZOOM IN ETMƏ": no punch-ins/reframe zooms and no slow push-ins
  (z [1,1]). Get the ~2 s rhythm from cutting between different clips/scenes with 0.35 s fades instead.
- İlqarə v7 (current): user re-sent ai4 + ai2 and a NEW 15 s studio clip (ai5, same poster as ai2; scenes:
  smile 0–1.9, reclining+sunglasses 3.75–5.9, sunglasses close 8.6–9.95, walk 11.25–12.6, portrait 13.75–15;
  ghost dissolves between). Night (ai4) and studio (ai5) alternate, each in its own chronological order.
- Episode 16: Camal — «Çək gözünü məndən», 22 Dekabr, 19.2 s (speech to 7.24, song entry + wipe 7.27).
  ai1 15 s multi-scene with ghost dissolves; ai2 10 s with fast whip cuts (1.2, 2.5, 3.9, 5.2, 6.6, 8.1 s).
  Built with the new rules from the start: 14 shots alternating ai1/ai2 (each chronological), cuts on
  beats every ~1.2–2 s, 0.3 s fades, z [1,1] (no zoom), fade tails checked against dissolves/cuts.
  Crowd shots: depth off (mask would grab the crowd). Delivered without waiting for preview OK.
- User on Camal v1: "cutout çox pisdir" — low-res masks lost hair on DARK footage (text ran over his head).
  When I then removed the cutout the user said "Yox, niyə çıxarırsan!" → NEVER drop the depth effect; fix
  the masks. Fix that works: SEG_RES=1024x768 SEG_GAMMA=0.55 (brightened model input), lite model,
  ~12 s/frame; compute every 2nd frame + mask_fill.py, then mask_post.py. Check a zoomed cutout frame
  before delivering. Full BiRefNet (SEG_MODEL=ZhengPeng7/BiRefNet) is ~2× slower, not visibly better.
- Camal v3: user still disliked the cutout on the tiny full-body wide shot → don't use depth/intro rows on
  wide shots with a small person; open on a close-up / medium shot (here ai1 close face, 3× interpolated).
- Episode 17: Günay İbrahimli & Ceyhun Qala (user-confirmed spelling) — duet «Yolumu azdım», 23 Dekabr,
  22.4 s (speech to 9.22, song vocals + wipe 9.18). 4 Grok clips of ONE studio set (ai2 10 s slow push-in,
  ai1 hair-blow, ai3, ai4 light warm→blue). 16 shots, ~1.3 s (2 beats @89 bpm), each clip chronological,
  ai1 + ai2 tail slowed 3×. Opened on ai2's medium push-in. Depth only on the 8 shots with rows; persons
  fill the frame, so 1024/0.55 masks were clean.
  v2: user saw a glitch at «Ceyhun Qala» (1.8 s) — the need list skipped frames on speed≠1 shots, so some
  rendered frames had NO mask (text jumped over her face). User: "glitch olan yerdə cutout eləmə, tez ver"
  → depth off on the 3 interpolated hair shots, rows moved off faces. Need list must cover the full
  contiguous frame range of each depth shot (n±1). User finds 25 min waits too long: keep fixes fast. Need list = depth shots only, every 2nd frame (175 → ~35 min).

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
