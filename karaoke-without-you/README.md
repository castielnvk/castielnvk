# Karaoke minus (cinematic) — from the "without you" a cappella clip

Original backing track composed and synthesised from scratch (no samples, no source audio, no stock music).

- Key/harmony taken from the source clip: E♭ ↔ G♭ (G♭maj7) loop, one chord per 3.25 s bar (≈73.85 BPM).
- Structure (bars of 3.25 s): intro 0–13 s (count-in 4-3-2-1 in the last bar) · verse 1 13–39 s (piano, pad, cello, violas)
  · verse 2 39–65 s (cinematic build: spiccato strings, choir "aah", timpani, sub hits) · ending 65–83 s.
- Vocal entry: "It's…" 1.25 s after the verse downbeat (13.0 s + 1.25 s, and 39.0 s + 1.25 s), same phrasing as the clip.
- Lyrics on the karaoke video are the words shown on screen in the source clip.

Files: `out/karaoke_minus.wav` (24-bit), `out/karaoke_minus.mp3`, `out/Karaoke_Minus_9x16.mp4`.
Rebuild: `python3 project/music.py out && python3 project/video.py project/fonts out/karaoke_minus.wav out/Karaoke_Minus_9x16.mp4`
(needs numpy, scipy, soundfile, pedalboard, pyloudnorm, pillow, ffmpeg).
