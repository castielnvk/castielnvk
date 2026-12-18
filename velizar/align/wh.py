import json, sys, librosa
from faster_whisper import WhisperModel
y,_=librosa.load('../src/sep/htdemucs_ft/song/vocals.wav',sr=16000,mono=True)
m=WhisperModel('large-v3',device='cpu',compute_type='int8')
P="Dosta güvəndim, inandım, bunlar boş yerə gəlmir başıma. Sevdim, düşdüm bəlaya, başıma gələnlər vay vay vay."
for lang in ['az','tr']:
  segs,_=m.transcribe(y,language=lang,initial_prompt=P,word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
  print('==',lang)
  for s in segs:
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}")
    print('   ',' '.join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words))
