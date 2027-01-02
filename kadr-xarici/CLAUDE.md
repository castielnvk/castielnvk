# Kadr Xarici — standing instructions for documentary Reels

Kadr Xarici is the user's **own** Azerbaijani media brand: short historical-mystery documentaries
about forgotten places and stories of Baku. It is **not** an Araz FM programme. The root `CLAUDE.md`
rules for Araz FM (radio clips, Araz logos, original-only music) do not apply here; the cloud notes
and general user preferences in `../MEMORY.md` still do. Reply to the user in Azerbaijani.

Read this file, then `README.md` (episode index and status), before starting a new episode.

## 1. What the user sends and what to deliver

**Input per episode:** 10–15 AI-animated vertical clips (720×1280 or 704×1280, 24 fps, 6–11 s each),
one ElevenLabs Azerbaijani voice-over MP3 (60–100 s), the full script with bracketed emotion tags,
and a long English brief. The logo is already in `template/brand/kadr_xarici_logo.png`.

**Always deliver, without being asked:**
1. One 1080×1920 MP4, H.264 + AAC stereo, at the clips' native 24 fps (say why if the brief asks for
   30), about −14 LUFS / −1.4 dBTP, burned-in subtitles. Keep the file under 100 MB so it can be
   committed (CRF 22, maxrate about 7.3–8.5 Mb/s).
2. A 1080×1920 **thumbnail** in the same style as the video (standing rule, 14 Nov 2026: "Həmişə
   hər videodan sonra bunu et. Stilistika eyni olsun").
3. An SRT file with exactly the burned-in subtitle timing.
4. `CREDITS.md`: music and SFX with URLs and licences, the caption credit line, and a timeline table.
5. An episode folder `kadr-xarici-<slug>/` containing the deliverables, `project/` (scripts and
   voice-over) and `stems/` (voice/music/SFX as m4a). Commit it, and add a short entry to
   `../MEMORY.md` and `README.md`.

Send the MP4, thumbnail, SRT and credits with SendUserFile. Never claim to have *listened*: say the
mix was measured and checked frame by frame, and ask the user to confirm it by ear.

## 2. Working rules (user corrections)

- **Never** put an "Sİ ilə canlandırma" / AI-generated label on the video ("SI ile canlandirma
  yazma", BUM, 14 Nov 2026).
- If you ask the user to choose between options, **wait for the answer** before starting. ("Bir
  dayan da. Mən başla dedim?", 14 Nov 2026.) When they say "Sənə buraxıram" or "do all of them",
  you may proceed on your own.
- Lead with the episode's **central question**, on screen from frame 0 and on the thumbnail. The user
  said the core of the tram film was "Bakıda tramvaylar niyə yox oldu?". Treat this as the default
  hook pattern.
- Music: **find existing licensed music online**. The Kadr Xarici briefs ask for this explicitly,
  unlike Araz FM, where only original music is allowed. Use only tracks whose licence you can verify
  (Kevin MacLeod / incompetech, CC BY 4.0, has worked). Say that attribution is required and give
  the caption line.
- Do not fabricate history, routes, maps, people, or "real archive" labels. If the footage cannot
  show something (no past scenes, no verified map), say so and solve it with grade, sound or
  typography. Never present 2002–03-style footage as the exact event the narration dates.
- The voice-over is fixed: never speed it up or cut words. Subtitles follow the script spelling; flag
  spoken differences (e.g. "yeniliydi"/"yenilik idi", "biriydi"/"biri idi", "səssizdi"/"səssizdir")
  instead of silently changing either.
- Ending text (Şamaxı 1902): first "only the logo, no text" (22 Nov 2026), then reversed on 23 Nov 2026:
  "Səs yoxdur deyə «bəzi insan hekayələri kadr xaricində qaldı» yaz. Amma fontu daha epic cinematic et." For
  films **without a narrator**, write the closing sentence on black in an epic serif (Cormorant Garamond Bold
  capitals, wide tracking, slow fade + slight scale-down, ivory lead-in, gold "KADR XARİCİNDƏ QALDI."), then the
  logo. Cinzel lacks Ə/ə; Cormorant SC shows Ə/İ as small caps when tracked — check at full size.
- **Never cut the music abruptly** ("video birdən bitməsin, mahnı pis kəsilir"): end on a phrase break and let
  it ring out (reverb tail, ~1.5–2 s) under the logo; extend the video if needed rather than chopping the song.
- Music taste (Şamaxı 1902, 23 Nov 2026): "Dark Walk" was rejected ("Mahnı uyğun deyil"); calm and
  melancholic options were not chosen. The user said "Mənə çox intense dark lazımdır" and then supplied their
  own phonk-style track ("Bunu qoy. Səsi normalize edib"). For dramatic episodes, start from **very intense,
  dark** music; offer 2–3 short previews (remux the rendered video with each mix, 720p) instead of guessing.
  If the user supplies a track, use it, normalise to about −14 LUFS, and state plainly that its licence is
  unverified.
- If the user asks for an AI disclosure ("Arxiv fotoları süni intellektlə rəngləndirilib və
  canlandırılıb"), show it small and unobtrusive (top right, 22–24 px, ~70 % opacity); otherwise never add
  an AI label (see above).
- **No film grain, ever** (27 Dec 2026: "Graini yığışdır bütün videolardan. Quality-ni salır aşağı"). Only an
  invisible 1/255 dither against banding. This overrides any older grain value in this file or old scripts.
- **After a silence, music must return for a reason and without a jump** (Kinq, 27 Dec 2026: "sakitlikdən sonra musiqi
  mənasız başlayır, skaçoka oxşayır"): let it ring out into the silence, bring the same theme back quietly, change to
  an intense passage only on a story hit and beat-aligned; slow, shallow ducking (≤5 dB); measure 0.5 s levels.
- **Watermark logo: top centre** ("Kadr xarici logosunu center-dən qoy", 27 Dec 2026), 264 px at y=148.
- **If the story is in Baku, the first frame must show Baku** ("İlk kadrı … qoy. Çünki Bakıdır", 27 Dec 2026).
- The user can get music from **Envato**: suggest 3–5 search terms as soon as the voice-over is known.
- **Content ID** (28 Dec 2026): the Kinq film was blocked worldwide on YouTube although its Envato licence was valid.
  When suggesting Envato terms, say: avoid tracks marked as registered with Content ID, download the licence certificate
  at once, and upload to YouTube as Private first and wait for the copyright check before publishing anywhere.
- **Original score** is the Content-ID-proof option (user asked for it, 28 Dec 2026: "Ama robotic səslənməsin"): recorded instrument notes
  only (npm `tonejs-instrument-cello-wav`, `-violin-mp3`, `-contrabass-mp3`, `@audio-samples/piano-mp3-velocity4`; CC0 music box), human timing,
  bow changes, round robin; run `tune.py` first (several samples are out of tune). Start from `../kadr-xarici-kinq/project/score.py`.
- **Captions: always engaging, short, spoiler-free** (Jan 2027: "captionu həmişə engaging et. Çox uzun yazma. Qısa. Spoilersiz"): a hook, one question for the
  comments, few hashtags, one compact credit line. Never reveal the answer, the twist or the deaths; same for the YouTube description.
- **"Today" must look like today.** Whenever the script says a place lives, changed or exists now, search first for footage from the current or previous year and use it; older footage never stands in for the present. Do this without being asked ("Bunu sən mən demədən özün etməliydin", Jan 2027).
- **Real footage first** (1 Jan 2027: "Hər şeyi niyə AI etməliyəm ki? Real kadrlar yoxdu?", "çoxlu AI kadr uğurlu olmur. Reallıq da lazımdır"): before writing any
  AI prompt, search for real archive film, photographs, satellite images and places the user can film by phone. AI only for what cannot exist otherwise (about 2
  clips), and say which. Archive film on YouTube (Net-Film, Gosteleradiofond, AP) is not free: name the owner and the claim risk.
- **Topics that were watched most** (YouTube, 1 Jan 2027): Qəbələ radarı 531k, Qarabağ mehmanxanası 172k, ABU 153k, Nargin 71k; tram 625, BUM 1.4k. Prefer big places people
  living today remember, with a hidden story. Next episode agreed: **Sumqayıt** ("Fəhlələrə niyə pulsuz süd verirdilər?"); the island of Kumani Bank is kept for later.
- **The first sentence and the first frame must always grab attention** (1 Jan 2027: "Ssenari mətnində həmişə ilk cümlə və kadr diqqət çəkən olmalıdır"): open with the
  strangest true fact in under 8 words, no date or introduction first; the first frame shows that fact. If the story is about a well-known place, **its name is the first word** ("Mətndə ilk saniyədən Sumqayıt deyilməlidir").
  The user accepts copyright claims on archive pictures (1 Jan 2027); music must still be original.
- Watch token/usage cost: warn before any long source hunt ("Çox usage gedəcəksə buna stop", 12 Dec 2026).
- Make routine creative decisions yourself and take creative ownership, but report every
  compromise honestly in the final message.

## 3. House style — established in 3 delivered films (BUM, Tramvay v2, Fantaziya)

None of these has been explicitly approved or rejected yet, apart from the rules in §2. Keep the
**identity** below; vary the per-episode ideas (§4).

**Identity (keep):**
- Mood: mysterious, cinematic, historical, restrained. Documentary, not a music video or a CapCut
  template. No glitch, shake, particles or fake scratches; no flashy templates.
- **Type:** Playfair Display (Bold for years and hero words, Medium Italic for names, quotes and
  teasers) plus Inter (SemiBold/Bold) for subtitles and small tracked gold labels.
  Colours: ivory `(244,238,226)` and gold `(236,200,132)`, soft drop shadows, no boxes or pills.
- **Subtitles:** Inter SemiBold 70 px, ivory, centred at y≈1390, max width 950 px, line height 92.
  Key terms (years, names, places, the episode's keywords) in Inter Bold gold. Words brighten from
  42 % to 100 % as they are spoken, with a 12 px rise. Short natural phrases (2–5 words). A dark bottom
  gradient scrim; a top scrim that deepens while a title is up. Inter SemiBold 56 px (BUM) was felt
  to be too small for phones and was enlarged in Tramvay v2.
- **Editorial titles** (distinct from subtitles), top third, timed to the spoken word: small tracked
  gold label (e.g. "SOVET DÖVRÜ", "MƏNBƏLƏRƏ GÖRƏ") + big Playfair year or word (130–250 px) +
  italic gold or ivory line. Never reveal a fact before it is spoken.
- **Logo:** the supplied white PNG, unaltered, cropped to the artwork. Watermark 264 px wide, top centre
  (y 148), opacity 0.9, from frame 0; it fades as the ending starts. End card: 700 px centred on
  black, a gold hairline grows under it, and a soft synthesised low impact plays.
- **Ending (signature):** the last shot shrinks into a tilted photographic print with an ivory border
  and slides out of frame; on black, "kadr xaricində qaldı." appears word by word in Playfair Italic
  104 px, synced to the whisper, then the logo. The voice gets +1.5 dB on the whisper. Total outro
  ≤ 4 s after the last word.
- **Grade:** unify all generators. Historical: sepia/silver tone map with highlight roll-off, no grain,
  vignette 0.34. Modern: desaturated, cool, cinematic. Light 3–6 % push-ins, never aggressive.
  Gentle projector flicker only on early-cinema scenes.
- **Sound:** voice chain = highpass 70, −1.5 dB @220, +1.2 dB @3.5 k, deesser, 2:1 compression, RMS
  about −19 dBFS. Music is 10–14 dB under the voice, with 6.5 dB side-chain ducking and swells in
  pauses. SFX are low-passed (no harsh highs), placed per shot, about −30 to −44 dB. Synthesised sub
  "thumps" mark key reveals (years, the turning point, the logo). Master: +3.5 dB, then a limiter at
  0.84 → about −14.3 LUFS.
- **Pacing:** no slow intro; something visually interesting and the question in the first second.
  Change the picture every 2–4 s (cut or punch-in inside a long shot). Allow a meaningful pause before
  the main revelation (dip to black or a music drop of 0.3–1.5 s).

## 4. Per-episode creative toolbox (experiments — pick what serves the story)

| Technique | First used | Status |
|---|---|---|
| Hook question on frame 0 ("Bakıda tramvaylar NİYƏ YOX OLDU?", "Bura bir vaxtlar NƏ İDİ?") | Tramvay v2, Fantaziya | Requested by the user in spirit; default |
| Then/now split screen (past top, present bottom, gold divider, labels) | Tramvay v2, Fantaziya | Unreviewed |
| Animated counter (117 → 0 KM, 0 → 117 km on a gold line) | Tramvay | Unreviewed |
| Schematic route line (two dots + gold line, not a map) | Tramvay | Unreviewed; never invent geography |
| Shots shown as tilted photo prints ("köhnə fotolarda") | Tramvay | Unreviewed |
| Recurring sound motif (tram bell → one last strike → silence) | Tramvay | Unreviewed |
| Mid-video teaser line plus a 0.5 s music drop (around 40–45 s) | Tramvay v2 | Unreviewed |
| Two-world grade: warm "memory" (bloom, light breathing, water/murmur) vs cold dusty present, from the same footage | Fantaziya | Unreviewed |
| One warm flash and one sound layer per listed word, then a hard cut to silence | Fantaziya | Unreviewed |
| "Mənbələrə görə" numbered list (01, 02, 03) and a quote card | Fantaziya | Unreviewed |
| Light-leak transitions and a dip to black before the key year | BUM | Unreviewed |
| **No-voice mode**: text cards are the narrator (Inter 60 px at y≈1478, one idea per card, words brighten at 0.17 s/word; hero numbers/dates in Playfair at the top) — exact-length film, music chosen so its natural ending lands on the final frame | Şamaxı 1902 | Unreviewed |
| Clock tick (12:49 → 12:50) and number counter (0 → 125) as event markers with a sub impact and a light exposure flash | Şamaxı 1902 | Unreviewed |
| "Kadr xarici" reveal: show only part of a photo early, pull back at the end to reveal the person who was outside the frame | Şamaxı 1902 | Unreviewed |
| **Eerie selective grade**: hue-masked lion/skin stay gold, everything else goes cold teal with crushed blacks and red halation; strength rises with the story | Kinq | Unreviewed |
| **Two half-faces** joined on a gold line (first / second lion), also the thumbnail | Kinq | Unreviewed |
| Death shown without people: a lamp goes out; a picture freezes and loses colour, then 1.5 s of silence | Kinq | Unreviewed |
| Dark TV set in a clip switches on with the happy footage composited in its screen, push in to full-screen CRT, then the set is switched off (line → dot) as the ending in place of the photo slide | Kinq | Unreviewed |
| Music cut so the track's own last note closes the film, the splice hidden in the story's silence | Kinq | Unreviewed |
| **10 s Insta teaser** (user, 27 Dec 2026: "çox dynamic olsun, şak şak şak"): cuts on the music's beat grid, faster and faster (1 → 1/2 → 1/4 beat), punch-in + two-frame whip per cut, a camera shutter and sub hit on every cut, one big Playfair word at a time on the voice, pictures **blurred** ("çox da spoiler olmasın"; sigma ~15 px, words sharp), cuts at 1/2 beat from the start and 1/4 at the end with a rotation/offset kick (v1 was "biraz daha dinamik!!!!"), ends on the unanswered question, then the user's premiere date and hour slammed in, then the logo; never shows the outcome. `../kadr-xarici-kinq/project/teaser.py`, `tmix.py`. Whip/flash allowed in teasers only | Kinq | Unreviewed |
| **Real satellite flight** from Baku to the story's place (Sentinel-2, `getsat.py`, `mos.py`) as the hook, and the same picture with glowing roads for "the town lives" | Neft Daşları | Unreviewed |
| **One light per victim** on black water, going out one by one; lamp dies, 1.6 s silence opened in the voice track | Neft Daşları | Unreviewed |

New ideas are welcome. Keep the identity in §3, explain the idea in one line in the final message,
and record it in this table with its status.

## 5. Workflow (template in `template/`)

1. Make an episode working folder in the scratchpad. Copy in `template/*.py` and `template/tools/`,
   then add `src/c01..cNN.*` (in upload order), `src/vo.mp3` and `src/logo.png`
   (= `template/brand/kadr_xarici_logo.png`). Run `tools/setup.sh` once per container.
2. **Analyse:** `tools/contact_sheets.sh`, then look at every sheet. Note each clip's subject, era,
   motion, best seconds and AI defects (frozen people, deforming buildings). Use only clean seconds.
3. **Voice:** `python3 tools/transcribe.py "<names, dates, rare words>"` (faster-whisper large-v3),
   then `python3 tools/pauses.py`. Write `common.py`: `CHUNKS` as `"word@vo_time"` strings, with `*`
   for gold words; `PAUSES`; `SKIP_SUBS` for lines shown as a quote card; `OFF` (voice offset,
   0.15 s); `DUR`. Set word onsets after pauses to the pause end (whisper is early).
4. **Edit:** in `render.py` edit `SHOTS` (time, clip, source in-point, speed, zoom path, grade or `k`
   warm→cold, transition), `TITLES`, optional split screen and overlays, and the `END_*` times.
   Check with `python3 tools/stills.py qc/a.jpg=t1,t2,...` and look at every sheet before the full
   render.
5. **Full render** in the background (Kinq's `render.py OUT START_FRAME END_FRAME` renders 4 segments in parallel; clips are decoded on demand, so 1080×1920 sources fit in memory): `nohup python3 render.py video.mp4 &`. It takes about 20 min
   for 90 s on 4 CPUs. Never start a second process writing the same file.
6. **Audio:** write `mix.py` (music research → `dl/music`; CC0 SFX from bigsoundbank:
   `https://bigsoundbank.com/UPLOAD/flac/<id>.flac` or `/UPLOAD/bwf-en/<id>.wav`; Wikimedia Commons
   rate-limits this container). Print the per-3-second voice/music/SFX table and keep music at least
   8 dB under the voice.
7. `python3 tools/srt.py Name.srt` and `python3 thumb.py`, then look at the thumbnail.
8. `tools/finalize.sh Out.mp4`: encode, decode check, `qc/final.jpg` contact sheet, loudness. Look at
   the sheet and close-up strips of the hook and the ending.
9. Package, write the credits, commit and push, update `README.md` and `../MEMORY.md`, and send the
   files.

**Fact stories + FAKTLAR highlight** (asked 28 Dec 2026, "bundan sonra paylaşaq"): for every episode offer three 1080×1920 stories 1/3–3/3 with
facts that are **not in the film**, checked against sources; one idea each, no unnamed person's face under a named person's fact, the last one
points to the video. Same highlight cover for all episodes: `template/brand/Highlight_FAKTLAR_icon.png`. `../kadr-xarici-kinq/project/facts.py`.

Look of these stories: the label + ivory/gold headline + centred explanation layout was rejected ("Çox boring görünür. It looks cringy. I want cinematic
documentary vibe", 28 Dec 2026). Make each one a **film still**: one strong dark photograph, much empty black, one short sentence in Cormorant Garamond
Medium (ivory only, no gold, no "FAKT" label), a tiny "1 / 3" small. Under the sentence always 2–3 Inter lines (45 px) with **real, surprising
information** (names, numbers, dates): a mood line alone was not enough ("gözəldir, amma burada facts yoxdu axı, heç nə info"). A different composition per frame.

Still images: **never enlarge video frames** ("Qualitysi çox zəifdi", 28 Dec 2026; "videodan kadrlar götürməsən də olar, özün axtar tap"). Use full-size
licensed photographs and draw type at 2160×3840. Source that works from this container: search the `1aurent/unsplash-lite` dataset through
`datasets-server.huggingface.co/search`, then download from `images.unsplash.com`. Never word a stock photo as if it were the real subject.

**Story background** (asked 28 Dec 2026, for sharing the post to a story): 1080×1920 PNG, one version with "YENİ VİDEO / PAYLAŞILDI" at
y 1478–1650 and one plain; strongest image above y 440, y 450–1470 dark and soft for the post itself. `../kadr-xarici-kinq/project/story.py`.

**FIXED COVER TEMPLATE, no exceptions** ("reel coverler hamısı eyni olmalıdır, çünki loqoların yerləri fərqlənir", 2 Jan 2027): make every cover with
`template/cover.py` (`cover(top, bottom, label, line1, line2, tease, out, fonts)`). Logo always x 367, y 459, width 346; gold label, hairline, ivory line 1
(the place name, the largest text), gold line 2 (the question), italic teaser, two pictures with the dark band between. No other layout, colour (no red) or logo
size. Append the template folder to `sys.path`, don't put it first (its render.py shadows the episode's). Before delivery put the new cover beside the last ones and check the logo position.

**Reel cover** (user calls it so; "Digər coverlər kimi olmalıdır, Insta gridimə uyğun", 27 Dec 2026): always this same system,
all text inside both the 3:4 (y 240–1680) and square (y 420–1500) grid crops; use the user's exact title when given. Latest
script: `../kadr-xarici-kinq/project/thumb.py`.

**Thumbnail recipe** (`thumb.py`): past frame on top (0–1000 px), present below, a dark band at
y≈1010, logo 360 px above the title. Stack: gold tracked label (y≈706) + gold hairline, a huge
Playfair Bold hook (ivory) + gold Playfair Bold question, then an italic teaser. Keep all text
inside the centre square (profile-grid crop).

## 6. Licensed sources already used (avoid repeating a track unless it fits)

- BUM: "Echoes of Time v2". Tramvay: "Colorless Aura". Fantaziya: "Lightless Dawn". Şamaxı: "Dark Walk"
  (0:31–1:21). All are by
  Kevin MacLeod (incompetech.com), CC BY 4.0; credit required. The direct file is
  `https://incompetech.com/music/royalty-free/mp3-royaltyfree/<Title>.mp3`.
- Auditioned but not used: Despair and Triumph, Night Vigil, Ossuary 6 - Air, Stages of Grief, Dark Times, Deep Haze, Tempting Secrets, Comfortable Mystery, Long Note
  Four, Past the Edge, Dreamy Flashback, Heartbreaking, At Rest, Memory Lane, Lost Time, Time
  Passes, Sad Trio, Bittersweet.
- SFX IDs used are listed in each episode's `CREDITS.md` (projector 0065, tram 3374/3538/3539/3541,
  bell 2115, room tone 2135, footsteps 0514, water 0913/1081/1384/1386, murmur 3542/0642, wind 1714,
  whoosh 1795, and others).
- **Topics must be Azerbaijani.** The story itself has to happen in Azerbaijan (place, people, event); a link through the Caspian or the USSR is not enough. The user rejected the Caspian Sea Monster (tests in Dagestan) and the 1995 metro fire in Jan 2027: do not suggest them again.
- **Comment screenshots:** when the user sends a screenshot of a comment, answer first and at once with a paste-ready reply in a code block, even in the middle of other work, then go on. Short, polite, no argument, ends with a question, no unverified claims.

## Comment replies: tone (user's corrections, Jan 2027)
- The user is the only admin: write as "mən" ("təşəkkür edirəm"), never "biz".
- Short and natural, like a page admin: polite, not robotic, not overly warm, no grand phrases. Just the reply; don't ask the commenter for photos or stories.
- The user supports the state: nothing that reads as opposition; difficult parts belong to the Soviet period.

## Who supplies what (user, 2 Jan 2027)
- The user sends ONLY the AI clips and the narrator's voice. Everything else (real footage, archive, photos, music, sound, facts) is Claude's job: find it, don't ask for it, never suggest that the user films something.
- **Never use footage or pictures from the channel "Belə belə İşlər"** (user, 2 Jan 2027). Take portraits from museums, archives or the building's own channel.
- Before delivery scan the film for stray source cuts (`jumps.py` in the Səadət sarayı project): an old film's own cut or title card can land inside a shot.
- **AI prompts must read like real phone footage** ("çox realist olsun, sanki həqiqətən kimsə oradadır, telefonla çəkib", 3 Jan 2027): handheld eye-level phone video by a bystander, imperfect framing, shake, focus hunting,
  available light, plain colours, ordinary faces, one simple action per clip. Leave out "cinematic", "35mm", "epic", "dramatic", drone moves and perfect lighting. No phone visible in the picture. Never label such a clip as archive.
