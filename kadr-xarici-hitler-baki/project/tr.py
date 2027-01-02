import numpy as np,subprocess,json
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run('ffmpeg -v error -i src/vo.mp3 -ac 1 -ar 16000 -f f32le -'.split(),capture_output=True).stdout,np.float32)
s,_=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4).transcribe(a,language='az',word_timestamps=True,beam_size=2)
W=[[w.word,round(w.start,2),round(w.end,2)] for x in s for w in x.words]; json.dump(W,open('words_raw.json','w'),ensure_ascii=False); print(' '.join(f'{w[0].strip()}@{w[1]}' for w in W))
