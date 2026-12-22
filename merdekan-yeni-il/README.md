# Mərdəkan internatı — Yeni il bayramı (Reel, 21 Dec 2026)

- **Final:** `Merdekan_Internati_Yeni_Il_9x16.mp4` — 60.0 s, 1080×1920, 30 fps, H.264 + AAC, −14 LUFS.
- **Cover:** `Merdekan_Internati_Yeni_Il_cover.jpg` (1080×1920, text inside the centre 1080×1080).
- **Sources:** six iPhone clips (832×464, 60 fps) supplied by the user in the chat. They are not
  stored in the repo; `project/timeline.py` lists their upload paths.
  - c1 `b80e4dc2…` singer, wide · c2 `1b0aa26f…` dancing with the children + singer close-up
  - c3 `772d467f…` orchestra / dance circle · c4 `5b1f4526…` wide hall, elves
  - c5 `fa9f21f2…` smiling guest, dancing · c6 `6d6e80c1…` 63 s continuous orchestra take

## Edit
- **Sound:** the orchestra's live recording (c6) is the soundtrack throughout. For 27.86–35.24 s
  the singer's own live audio (c2 27.45–34.83) plays under his close-up, so the lip-sync is genuine.
  Cuts sit on the orchestra's beat (~108 BPM). SFX are soft, synthesized whooshes, a low thump on
  the title and a shutter on the final freeze. No added music.
- **Shots (output → source):** 0–4.4 c3 7.4 · 4.4 c2 8.0 · 6.6 c5 10.0 · 8.9 c6 (split, synced) ·
  13.3 c3 1.0 · 15.5 c4 17.0 · 17.8 c5 16.0 + c2 18.0 (split) · 22.3 c3 8.4 · 24.5 c6 (synced) ·
  27.9 c2 27.45 (singer) · 35.2 c6 (synced) · 39.7 c4 26.0 · 41.9 c6 (synced) · 46.5 c5 0.9 ·
  48.6 c1 0.5 · 50.8 c6 (split, synced) · 55.1 c5 20.55 → freeze photo, "Yeni iliniz mübarək!".
- **School name (user correction):** "Valideyn himayəsindən məhrum olmuş uşaqlar üçün 2 nömrəli Ümumi orta internat məktəbi" — never "Mərdəkan internatı" on screen. Shown as a two-line header and on the end card.
- **Design:** navy + gold + red taken from the hall's "Yeni iliniz mübarək" backdrop, gold
  double frame, slowly turning outline stars (like the stars hanging in the hall), Playfair Display
  Black Italic headlines, Montserrat ExtraBold labels. Transitions: star iris, flash, push, slide,
  punch-in. No logos (not an Araz FM programme).

## Rebuild
```
cd project
python3 audio.py /tmp/audio.wav
python3 render.py /tmp/video.mp4          # ~9 min on 4 CPUs
ffmpeg -i /tmp/video.mp4 -i /tmp/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out.mp4
python3 thumb.py cover.jpg
```
