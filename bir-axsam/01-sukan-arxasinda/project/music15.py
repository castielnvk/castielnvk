import numpy as np,wave
w=wave.open('ref_music.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)
P=int(round(5.818*sr));J=int(8.0*sr);x=int(0.02*sr)
out=np.concatenate([a[:J],a[J-P:J-P+int(7.2*sr)]])
r=np.linspace(0,1,x)[:,None];out[J:J+x]=a[J:J+x]*(1-r)+a[J-P:J-P+x]*r
out=out[:15*sr]
o=wave.open('music15.wav','w');o.setnchannels(2);o.setsampwidth(2);o.setframerate(sr);o.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes())
