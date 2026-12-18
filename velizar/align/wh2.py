import librosa
from faster_whisper import WhisperModel
y,_=librosa.load('../src/sep/htdemucs_ft/song/vocals.wav',sr=16000,mono=True)
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
for a,b in [(35.0,38.5),(44.3,47.8),(51.5,58)]:
  for lang in ['az','tr']:
    segs,_=m.transcribe(y[int(a*16000):int(b*16000)],language=lang,word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    print(a,lang,' | '.join(' '.join(f"{w.word.strip()}@{w.start+a:.2f}" for w in s.words) for s in segs))
