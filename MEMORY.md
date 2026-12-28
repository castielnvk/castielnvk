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

### 7. Birthday Reel — "Bir gün həyata açılan yumruq zamanla tarix yazdı" (24 Dec 2026)
- **What:** 13.5 s 9:16 greeting for the President's birthday, from a Gemini clip (baby fist → iron
  fist) and an ElevenLabs voice, both supplied by the user. In `ad-gunu-yumruq/` (MP4, cover, project).
- **User asked for:** very cinematic; the spoken words rising from *behind* the fist (cut-out); Araz
  logo top centre; a powerful *existing* track. v1 used "Five Armies" (aggressive,
  spliced, plus synth booms over the clip's piano): rejected, "Musiqi sesler o deil ele bil". v2 used "Long
  Road Ahead": rejected, "It sounds chinese" (pentatonic folk tune), "Daha sert et sonlugu". v3: the
  clip's own piano, then "Strength of the Titans" by Kevin MacLeod (CC BY 4.0, credit required) in a
  minor key with heavy drums, a held breath and a hard last blow with a light burst. No feedback yet.
- **Technical:** ISNet ONNX (`imgly/isnet-general-onnx`) gives clean hand mattes at ~1 s/frame on CPU;
  BiRefNet_lite ran out of memory. Don't let the cut-out hide descenders ("yazdı" read as "vazdı").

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

## Zeynəb Xanlarova 90th birthday (28 Dec 2026, Araz FM) — in progress
- `zeyneb-xanlarova-90/`: eight short facts in the ARAZVARI narrator's voice only (Demucs vocals, no
  jingle), archive clips and her own songs. First full version (62 s) and cover sent for review; feedback pending.
- User corrections: pop-art stickers, stripes and emoji are "childish"; they want it visually
  beautiful. Use many short facts, not one long story. Hard-edged cutouts look harsh: feather the
  edges, soften the shadow and let background light wrap round them.
- That jewel-tone version with gold frames was rejected outright ("berbad", template, ugly colours and
  motion). Never use coloured backdrops, frames, cutouts or flying letters for this user.
- New direction (`project2/`): full-bleed 9:16 zoomed archive footage, her face always centred
  (YuNet tracking), hard cuts, muted film grade, light serif type (Noto Serif Display). Heavy
  condensed type did not look premium. Never run the clean-up model on faces: it distorts them.
- Full-bleed frames were still judged ugly: the archive is too low-resolution to fill 9:16. No new
  filming is possible. Black/dark looks "depressive" for a birthday. The vintage-television idea was
  rejected outright; don't bring it back. `previews/` holds two light options awaiting a choice:
  words + voice (peach) and photo magazine (cream paper).
- User chose words + voice, but dense: no empty space, every phrase on a full collage of prints and
  moving clips, upright (never italic/cursive) type. See `previews/p4.py`, `ideya-2_kollaj.mp4`.
- The dense collage was "too mixed up"; torn paper was "super"; square video tiles looked bad. Now in
  `previews/p5.py` (`ideya-2_ciriq-vereq.mp4`): per scene one torn-edge video, one b/w print, one
  phrase on torn paper, and torn sheets sliding over as transitions. Never rip across the face.
- Colours: Araz teal from the logo (9,93,106) with pale teal and cream, requested by the user.
  Current look: `previews/p7.py` (`ideya-2_araz-kollaj.mp4`), torn video in the centre plus four torn
  prints per scene ("make more pictures"). Awaiting approval and the new narration.
- Final (28 Dec 2026, 73 s, sent, feedback pending): `final/reel.py`, `final/mix.py`, `final/cover.py`; narration
  `final/diktor.mp3`, word times `final/words.json`. The new text avoids stating the age, so no "90".
  The bed is her own songs with vocals removed (Demucs), and it drops for the January-martyrs line.
- First final: "the narrator can't be heard" (music only ~9 dB under the voice). Keep the bed about 20 dB
  under the narration, with the speech range cut out of the bed.
- Then: "the narrator is now too far in front and too raw", "use the songs from the episodes I sent, different ones,
  in between", "transitions are very bad". Version 3 (94 s, feedback pending): bed 14 dB under a warmer narrator with a
  little room; six sung phrases from the ARAZVARI MP3s in the narration's pauses (`final/tl.py`), each song's own
  music carrying on underneath; the camera glides between collages across a torn seam (no sheet covering the last).
- Then: "the narrator's voice echoes" (never add room or reverb to a narrator), "BU GÜN isn't heard in the first
  second" (the sung opening must end before the first word), "the Zeynəb title at the start looks bad" (now the full
  name, centred).
- Then: "the song at the start is cut badly". The opening is now one whole sung line («İstəsən bu canımı, al, gülən,
  sənə qurban»), and its music carries on under the narrator. Never stop a song mid-line.
- Cover, second version ("make a very interesting cover"): `final/cover2.py`, one huge tiara portrait seen through a
  wall of paper torn in layers. An oval tear looked like a memorial frame; keep tears running edge to edge.
- Cover notes: the small Araz tag "looks bad" -> the crisp white logo printed straight on the teal wall, centred at the
  top; "let it be known it is the 90th jubilee" -> large "90 il" (their wording; on the cover ONLY, never in the video) and, instead of the jubilee line, «Doğum gününüz mübarək!».
- The torn-wall cover was finally rejected ("beyənmədim"); four other directions sent as 3:4 previews
  (`final/covers.html`, `covers.js`, `previews/cover/`): classic arch portrait, giant 90, vinyl record, stamp. Choice pending.
- Then: "it must match the video". Three covers in the film's own collage language: `final/covers3.py`,
  `previews/cover/kollaj-1..3.png` (1 = giant paper 90 with portraits inside). Choice pending. A cover always shares the look of its video.
- The narrator says she is 80; she is 90 in 2026, so that line is left out.
- ok.ru, Dailymotion and SoundCloud downloads work here with yt-dlp; YouTube does not.
- `project/work` is a scratch link (source clips, mattes) and is not in the repository.
