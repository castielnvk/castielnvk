import wave,numpy as np,json
from faster_whisper import WhisperModel
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4)
wf=wave.open('a16.wav');aud=np.frombuffer(wf.readframes(wf.getnframes()),np.int16).astype(np.float32)/32768
pr="Radio Araz FM, 100% Səhər Şousu. Mövzu: Səhərlər sizi ən tez nə əsəbiləşdirir? Dinləyici Şəfəq xanım zəng edir. Səhər-səhər ot çəkirdim, üstüm toza batdı. Qonşum Sara xanım burnunun ucunda salamımı aldı. Məzahir dayı. Sabirabad."
out=[]
segs,_=m.transcribe(aud,language="az",word_timestamps=True,beam_size=5,initial_prompt=pr,condition_on_previous_text=False)
for x in segs:
    out.append({'p':True,'s':x.start,'e':x.end,'t':x.text,'w':[(w.start,w.end,w.word) for w in x.words]})
    print(f"P {x.start:7.2f}-{x.end:7.2f} {x.text}",flush=True)
json.dump(out,open('trC.json','w'),ensure_ascii=False)
