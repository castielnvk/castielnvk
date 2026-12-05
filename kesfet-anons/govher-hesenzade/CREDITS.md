# Kəşf Et story — Gövhər Həsənzadə (air date 7 Dec 2026)

`videos/Govher_Hesenzade_Kesf_Et_story_7dekabr.mp4`: 1080×1920, 24 fps, 15 s, H.264 + AAC, about −14 LUFS.
- Design: «Partitura» (the approved template from Pərviz Mahmudov), adapted to this video.
- Music: «Pəncərəndə», sung by Elnarə Xəlilova, music by Gövhər Həsənzadə. The user chose this song.
  The excerpt is the instrumental intro, 0:00–0:15 (the vocal starts at 0:28), so no vocal separation
  was used. The groove opens at 9.0 s with the paparazzi flash burst. Source: SoundCloud upload,
  track 158403360.
- SFX are CC0, from BigSoundBank: Cassette Player Play (s0565) and Play/Pause (s0570), 8mm projector #2
  (s2824, reel motor), Pencil signature #1, Great page, Whoosh #3/#4, Trigger of Camera, Paparazzi #2,
  Pencil #1.

## Version 2: own cinematic piano arrangement (user request, 5 Dec)
`videos/Govher_Hesenzade_Kesf_Et_story_7dekabr_piano.mp4`: the user asked me to write and play the
chorus myself on piano, in a cinematic orchestral style that doesn't sound robotic.
- The chorus melody of «Pəncərəndə» (music: Gövhər Həsənzadə) was transcribed from the Demucs vocal
  stem with pYIN. Harmony: C minor, 103.36 BPM, G | Cm | Fm | A♭ | G | Cm, ending on a rolled Cm chord.
- The arrangement is in `music/compose.py`, written as MIDI:
  - piano melody, with octave doubling on the hook;
  - rolling left-hand arpeggios, humanised timing and velocity, and pedalling;
  - strings, cello and bass with CC11 swells; horns on the hook;
  - a timpani roll into the hook, which lands at 9.0 s with the paparazzi flashes.
- Instruments: FreePats Upright Piano KW (CC0) and FluidR3_GM (MIT) strings, horn and timpani.
  Rendered with fluidsynth; synthetic hall reverb added in `bounce.py`. No vocals were used.
