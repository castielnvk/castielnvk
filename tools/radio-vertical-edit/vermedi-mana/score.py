import wave,numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
w=wave.open('a16.wav'); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel("large-v3",device="cpu",compute_type="int8",cpu_threads=4); tk=Tokenizer(m.hf_tokenizer,True,task="transcribe",language="az")
T=[(72.8,75.8,["Hə, sən ardın gətir.","Ey, sən ardın gətir.","Həyə, sən ardını gətir.","Ey, sən adın gətir.","Hey, sən ardını gətir."]),
(77.7,80.4,["Qəşəng, Gilavarla da bir sına.","Qəşəng, Gilavarla da bir sınaq.","Qəşəng, Gilavarda bir sına.","Qəşəng, Gilavarla da bir sınan.","Qəşəng Gilavarla da bir sınav."]),
(83.4,85.4,["Bəh-bəh, O to go var.","Bəh-bəh, otu qovar.","Bəh-bəh, onu qovar.","Bəh-bəh-bəh.","Bəh-bəh, atı qovar."]),
(85.2,87.9,["Yenə apar O to go-da bir kofe içsinlər.","Kişini apar O to go-da bir kofe içsinlər.","Günə apar O to go-da bir kofe içsinlər.","Gedin apar O to go-da bir kofe içsinlər.","Onu apar O to go-da bir kofe içsinlər.","Çinə apar O to go-da bir kofe içsinlər.","Qıza apar O to go-da bir kofe içsinlər."]),
(87.8,89.0,["Bir söhbət eləsinlər.","Bir söhbət eləyər.","Bir söhbət eləyək.","Bir söhbət eləyir."]),
(89.0,93.1,["Sonra bax gör, hə, nə qalır orda.","Sonra bax gör, hələ nə qalır orda.","Sonra bax gör, daha nə qalır orda.","Sonra bax gör, heç nə qalır orda.","Sonra bax gör, halı nə qalır orda.","Sonra bax gör, hay nə qalır orda."]),
(100.7,103.2,["Aləmi qatıb bir-birinə Məzahir dayı.","Aləmi qatdın bir-birinə, Məzahir dayı.","Aləmi qatır bir-birinə Məzahir dayı.","Aləmi qatdı bir-birinə Məzahir dayı."]),
(103.1,104.8,["Efirlərdə söz oxunur verilir.","Efirlərdə saz oxunur verilir.","Efirlərdə saz çalan verilir.","Efirlərdə sizə olan verilir.","Efirlərdə söz-söhbət verilir.","Efirlərdə sizə oğlan verilir.","Efirlərdən qız, oğlan verilir.","Efirlərdə qız oğlana verilir."]),
(105.2,107.0,["Qayıdaq yenə də öz ampluamıza.","Qayıdaq yenə də öz mövzumuza.","Qayıdaq yenə də öz obrazımıza."])]
import ctranslate2
for t0,t1,C in T:
    f=m.feature_extractor(a[int(t0*16000):int(t1*16000)]); f=np.pad(f,((0,0),(0,max(0,3000-f.shape[1]))))[:,:3000]; e=m.encode(f); r=[]
    for c in C:
        tt=tk.encode(' '+c); x=m.model.align(e,tk.sot_sequence,[tt],int((t1-t0)*100))[0]; r.append((round(float(np.log(np.array(x.text_token_probs)+1e-9).sum()),1),c))
    print(t0,*sorted(r,reverse=True),sep='\n   ',flush=True)
