# «Yenə» — kinematik orkestr minusu (oğlan tonu)

Original orchestral backing track, written and synthesised from scratch (no samples, no audio from the original recording).

- Original song: A minor, 85 BPM. **Minus key: E minor (5 semitones down)** for a male voice.
- Form and section start times in the minus (original song times in brackets):
  intro 0:01 · verse 1 0:23.6 (0:24.2) · verse 2 0:46.2 · chorus 1:08.8 · verse 3 1:31.4 · chorus 1:53.9 ·
  instrumental bridge 2:16.5 · bridge 2:36.3 · last chorus 2:58.9 · ending 3:21.5 → 3:33.
- Orchestration: piano, strings (pad, violins, spiccato ostinato), French-horn section, choir "aah", harp,
  cellos/contrabass, timpani, taiko, sub hits, soft risers. Own intro motif and own violin line in the bridge.
- Mix: −16 LUFS integrated, peaks ≈ −6.6 dBFS (room for the vocal).

**v2 (current): `out/Yene_minus_Em_v2.mp3`** — v1 (pure synthesis) was rejected as robotic ("It sounds robotic").
v2 = `project/minus_v2.py`: humanised MIDI (timing/velocity jitter, CC11 breathing swells, piano pedal, smooth voice leading)
rendered with sampled instruments from **MuseScore_General.sf3** (MIT licence; FluidR3 © Frank Wen, FluidR3Mono © Michael Cowgill,
MuseScore_General adaptation © S. Christian Collins) via fluidsynth, own convolution hall.
Rebuild: `apt-get install fluidsynth`, download the .sf3 from ftp.osuosl.org/pub/musescore/soundfont/MuseScore_General/,
`python3 project/minus_v2.py MuseScore_General.sf3 out/Yene_minus_Em_v2.wav -5`.

v1 files: `out/Yene_minus_Em.mp3` (320 kbps). WAV is not committed (rebuild below).
Rebuild in another key: `python3 project/minus.py out/Yene_minus.wav <semitones from A minor>`
(−5 = Em, −7 = Dm, −3 = F#m, −4 = Fm). Needs numpy, scipy, soundfile, pedalboard, pyloudnorm.
The original recording and the separated stems used for analysis are not stored in the repo (copyright).
