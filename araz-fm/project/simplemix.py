"""Simple mix: natural voice on top, music underneath at a steady low level, no compression or limiting."""
import json, subprocess, numpy as np, soundfile as sf
D='/tmp/claude-0/s/941751227324/scratchpad/araz4'; SR=48000; TOTAL=63.5; N=int(SR*TOTAL)
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(path):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    return float(json.loads(o[o.rindex('{'):o.rindex('}')+1])['input_i'])
# voice: untouched except removing rumble; 0.6 s lead
ff('-i',f'{D}/src/a.m4a','-af',f"aresample=48000,pan=stereo|c0=0.5*c0+0.5*c1|c1=0.5*c0+0.5*c1,highpass=f=70,adelay=600|600,apad=whole_dur={TOTAL}",'-t',str(TOTAL),f'{D}/s_vo.wav')
vo,_=sf.read(f'{D}/s_vo.wav'); mu,_=sf.read(f'{D}/m_mus_raw.wav')   # m_mus_raw = slow-intro music edit
vo=np.pad(vo[:N],((0,max(0,N-len(vo))),(0,0))); mu=np.pad(mu[:N],((0,max(0,N-len(mu))),(0,0)))
# set levels: voice -16 LUFS, music 14 dB under the voice (steady)
gv=10**((-16-lufs(f'{D}/s_vo.wav'))/20); gm=10**((-30-lufs(f'{D}/m_mus_raw.wav'))/20)
mix=vo*gv+mu*gm
pk=np.max(np.abs(mix)); g=min(1.0,0.89/pk)   # keep peaks at about -1 dB without a limiter
sf.write(f'{D}/mix7.wav',(mix*g).astype(np.float32),SR)
print('peak before',round(20*np.log10(pk),2),'dB, extra gain',round(20*np.log10(g),2),'dB, final LUFS',round(lufs(f'{D}/mix7.wav'),1))
