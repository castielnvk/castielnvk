"""Gemini-nin öz səsi (kəsimlərə uyğun) + möhür və keçid səsləri -> mix.wav"""
import json, os, numpy as np, librosa, soundfile as sf, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000
subprocess.run(['ffmpeg','-v','error','-y','-i','src/sehne-1-2.mp4','-ar',str(SR),'-ac','2','audio/orig.wav'], check=True)
o, _ = sf.read('audio/orig.wav'); seg = json.load(open('edl.json'))['seg']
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
st = ld('stamp.wav'); k = int(np.argmax(np.abs(st[:, 0]) > .5)); pre = min(k, int(.05*SR))
for at in (3.12, 7.55, 17.1): put(st[k-pre:], at+.09-pre/SR, .62)
wh = ld('whoosh-short.wav'); p = int(np.argmax(np.abs(wh).max(1)))/SR
for at in (3.8, 4.73, 9.65): put(wh, max(0, at-min(p, .3)), .22)
sf.write('mix.wav', out[:int(D*SR)], SR, subtype='FLOAT'); print('san', round(D, 2), [tuple(round(float(v), 2) for v in s) for s in starts])
