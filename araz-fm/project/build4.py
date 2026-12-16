"""Araz FM reel v3: HappyWan shots + earlier shots, timed to the 45s voiceover."""
import subprocess, os
D = '/tmp/claude-0/s/941751227324/scratchpad/araz4'
A2 = '/tmp/claude-0/s/941751227324/scratchpad/araz2'
os.chdir(D); os.makedirs('seg', exist_ok=True)
FPS = 24
FIT = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
VHS = ("scale=540:960:flags=bilinear,scale=1080:1920:flags=bicubic,rgbashift=rh=3:bh=-3,"
       "eq=saturation=0.72:contrast=0.97,curves=all='0/0.05 0.5/0.48 1/0.93',"
       "colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.02,noise=alls=13:allf=t+u,vignette=PI/4.2")
MOD = "eq=contrast=1.04:saturation=1.05,colorbalance=rs=0.02:bs=-0.02,noise=alls=4:allf=t,vignette=PI/5"
HW = '/tmp/claude-0/s/941751227324/scratchpad/araz3/src/hw.mov'; V1 = f'{A2}/src/v1.mp4'; V3 = f'{A2}/src/v3.mp4'

# (name, source, src_start, src_end, timeline_end, look, extra)
plan = [
    ('s00', HW, 0.0, 3.1, 4.64, MOD, 'fade=t=in:st=0:d=0.3'),
    ('s01', V1, 0.0, 6.53, 11.88, VHS, 'fade=t=in:st=0:d=0.15:color=white'),
    ('s02', HW, 3.1, 8.07, 17.14, VHS, ''),
    ('s03', V1, 6.5, 10.0, 21.5, VHS, ''),
    ('s04', HW, 8.1, 12.0, 25.6, VHS, ''),
    ('s05', V3, 2.4, 5.14, 29.0, VHS, ''),
    ('s06', HW, 12.07, 17.0, 37.56, VHS, 'END_WHITE'),
    ('s07', HW, 1.4, 3.1, 41.0, MOD, 'fade=t=in:st=0:d=0.35:color=white'),
    ('s08', HW, 17.05, 18.2, 43.1, MOD, ''),
    ('s09', HW, 24.1, 26.0, 46.9, MOD, ''),
    ('s10', HW, 26.03, 27.0, 49.2, MOD, ''),
    ('s11', HW, 27.0, 30.08, 54.0, MOD, 'END_BLACK'),
]
t0 = 0.0; f0 = 0
names = []
for name, src, a, b, tend, look, extra in plan:
    f1 = round(tend * FPS); nfr = f1 - f0; dur = nfr / FPS
    k = dur / (b - a)
    ex = extra
    if extra == 'END_WHITE': ex = f'fade=t=out:st={dur-0.2:.3f}:d=0.2:color=white'
    if extra == 'END_BLACK': ex = f'fade=t=out:st={dur-0.5:.3f}:d=0.5'
    chain = f"[0:v:0]trim={a}:{b},setpts=(PTS-STARTPTS)*{k:.5f},fps={FPS},{FIT},{look}" + (f",{ex}" if ex else '') + ",tpad=stop_mode=clone:stop_duration=2[o]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', chain, '-map', '[o]', '-frames:v', str(nfr),
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an', f'seg/{name}.mp4'], check=True)
    print(name, f0 / FPS, f1 / FPS, f'speed x{1/k:.2f}')
    names.append(name); f0 = f1

# end card: last HappyWan frame (Murad + photo), blurred and dark
TOTAL = 63.5; nfr = round(TOTAL * FPS) - f0
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.15', '-i', HW, '-frames:v', '1', 'seg/last.png'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', 'seg/last.png', '-filter_complex',
                f"[0:v]{FIT},gblur=sigma=22,eq=brightness=-0.30:saturation=0.55,vignette=PI/3.5,fps={FPS},fade=t=in:st=0:d=0.8,fade=t=out:st={nfr/FPS-1.0:.2f}:d=1.0[o]",
                '-map', '[o]', '-frames:v', str(nfr), '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), 'seg/s12.mp4'], check=True)
names.append('s12')
open('seg/list.txt', 'w').write(''.join(f"file '{n}.mp4'\n" for n in names))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'seg/list.txt', '-c', 'copy', 'seg/base.mp4'], check=True)

# overlays: scanlines on the 1989 section, subtitles, logo
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'seg/base.mp4', '-i', f'{A2}/scan.png', '-loop', '1', '-i', f'{A2}/logo_c.png', '-filter_complex',
    "[0:v][1:v]overlay=0:0:enable='between(t,4.64,37.56)'[a];"
    "[2:v]format=rgba,fade=t=in:st=58.2:d=0.9:alpha=1,fade=t=out:st=62.6:d=0.8:alpha=1[lg];"
    "[a][lg]overlay=(W-w)/2:860:shortest=1:enable='gte(t,58.2)'[b];"
    f"[b]subtitles=subs4.ass:fontsdir={A2}/fonts[v]",
    '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-t', str(TOTAL), 'seg/video.mp4'], check=True)

# voice: human read, 0.6s lead, cleanup
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'src/a.m4a', '-af',
    f"aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,afftdn=nf=-30,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=4500:t=q:w=1:g=2,acompressor=threshold=-22dB:ratio=3:attack=8:release=180:makeup=2,adelay=600|600,apad=whole_dur={TOTAL}",
    '-t', str(TOTAL), 'vo4.wav'], check=True)

# music: user's track, offset so its 81.05s hit lands on "qovuşdurdu" (T=52.16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'vo4.wav', '-i', 'src/b.mp3', '-i', 'fx4.wav', '-filter_complex',
    "[0:a]asplit=2[vo][sc];"
    f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start=28.89,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=1.5,afade=t=out:st={TOTAL-2.0}:d=2.0,volume=0.7[m];"
    "[m][sc]sidechaincompress=threshold=0.035:ratio=4:attack=30:release=650:makeup=1[md];"
    "[2:a]volume=0.5[fx];[vo]volume=1.3[v2];"
    "[v2][md][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]",
    '-map', '[out]', '-c:a', 'pcm_s16le', '-t', str(TOTAL), 'mix4.wav'], check=True)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'seg/video.mp4', '-i', 'mix4.wav', '-map', '0:v', '-map', '1:a',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-shortest', 'araz_fm_31dekabr_v4.mp4'], check=True)
print('done')
