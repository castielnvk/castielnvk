# Rəşid Behbudov — «Mahnını tanı» (Instagram carousel game, 14.12.2026), version 4: vintage radio

The user picked design B, the vintage radio, from `design-previews/`. Videos are `video/rashid-behbudov-radio_NN.mp4`, rendered with
`PAGE=slide_b.html node anim.js`. On a cream wall sits an Araz-teal 1950s radio: his photo is in the speaker,
which pulses with the bass. The answer options are stations on the glowing tuning dial; the needle searches and
then locks onto the right one at the reveal. The countdown is on the left knob, and a magic-eye tuning indicator reacts to the audio.
`slide.html` is the earlier neon design (A).

Eight 1080×1350 MP4s, posted in order as one carousel:

1. Cover (7 s): "Rəşid Behbudovu tanıyırsan? 6 mahnı · 6 saniyə". Song: «Küçələrə su səpmişəm».
2–7. Six questions (10 s each), getting harder. A radio-tuning burst, a 6 s excerpt with a countdown, then the
   answer lights up at 6.6 s. The excerpts are cut so that he sings the title right as the answer appears.
   Songs: Ayrılıq, Dağlar qızı Reyhan, «Arşın mal alan» (film question), Lalələr, Ana (instrumental intro), Gəlmədin.
   Each reveal adds a verified fact.
8. Score card (8 s) and a call to action. The red tuning needle, which moves across a continuous radio dial
   through all slides, stops at Araz 103.3.

Timer: a large countdown badge (6→1, it turns red for the last seconds) above the record, plus the arc around the record and a bar above the options.
Record label: a different archive photo on each slide (1956 and 1954 portraits, Balaş in «Sevil», a photo with Bülbül, the 2015 stamp, the statue, the 1996 stamp); the final slide cycles through all of them. Photos are from Wikimedia Commons: public domain, except the statue (Rəcəb Həsənbəyov, CC BY-SA 4.0).

Design: a spinning record with his portrait on the label, ringed by audio-reactive bars computed from the real
song (FFT). Araz teal with gold and neon accents.

Audio sources (Internet Archive): `RashidBeibutovHits`, and
`lp_caucasian-folk-songs-and-dances-volume_rashid-behbudov-orchestra-of-folk-instr` (a 1955 LP).
«Küçələrə su səpmişəm» is from Wikimedia Commons. The song files are not committed. Download them into
`project/songs/` (names as in `plan.json`), then run `python3 make_audio.py plan.json` and `node anim.js`.
The user authorised finding the songs online. Instagram may mute or flag copyrighted recordings, so use
Araz FM's licensed copies if that happens.
