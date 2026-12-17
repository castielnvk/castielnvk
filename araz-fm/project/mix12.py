"""Cinematic mix: dark music under 1989, riser + double trailer impact on the 1989->today cut,
full music section for the modern part. Voice on top (no compression on voice/music)."""
import json, subprocess, numpy as np, soundfile as sf
D='/tmp/claude-0/s/941751227324/scratchpad/araz4'; SFX='/tmp/claude-0/s/941751227324/scratchpad/sfx_dl'
SR=48000; TOTAL=64.7; N=int(SR*TOTAL); CUT=37.56
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def load(p):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).reshape(-1,2).astype(np.float64)
def lufs_arr(x):
    sf.write(f'{D}/_tmp.wav',x.astype(np.float32),SR)
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f'{D}/_tmp.wav','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    return float(json.loads(o[o.rindex('{'):o.rindex('}')+1])['input_i'])
def place(buf,x,t0,g_db):
    i=int(t0*SR); j=min(N,i+len(x)); buf[i:j]+=x[:j-i]*10**(g_db/20)

# music: "Sadness to Uplifting" from 13.83 s so its uplifting downbeat (51.39) lands on the 1989 -> today cut
d=load(f'{D}/src/d.mp3'); mus=d[int(13.83*SR):int(13.83*SR)+N]
mus=np.pad(mus,((0,max(0,N-len(mus))),(0,0)))
t=np.arange(N)/SR
env=np.clip(t/2.0,0,1)*np.clip((TOTAL-t)/2.5,0,1)
env[t<CUT]*=10**(4/20)          # lift the quiet sad part so it is felt under the voice
mus*=env[:,None]

vo0=load(f'{D}/s_vo.wav'); g0=int(53.2*SR)
vo=np.vstack([vo0[:g0],np.zeros((int(1.2*SR),2)),vo0[g0:]])[:N]   # 1.2 s pause after "qovuşdurdu"; vo=np.pad(vo,((0,max(0,N-len(vo))),(0,0)))
vo*=10**((-20-lufs_arr(vo))/20)
mus*=10**((-25-lufs_arr(mus))/20)

fx=np.zeros((N,2))
place(fx,load(f'{SFX}/1486.mp3'),4.64-0.6,-14)        # tunnel whoosh into 1989
place(fx,load(f'{SFX}/498.mp3'),27.6,-10)             # deep heartbeat impact: the post hits the snow
place(fx,load(f'{SFX}/2918.mp3'),CUT-3.0,-4)          # trailer whoosh-impact, swells into the cut
place(fx,load(f'{SFX}/788.mp3'),CUT-2.1,-3)           # big cinematic impact on the cut
place(fx,load(f'{SFX}/2901.mp3'),59.4-1.4,-12)        # soft hit on the logo reveal
pk=np.max(np.abs(fx)); fx*=min(1,0.7/pk)

mix=vo+mus+fx; pk=np.max(np.abs(mix)); mix*=min(1.0,0.89/pk)
sf.write(f'{D}/mix12.wav',mix.astype(np.float32),SR)
print('LUFS',round(lufs_arr(mix),1),'peak dB',round(20*np.log10(np.max(np.abs(mix))),2))
m=mix.mean(1); print(' '.join(f"{x:.1f}:{20*np.log10(np.sqrt(np.mean(m[int(x*SR):int((x+0.5)*SR)]**2))+1e-9):.0f}" for x in np.arange(34,40,0.5)))
