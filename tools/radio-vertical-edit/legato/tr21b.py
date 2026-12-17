import wave,numpy as np,json,sys
from faster_whisper import WhisperModel
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4)
wf=wave.open(sys.argv[1]);aud=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
pr=None
segs,_=m.transcribe(aud,language="az",word_timestamps=True,beam_size=5,initial_prompt=pr,condition_on_previous_text=False)
out=[]
for x in segs:
    out.append({'s':x.start,'e':x.end,'t':x.text,'w':[(w.start,w.end,w.word) for w in x.words]}); print(f"{x.start:6.2f}-{x.end:6.2f} {x.text}",flush=True)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
