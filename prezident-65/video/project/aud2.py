import subprocess
b=60/130
v=[(99.92,103.0,1.0),(103.82,105.65,4.25),(106.32,108.47,6.35),(109.48,113.85,8.83),(785.87,786.5,18.58),(788.1,789.66,19.22),(790.42,791.02,20.88),(791.33,791.97,21.52),(995.5,997.3,60*0+24.923+.55)]
f=f"[0:a]asplit={len(v)}"+"".join(f"[i{k}]" for k in range(len(v)))+";"
for k,(a,z,t) in enumerate(v): f+=f"[i{k}]atrim={a}:{z},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={z-a-.06:.3f}:d=0.06,adelay={round(t*1000)}:all=1[o{k}];"
f+="".join(f"[o{k}]" for k in range(len(v)))+f"amix={len(v)}:normalize=0,aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=85,equalizer=f=3200:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3.5:attack=5:release=120:makeup=2,loudnorm=I=-13.5:TP=-2,aresample=48000,apad=whole_dur=32,asplit[v][k];"
f+="[1:a]atrim=39.70:67.41,asetpts=PTS-STARTPTS[m1];[1:a]atrim=85.83:90.6,asetpts=PTS-STARTPTS[m2];[m1][m2]acrossfade=d=0.02,aformat=sample_rates=48000:channel_layouts=stereo,volume='if(lt(t,14.77),-1,-1.5)':eval=frame[mm];[mm]volume=1.6,volume='if(lt(t,14.7),1.5,1)':eval=frame,afade=t=in:d=0.15[m];".replace("volume='if(lt(t,14.77),-1,-1.5)':eval=frame","anull")
f+="[m][k]sidechaincompress=threshold=0.04:ratio=3.5:attack=15:release=220[md];"
f+="sine=f=50:d=1.2,afade=t=out:d=1.2,volume=1.1,aformat=sample_rates=48000:channel_layouts=stereo,asplit[s1][s2];[s1]adelay=14770:all=1[b1];[s2]adelay=27690:all=1[b2];"
f+="anoisesrc=d=1.4:c=pink:a=0.5,highpass=f=900,afade=t=in:d=1.35:curve=exp,afade=t=out:st=1.36:d=0.04,volume=0.5,aformat=sample_rates=48000:channel_layouts=stereo,asplit[w1][w2];[w1]adelay=13370:all=1[r1];[w2]adelay=26290:all=1[r2];"
f+="[v][md][b1][b2][r1][r2]amix=6:normalize=0,alimiter=limit=0.8:level=false,atrim=0:32,afade=t=out:st=31.2:d=0.8[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","new/xbutju6_a.mp4","-i","mus/Heroic%20Age.mp3","-filter_complex",f,"-map","[o]","mix2.wav"],check=True)
