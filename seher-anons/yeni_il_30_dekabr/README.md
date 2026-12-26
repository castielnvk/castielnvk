# 30 Dec New Year special (own design, not the regular template)

Run next to the usual scratch layout (`fr/`, `aud/`, `dl/`, `sfxsrc/mk/`, `fonts/`, `l100.png`, `larazw.png`):
1. frames: `ffmpeg -i clip.mp4 -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.4" -q:v 2 fr/B/%04d.jpg`
2. `python3 mixB.py` → `aud/bayram.wav`
3. `for k in 0 1 2; do node renderB.js part $k 3 & done; wait` (360 frames in ~30 s)
4. encode at 24 fps, 15 s. Fonts: Barlow Condensed 800 italic, Anton, Bangers (as in the regular template). `bayram_v1_rejected.html` (thin gold script) and `bayram_v2_rejected.html` (Lobster, candy border: "too extra") were rejected.

Music (credit required): "We Wish You a Merry Christmas" by Kevin MacLeod (incompetech.com), CC BY 4.0, from 114.14 s.
SFX (Mixkit, no credit): 584 sleigh bells, 83 gallop, 2658 wind, 1474 whoosh, 3062/871 sparkle, 939 bell hit,
3103/2990/2993/2994/2989 fireworks, 974 cheer.
