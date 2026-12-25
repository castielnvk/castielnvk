"""v3 səs: ElevenLabs səsi (audio/voice.mp3) + fortepiano (Mixkit 599, qalxma 24.87 s = videoda 13.15 s) + real fişəng səsləri -> mix.wav"""
import os, numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfilt
SR, DUR, V, CUT = 48000, 18.3, .75, 13.15
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio'))
N = int(SR*DUR); T = np.arange(N)/SR; rng = np.random.default_rng(4)
def load(n, s=0., d=None):
    y, _ = librosa.load(n, sr=SR, mono=False, offset=s, duration=d); y = np.atleast_2d(y); return (np.vstack([y, y]) if len(y) == 1 else y).T
def put(o, y, at, g=1., pan=0.):
    i = int(at*SR); y = y[:max(0, N-i)]; o[i:i+len(y), 0] += y[:, 0]*g*(1-pan); o[i:i+len(y), 1] += y[:, 1]*g*(1+pan)
def lev(y, db):
    h = int(.05*SR); return y/(max(np.sqrt(np.mean(y[k:k+h]**2)) for k in range(0, max(1, len(y)-h), h//2))+1e-9)*10**(db/20)
def fd(y, a, c):
    t = np.arange(len(y))/SR; return y*np.clip(np.minimum(t/a, (len(y)/SR-t)/c), 0, 1)[:, None]
db = lambda v: 10**(v/20)
voice = np.zeros((N, 2)); v = load('voice.mp3'); v = sosfilt(butter(2, 75, 'hp', fs=SR, output='sos'), v, axis=0)
v = fd(v, .01, .1); v = v/np.sqrt(np.mean(v**2))*db(-20); put(voice, v, V)
# musiqi: sakit yerləri yüngül qaldır, səs danışanda azalt, fişəngdə aç
m = load('m599.mp3', 24.87-CUT, DUR); mm = np.zeros((N, 2)); mm[:len(m)] = m[:N]
r = np.sqrt(np.convolve((mm**2).mean(1), np.ones(SR)/SR, 'same'))+1e-5; ride = np.clip((.07/r)**.55, .3, 3.2)
env = np.interp(T, [0, .25, .7, 1.0, 12.9, 13.15, 14.7, 15.3, 17, 18.25], [0, 1, 1, .62, .62, .85, .85, 1.1, 1.1, 0]); mm *= (ride*env)[:, None]*db(-3.5)
# real səslər
fx = np.zeros((N, 2)); R = -25.
put(fx, fd(lev(load('f3106.mp3', 1., 1.0), R-6), .1, .4), 10.98-.35)            # süfrədə qığılcım
for n, at, g in [('f1689.mp3', 13.15, 6), ('f3103.mp3', 13.9, 1), ('f2990.mp3', 14.75, 2), ('f2989.mp3', 15.5, 2), ('f1689.mp3', 16.25, 3), ('f3103.mp3', 17.0, 0)]:
    y = load(n); k = int(np.argmax(np.abs(y[:, 0]) > .3*np.abs(y[:, 0]).max())); put(fx, fd(lev(y[max(0, k-200):], R+g), .002, .6), at, 1, float(rng.uniform(-.35, .35)))
put(fx, fd(lev(load('f3106.mp3', 1., 5.), R-5), .4, 1.5), 13.3)
o = voice + mm + fx; o *= np.clip((DUR-T)/.9, 0, 1)[:, None]
sf.write('../mix.wav', o, SR, subtype='FLOAT')
R_ = lambda a, s, e: 20*np.log10(np.sqrt(np.mean(a[int(s*SR):int(e*SR)]**2))+1e-9)
for s, e in [(.8, 4.4), (4.6, 8.1), (8.4, 12.8), (13.2, 14.6), (15, 17.5)]: print(f'{s}-{e}: səs {R_(voice,s,e):.0f} musiqi {R_(mm,s,e):.0f} fişəng {R_(fx,s,e):.0f}')
