"""Simple mix with the cinematic track: dark intro, full section from the fence fall, breakdown under the
modern part, big re-entry on "qovuşdurdu". Voice on top, music steady underneath, no compression."""
import json, subprocess, numpy as np, soundfile as sf
D='/tmp/claude-0/s/941751227324/scratchpad/araz4'; SR=48000; TOTAL=63.5; N=int(SR*TOTAL)
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(p):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    return float(json.loads(o[o.rindex('{'):o.rindex('}')+1])['input_i'])
S0=0.42; A=31.68; B=A+46.97; X=0.05     # music = T+0.42 until T=31.26, then music = T+47.39 (re-entry 99.55 -> T 52.16)
ff('-i',f'{D}/src/c.wav','-filter_complex',
   f"[0:a]aresample=48000,asplit=2[p][q];[p]atrim={S0}:{A+X},asetpts=PTS-STARTPTS[a1];"
   f"[q]atrim={B-X}:{B-X+TOTAL},asetpts=PTS-STARTPTS[a2];[a1][a2]acrossfade=d={2*X}:c1=tri:c2=tri,atrim=0:{TOTAL},"
   f"afade=t=in:st=0:d=1.5,afade=t=out:st={TOTAL-2.5}:d=2.5[m]",'-map','[m]',f'{D}/c_mus.wav')
gm=10**((-30-lufs(f'{D}/c_mus.wav'))/20)
vo,_=sf.read(f'{D}/s_vo.wav'); mu,_=sf.read(f'{D}/c_mus.wav')
vo=np.pad(vo[:N],((0,max(0,N-len(vo))),(0,0))); mu=np.pad(mu[:N],((0,max(0,N-len(mu))),(0,0)))
gv=10**((-16-lufs(f'{D}/s_vo.wav'))/20)
mix=vo*gv+mu*gm; pk=np.max(np.abs(mix)); g=min(1.0,0.89/pk)
sf.write(f'{D}/mix8.wav',(mix*g).astype(np.float32),SR)
print('peak',round(20*np.log10(pk),2),'gain',round(20*np.log10(g),2),'LUFS',round(lufs(f'{D}/mix8.wav'),1))
m=mu.mean(1)
print(' '.join(f"{t}:{20*np.log10(np.sqrt(np.mean(m[int(t*SR):int((t+1)*SR)]**2))+1e-9):.0f}" for t in range(0,63,3)))
