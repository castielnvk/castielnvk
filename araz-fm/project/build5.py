"""v8 video: smooth motion-interpolated slow motion, Murad only at start and end."""
import subprocess, os, sys, math
D = '/tmp/claude-0/s/941751227324/scratchpad/araz4'; A2 = '/tmp/claude-0/s/941751227324/scratchpad/araz2'
os.chdir(D); os.makedirs('seg5', exist_ok=True)
FPS = 24
FIT = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1"
VHS = ("scale=540:960:flags=bilinear,scale=1080:1920:flags=bicubic,rgbashift=rh=3:bh=-3,"
       "eq=saturation=0.72:contrast=0.97,curves=all='0/0.05 0.5/0.48 1/0.93',"
       "colorbalance=rs=0.03:bs=-0.03:rh=0.03:bh=-0.02,noise=alls=13:allf=t+u,vignette=PI/4.2")
MOD = "eq=contrast=1.04:saturation=1.05,colorbalance=rs=0.02:bs=-0.02,noise=alls=4:allf=t,vignette=PI/5"
HW = '/tmp/claude-0/s/941751227324/scratchpad/araz3/src/hw.mov'; V1 = f'{A2}/src/v1.mp4'; V3 = f'{A2}/src/v3.mp4'
NAR = '/tmp/claude-0/s/941751227324/scratchpad/araz/src/1.mp4'
plan = [
    ('s00', HW, 0.0, 3.1, 4.64, MOD, 'fade=t=in:st=0:d=0.3'),
    ('s01', V1, 0.0, 6.53, 11.88, VHS, 'fade=t=in:st=0:d=0.15:color=white'),
    ('s02', HW, 3.1, 8.07, 17.14, VHS, ''),
    ('s03', V1, 6.5, 10.0, 21.5, VHS, ''),
    ('s04', HW, 8.1, 12.0, 25.6, VHS, ''),
    ('s05', V3, 2.4, 5.14, 29.0, VHS, ''),
    ('s06', HW, 12.07, 17.0, 37.56, VHS, 'END_WHITE'),
    ('s07', NAR, 1.0, 3.3, 41.0, MOD, 'fade=t=in:st=0:d=0.35:color=white'),
    ('s08', HW, 17.05, 18.2, 43.1, MOD, ''),
    ('s09', HW, 24.1, 26.0, 46.9, MOD, ''),
    ('s10', HW, 26.03, 27.0, 49.2, MOD, ''),
    ('s11', HW, 27.0, 30.08, 54.0, MOD, 'END_BLACK'),
]
only = set(sys.argv[1:])
f0 = 0
for name, src, a, b, tend, look, extra in plan:
    f1 = round(tend * FPS); nfr = f1 - f0; dur = nfr / FPS; f0 = f1
    if only and name not in only: continue
    k = (b - a) / dur                         # playback speed (<1 = slow motion)
    ex = extra
    if extra == 'END_WHITE': ex = f'fade=t=out:st={dur-0.2:.3f}:d=0.2:color=white'
    if extra == 'END_BLACK': ex = f'fade=t=out:st={dur-0.5:.3f}:d=0.5'
    if k < 0.97:
        # motion-compensated interpolation to 24/k fps, then stretch to 24 fps -> smooth slow motion
        target = math.ceil(FPS / k)
        timing = (f"minterpolate=fps={target}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:scd=fdiff:scd_threshold=8,"
                  f"setpts=(PTS-STARTPTS)*{target*k/FPS:.6f}/{k:.6f},fps={FPS}")
    else:
        timing = f"setpts=(PTS-STARTPTS)/{k:.6f},fps={FPS}"
    chain = f"[0:v:0]trim={a}:{b},setpts=PTS-STARTPTS,{timing},{FIT},{look}" + (f",{ex}" if ex else '') + ",tpad=stop_mode=clone:stop_duration=2[o]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', chain, '-map', '[o]', '-frames:v', str(nfr),
                    '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an', f'seg5/{name}.mp4'], check=True)
    print(name, f'speed x{k:.2f}', 'interp' if k < 0.97 else '', flush=True)
