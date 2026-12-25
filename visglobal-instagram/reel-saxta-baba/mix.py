"""Gemini-nin öz səsi (kəsimlərə uyğun) + möhür və keçid səsləri -> mix.wav"""
import json, os, numpy as np, librosa, soundfile as sf, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000
subprocess.run(['ffmpeg','-v','error','-y','-i','src/sehne-1-2.mp4','-ar',str(SR),'-ac','2','audio/orig.wav'], check=True)
o, _ = sf.read('audio/orig.wav')
# məmurun Gemini səsi çıxarılır (o anda musiqi susur), yerinə ElevenLabs səsi qoyulur: (orijinalda söz, ElevenLabs-də söz, otaq əks-sədası)
of, _ = librosa.load('audio/officer.mp3', sr=SR); OF = []
def onset(y, thr=.12):
    e = np.sqrt(np.convolve(y**2, np.ones(480)/480, 'same')); i = int(np.argmax(e > thr*e.max())); j = len(e)-int(np.argmax(e[::-1] > thr*e.max())); return i/SR, j/SR
rng = np.random.default_rng(3)
for (s, e), (vs, ve), wet, rt, vol in [((2.12, 2.68), (2.66, 3.24), .05, .15, .27), ((7.2, 7.72), (5.04, 5.72), .16, .7, .32), ((16.2, 16.78), (7.78, 8.34), .05, .2, .40)]:
    i, j = int(s*SR), int(e*SR); on, off = onset(o[i:j].mean(1)); lvl = np.sqrt(np.mean(o[i+int(on*SR):i+int(off*SR)]**2))
    bed = o[i-int(.05*SR):i]; o[i:j] = np.tile(bed, (int(np.ceil((j-i)/len(bed))), 1))[:j-i]*0      # tam susma
    v = of[int(vs*SR):int(ve*SR)].copy(); f = int(.015*SR); v[:f] *= np.linspace(0, 1, f); v[-f:] *= np.linspace(1, 0, f); von, voff = onset(v)
    v *= lvl/np.sqrt(np.mean(v[int(von*SR):int(voff*SR)]**2))*vol
    n = int(rt*SR); ir = rng.standard_normal((n, 2))*np.exp(-6*np.arange(n)/n)[:, None]; ir /= np.sqrt((ir**2).sum(0))
    w = np.stack([np.convolve(v, ir[:, c]) for c in (0, 1)], 1)*wet*2; y = w; y[:len(v)] += v[:, None]
    OF.append((s+on-von, y)); print(f'köhnə {s+on:.2f}-{s+off:.2f}  yeni {s+on:.2f}-{s+on+voff-von:.2f}  səviyyə {20*np.log10(lvl):.0f}')
seg = json.load(open('edl.json'))['seg']
D = sum(b-a if k == 'p' else b for k, a, b in seg); out = np.zeros((int((D+.1)*SR), 2)); t = 0
def put(y, at, g=1.):
    i = int(at*SR); y = y[:len(out)-i]; out[i:i+len(y)] += y*g
def ld(n):
    y, _ = librosa.load('audio/'+n, sr=SR, mono=False); y = np.atleast_2d(y); y = (np.vstack([y, y]) if len(y) == 1 else y).T; return y/np.abs(y).max()
starts = []
for k, a, b in seg:
    if k == 'p':
        y = o[int(a*SR):int(b*SR)].copy(); f = int(.012*SR); w = np.linspace(0, 1, f)[:, None]; y[:f] *= w; y[-f:] *= w[::-1]; put(y, t); starts.append((a, t)); t += b-a
    else:                                        # donma: orijinal səsin qısa sönən quyruğu
        y = o[int((a-.25)*SR):int(a*SR)][::-1]*np.linspace(1, 0, int(a*SR)-int((a-.25)*SR))[:, None]**2; put(y, t, .6); t += b
for src, y in OF:                                # orijinal saniyə -> yekun saniyə
    a, t0 = [s for s in starts if s[0] <= src][-1]; put(y, src-a+t0)
st = ld('stamp.wav'); k = int(np.argmax(np.abs(st[:, 0]) > .5)); pre = min(k, int(.05*SR))
for at in (3.12, 7.55, 17.1): put(st[k-pre:], at+.09-pre/SR, .62)
wh = ld('whoosh-short.wav'); p = int(np.argmax(np.abs(wh).max(1)))/SR
for at in (3.8, 4.73, 9.65): put(wh, max(0, at-min(p, .3)), .22)
sf.write('mix.wav', out[:int(D*SR)], SR, subtype='FLOAT'); print('san', round(D, 2), [tuple(round(float(v), 2) for v in s) for s in starts])
