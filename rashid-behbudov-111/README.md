# Rəşid Behbudov — 111 il (Instagram carousel, 14.12.2026), version 2

A seamless panorama, 10 × 1080 = 10800 × 1350 px, in Araz teal (#095d6a, sampled from the logo). One sound
wave, a musical staff with a chapter "note" per slide, the film strip (slides 3→4), the tour route (4→5)
and a vinyl record split across slides 5|6 tie the slides together when swiped.

- `video/`: 10 MP4s (1080×1350, H.264 + AAC, 8 s each). These are the main deliverable: post them in order as one
  carousel. Each video carries the next 8 s of the song «Küçələrə su səpmişəm» (performed by Behbudov), so
  swiping continues the song. Instagram's in-app music isn't available in Azerbaijan.
- `slides/`: the same 10 slides as still PNGs (fallback).
- `caption.md`: Instagram caption, including the song and photo credits.
- `project/`: `python3 build.py pano.html` → `node render.js` (still) / `node anim.js` (videos). Audio was cut
  from 0.7 s in 8 s steps, after loudnorm to -14 LUFS.

Rights: the audio is from Wikimedia Commons, tagged PD (folk song). The tag covers the song, not necessarily
this recording, so Araz FM can swap in its own licensed copy if preferred.
Sources for the facts: az/en Wikipedia, preslib.az. Disputed facts (number of languages, 1966 vs 1968) were avoided or noted.
