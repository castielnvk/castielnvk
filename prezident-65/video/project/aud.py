import subprocess
S="new/xbutju6_a.mp4"
f=("[0:a]atrim=99.9:114.3,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=14.1:d=0.3,adelay=3550:all=1[a];"
"[0:a]atrim=785.98:792.15,asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st=5.9:d=0.27,adelay=20000:all=1[b];"
"[0:a]atrim=995.45:997.5,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=1.8:d=0.25,adelay=31450:all=1[c];"
"[a][b][c]amix=3:normalize=0,aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,equalizer=f=3000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=150,loudnorm=I=-15:TP=-2,aresample=48000,apad=whole_dur=37.4,asplit[v][k];"
"[1:a]atrim=8.9:46.3,asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,volume=-7dB,afade=t=in:d=0.6,afade=t=out:st=35:d=2.4[m];"
"[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=600[md];"
"sine=f=48:d=1.8,afade=t=out:d=1.8,volume=0.9,aformat=sample_rates=48000:channel_layouts=stereo,asplit[s1][s2];[s1]adelay=18080:all=1[b1];[s2]adelay=33560:all=1[b2];"
"[v][md][b1][b2]amix=4:normalize=0,alimiter=limit=0.84,atrim=0:37.4[o]")
subprocess.run(["ffmpeg","-v","error","-y","-i",S,"-i","mus/Five%20Armies.mp3","-filter_complex",f,"-map","[o]","mix.wav"],check=True)
