"""Clean re-mix of the Araz FM reel: processed voice, envelope-ducked music, minimal FX, linear loudness."""
import json, subprocess, numpy as np, soundfile as sf
D = '/tmp/claude-0/s/941751227324/scratchpad/araz4'
SR = 48000; TOTAL = 63.5; LEAD = 0.6; MUS_OFF = 28.89; N = int(SR * TOTAL)

def ff(*args): subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)
def measure(path, chain=''):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', (chain + ',' if chain else '') + 'loudnorm=print_format=json', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    return json.loads(out[out.rindex('{'):out.rindex('}') + 1])
def linnorm(src, dst, target, tp=-2.0):
    m = measure(src)
    ff('-i', src, '-af', f"loudnorm=I={target}:TP={tp}:LRA=20:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
       f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true", '-ar', str(SR), dst)

# 1) voice: clean, warm, present; gentle downward expansion in pauses instead of heavy denoise
ff('-i', f'{D}/src/a.m4a', '-af',
   "aresample=48000,pan=stereo|c0=0.5*c0+0.5*c1|c1=0.5*c0+0.5*c1,highpass=f=85,"
   "afftdn=nr=8:nf=-48:tn=1,"
   "agate=threshold=0.012:ratio=1.8:range=0.35:attack=8:release=250:knee=4,"
   "equalizer=f=220:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.4:g=2,highshelf=f=9000:g=1.5,"
   "deesser=i=0.35:m=0.5:f=0.55,"
   "acompressor=threshold=-21dB:ratio=2.8:attack=12:release=220:knee=4:makeup=1,"
   f"adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={TOTAL}", '-t', str(TOTAL), f'{D}/m_vo_raw.wav')
linnorm(f'{D}/m_vo_raw.wav', f'{D}/m_vo.wav', -16)

# 2) music: take the section, give it headroom (source is clipped/hot), soften harsh top, normalise
# slow intro first: music time = T + 0.935 until T=25.515 (just before the track's own build hits),
# then a beat-matched jump (27.955 s) so the break + hit still land on "qovuşdurdu" (music 81.05 = T 52.16)
S0 = 0.935; A = 26.45; B = A + 27.955; X = 0.03
ff('-i', f'{D}/src/b.mp3', '-filter_complex',
   f"[0:a]aresample=48000,asplit=2[p][q];"
   f"[p]atrim={S0}:{A+X},asetpts=PTS-STARTPTS[a1];"
   f"[q]atrim={B-X}:{B-X+TOTAL},asetpts=PTS-STARTPTS[a2];"
   f"[a1][a2]acrossfade=d={2*X}:c1=tri:c2=tri,atrim=0:{TOTAL},"
   f"volume=-6dB,highpass=f=30,equalizer=f=3000:t=q:w=1.5:g=-1.5,afade=t=in:st=0:d=2.5,afade=t=out:st={TOTAL-2.5}:d=2.5[m]",
   '-map', '[m]', f'{D}/m_mus_raw.wav')
linnorm(f'{D}/m_mus_raw.wav', f'{D}/m_mus.wav', -16)

vo, _ = sf.read(f'{D}/m_vo.wav'); mu, _ = sf.read(f'{D}/m_mus.wav')
vo = vo[:N]; mu = mu[:N]
if len(vo) < N: vo = np.pad(vo, ((0, N - len(vo)), (0, 0)))
if len(mu) < N: mu = np.pad(mu, ((0, N - len(mu)), (0, 0)))

# 3) smooth ducking from the voice envelope (no pumping): -12 dB under speech, -4 dB in pauses
hop = int(0.02 * SR); m = vo.mean(1)
env = np.array([np.sqrt(np.mean(m[i:i + hop] ** 2)) for i in range(0, N, hop)])
speech = 20 * np.log10(env + 1e-9) > -38
# hold speech flag 0.35 s so short gaps between words do not raise the music
hold = int(0.35 / 0.02); sp = speech.copy()
for i in np.where(speech)[0]: sp[max(0, i - 4):i + hold] = True
g_db = np.where(sp, -12.0, -4.0)
t_hop = np.arange(len(g_db)) * 0.02
g_db[(t_hop > 51.1) & (t_hop < 52.1)] = -2.0      # let the musical break breathe before "qovuşdurdu"
g_db[t_hop > 61.4] = -2.0                            # outro after the last line
# smooth: 0.25 s down, 0.6 s up
sm = np.copy(g_db)
for i in range(1, len(sm)):
    a = 0.02 / 0.25 if g_db[i] < sm[i - 1] else 0.02 / 0.6
    sm[i] = sm[i - 1] + a * (g_db[i] - sm[i - 1])
gain = np.interp(np.arange(N) / SR, t_hop, 10 ** (sm / 20))[:, None]
mu_d = mu * gain

# 4) minimal FX: only three soft accents (flashback, post hits the snow, back to today)
rng = np.random.default_rng(5); fx = np.zeros((N, 2))
def accent(t0, gain_db, length=1.6, f1=60, f2=38):
    n = int(length * SR); tt = np.arange(n) / SR
    f = f2 + (f1 - f2) * np.exp(-tt / 0.12)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.45)
    i = int(t0 * SR); j = min(N, i + n); fx[i:j] += (s[:j - i] * 10 ** (gain_db / 20))[:, None]
accent(4.64, -24); accent(27.6, -20); accent(37.56, -24)

mix = vo + mu_d + fx
sf.write(f'{D}/m_sum.wav', mix.astype(np.float32), SR)

# 5) master: gentle glue, true-peak limiter, linear loudness to -14 LUFS
ff('-i', f'{D}/m_sum.wav', '-af', "acompressor=threshold=-18dB:ratio=1.6:attack=25:release=300:knee=6,alimiter=limit=0.84:attack=5:release=60:level=false",
   f'{D}/m_glue.wav')
linnorm(f'{D}/m_glue.wav', f'{D}/mix5.wav', -14, tp=-1.5)
print(json.dumps({k: v for k, v in measure(f'{D}/mix5.wav').items() if k.startswith('input')}))
