# Kapotun Sahibi — cinematic cat short (29 Nov 2026)

Personal cinematic 9:16 edit of `IMG_6958.MOV` (iPhone, 21 s, HEVC HLG HDR, 60 fps, vertical).
Not an Araz FM programme, so no logos.

- `Kapotun_Sahibi_cinematic_9x16.mp4`: 1080×1920, 24 fps, H.264 + AAC, 28.9 s, −14 LUFS / −1.5 dBTP
- `Kapotun_Sahibi_cover.jpg`: 1080×1920 cover; text sits inside the centre square
- `project/`: `music.py` (original synthesized score + SFX → `score.wav`), `render.sh` (edit, grade, titles, mix)

Pipeline: HLG→SDR (zscale + hable) → vidstab → 60p conformed to 24p as real slow motion (1.6–2.5×)
→ grade (S-curve, teal shadows / warm highlights, warm halation, vignette, fine grain) → 150 px letterbox.

Shot list (source time → speed): 0.00–1.90 ×2.5 stretch · 1.90–3.30 ×2.0 stare · black title card ·
3.50–6.40 ×1.6 approach · 9.90–11.80 ×2.5 eye close-up · 11.80–12.70 ×1.0 lens pass ·
12.70–13.60 ×2.5 stare · 18.00–21.05 ×1.6 walks away → fade.

Gotchas: `eq`, and `blend` at 16-bit, corrupt gbrp16 frames (magenta cast, solarized edges).
Run `eq` in YUV, and halation in 8-bit gbrp.

## v2 — ambience only (user: "Remove the song. Only environment sound")
`Kapotun_Sahibi_cinematic_9x16_v2_ambience.mp4`: same picture, no score and no SFX. Audio is the
original phone ambience (0–21.05 s, then 1–11 s crossfaded over 1.5 s), high-pass 60 Hz, fades,
−20 LUFS / −2 dBTP (not pushed to −14, to avoid boosting hiss):
`[0:a:0]atrim=0:21.05[x];[1:a:0]atrim=1:11,asetpts=PTS-STARTPTS[y];[x][y]acrossfade=d=1.5:c1=qsin:c2=qsin,...`
