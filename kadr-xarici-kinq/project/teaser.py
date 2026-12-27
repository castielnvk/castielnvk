"""10 s teaser: beat-cut (130 BPM), big words on the voice, no ending revealed. teaser.py OUT START END | teaser.py still OUT t1,t2"""
from render import *
B = 60 / 130.; TD = 22 * B                                  # 10.15 s
VO2 = 3.22 - 2.90                                           # second sentence is moved up by this much
b = lambda n: n * B
# start beat, clip, source, zoom, centre, look
C = [(0, 5, .55, 1.0, (.5, .6), 'e'), (2, 10, 3.35, 1.05, (.42, .41), 'e'), (3, 12, 1.4, 1.05, (.5, .45), 'e'), (4, 6, 1.0, 1.15, (.6, .4), 'e'), (5, 4, 2.6, 1.05, (.45, .45), 'e'),
     (6, 9, 2.3, 1.3, (.37, .34), 'e'), (7, 9, 2.75, 1.9, (.37, .30), 'bw'), (8, 9, .95, 1.5, (.37, .33), 'bw'), (9, 1, 1.0, 1.1, (.45, .45), 'e'), (10, 7, 5.0, 1.5, (.5, .58), 'e'),
     (11, 8, .6, 1.35, (.4, .4), 'e'), (12, 8, 2.9, 2.0, (.36, .32), 'e'), (13, 8, 6.4, 2.6, (.34, .36), 'e'),
     (14, 11, 2.7, 1.8, (.65, .62), 'e'), (14.5, 6, 2.0, 1.5, (.64, .32), 'e'), (15, 10, 6.6, 1.5, (.40, .38), 'bw'), (15.5, 2, .4, 1.4, (.7, .4), 'e'), (16, 9, 2.35, 1.5, None, 'half'),
     (16.5, 3, 2.0, 3.4, (.9, .14), 'lamp'), (16.75, 8, 3.2, 2.3, (.38, .29), 'bw'), (17, 10, 7.0, 2.6, (.38, .365), 'red'), (17.25, 12, 2.6, 1.5, (.62, .4), 'e'), (17.5, 10, 7.3, 3.6, (.47, .345), 'bw'), (17.75, 10, 7.5, 4.6, (.47, .345), 'red')]
OFFB_ = b(18); BLOOD = (232, 56, 46)
WORDS = [('BAKIDA', .10, 0), ('BİR AİLƏ', .52, 0), ('EVİNDƏ', 1.30, 0), ('ŞİR', 1.70, 1), ('SAXLAYIRDI', 1.98, 0),
         ('ŞİRİ', 2.95, 1), ('ÖLDÜRDÜLƏR', 3.20, 2), ('SONRA İSƏ', 3.82, 0), ('ONUN YERİNƏ', 4.50, 0), ('BAŞQASINI', 5.18, 1), ('GƏTİRDİLƏR', 5.72, 0)]
WORDS[5] = ('ŞİR', 2.95, 1); WORDS[6] = ('ÖLDÜRÜLDÜKDƏN', 3.20, 2)
WT = []
for i, (w, t0, k) in enumerate(WORDS):
    s = 190
    while True:
        ti = text_img(w, F_PLAYB, s, [IVORY, GOLD, BLOOD][k], shadow=.95, blur=18)
        if ti['w'] <= 940: break
        s -= 6
    WT.append((ti, t0, WORDS[i + 1][1] if i + 1 < len(WORDS) and i != 4 else (2.75 if i == 4 else 6.42)))
Q1 = text_img('Bu ailəyə', F_PLAYI, 116, IVORY, shadow=0); Q2 = text_img('NƏ OLDU?', F_PLAYB, 186, GOLD, shadow=0); SOON = text_img('TEZLİKLƏ', F_INTB, 40, IVORY, 22, shadow=0); LG = logo_img(420)
def pic(c, t, dt, n):
    _, cl, src, z, ct, m = c
    z = z * (1 + .16 * math.exp(-dt * 13) + .05 * dt / B)                                       # punch-in, then creep
    if m == 'half':
        a = eerie(view(raw(9, 2.35), z, .347, .345), .35); k = sst(np.arange(W, dtype=np.float32), W / 2 - 12, W / 2 + 12)[None, :, None]
        return a * (1 - k) + mono(view(raw(10, 6.0), z * 1.08, .372, .405), .9) * k
    y = view(raw(cl, src + dt), z, *ct)
    if m == 'e': return eerie(y, .62)
    if m == 'bw': return mono(y, 1.05)
    if m == 'red': return np.clip(lum(mono(y, 1.15))[..., None] * np.array([1.25, .10, .07], np.float32), 0, 1)
    return eerie(y, .8) * (1 - .97 * ease(dt / (B / 4)))
def tr(t, gi=0):
    if t < OFFB_ + .22:
        tt = min(t, OFFB_ - 1e-3); i = max(j for j, c in enumerate(C) if b(c[0]) <= tt + 1e-6); c = C[i]; dt = tt - b(c[0])
        fr = pic(c, tt, dt, i)
        if dt < .07 and i:                                                                    # two-frame whip: motion blur into the new picture
            k = 90 if i % 2 else 60; ker = np.ones((1, k) if i % 2 else (k, 1), np.float32) / k; fr = cv2.filter2D(fr, -1, ker, borderType=cv2.BORDER_REFLECT)
            fr = fr + (1 - fr) * (.34 if dt < .035 else .14)
        fr = fr * (1 - .42 * VIG)[..., None]
        if t < 6.45: fr = fr * (1 - .72 * np.exp(-((YY - 1300) / 170) ** 2))[..., None]
        fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
        if t >= OFFB_:
            d = t - OFFB_
            sy, sx, br = (max(1 - ease(d / .13), .004), 1., 1 + 17 * d) if d < .13 else (.004, max(1 - ease((d - .13) / .07), .01), 3.2)
            M = np.array([[sx, 0, W / 2 * (1 - sx)], [0, sy, H / 2 * (1 - sy)]], np.float32); ln = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_AREA) * br
            if d >= .08: cv2.ellipse(ln, (W // 2, H // 2), (max(int(W / 2 * sx), 5), 4), 0, 0, 360, (1, 1, 1), -1, cv2.LINE_AA)
            return np.clip(ln + cv2.resize(cv2.GaussianBlur(cv2.resize(ln, (W // 4, H // 4)), (0, 0), 7), (W, H)) * .8, 0, 1)
        for ti, a, z in WT:
            if a <= t < z:
                s = 1 + .22 * math.exp(-(t - a) * 22); q = ti
                if s > 1.01: q = dict(ti, a=cv2.resize(ti['a'], None, fx=s, fy=s), sh=cv2.resize(ti['sh'], None, fx=s, fy=s), w=int(ti['w'] * s), h=int(ti['h'] * s), pad=int(ti['pad'] * s))
                blit(fr, q, (W - q['w']) / 2, 1300 - q['h'] / 2, min((t - a) / .05 + .4, 1))
        blit(fr, LOGO_S, (W - LOGO_S['w']) / 2, 148, .92)
        return np.clip(fr, 0, 1)
    fr = np.zeros((H, W, 3), np.float32)
    o = 1 - ease((t - (TD - .22)) / .2)
    for ti, a, y in ((Q1, b(18.6), 690), (Q2, b(19), 806)): blit(fr, ti, (W - ti['w']) / 2, y, eout((t - a) / .25) * o)
    a = eout((t - b(20)) / .35) * o; blit(fr, LG, (W - LG['w']) / 2, 1110, a); blit(fr, SOON, (W - SOON['w']) / 2, 1256, a)
    return np.clip(fr, 0, 1)
if __name__ == '__main__':
    if sys.argv[1] == 'still':
        Image.fromarray(np.hstack([cv2.resize((tr(float(t)) * 255).astype(np.uint8), (270, 480), interpolation=cv2.INTER_AREA) for t in sys.argv[3].split(',')])).save(sys.argv[2], quality=88); sys.exit()
    cv2.setNumThreads(1); FR = 30                              # 30 fps output: more frames on fast cuts
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '13', '-pix_fmt', 'yuv420p',
                           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(sys.argv[2]), int(sys.argv[3])): ff.stdin.write((tr(i / FR) * 255 + .5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait()
