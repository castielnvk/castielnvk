"""Sumqayıt teaser, 120 BPM beat-cut, 30 fps, no spoiler. teaser.py OUT A B | teaser.py still OUT t1,t2"""
from render import *
B = .5; TD = 10.5; END = 5.5; MILK = 7.12; WHY = 8.5; LOGO = 9.3
C = [(0, 'sign', 6.3), (1, 'sign', 6.8), (2, 'ap', 17.2, 1.05, (.62, .35), 'sick'), (2.5, 'ap', 21.5, 1.3, (.8, .3), 'sick'), (3, 'ap', 72, 1.1, (.5, .5), 'sick'), (3.5, 'ap', 18.5, 1.5, (.5, .25), 'sick'), (4, 'ap', 26.1, 1.1, (.45, .4), 'cold'), (4.5, 'f79', 398.0, 1.2, (.6, .7), 'film'), (5, 'n72', 70.6, 1.1, (.7, .5), 'bw'),
     (5.5, 'l59', 4.8, 1.2, (.5, .4), 'bw'), (6, 'f80', 36.6, 1.1, (.5, .5), 'film'), (6.5, 'f79', 406.0, 1.1, (.4, .5), 'film'), (7, 'ap', 60.7, 1.2, (.6, .6), 'sick'), (7.5, 'b57', 12, 1.2, (.5, .4), 'bw'), (8, 'f79', 399.3, 1.1, (.55, .4), 'film'), (8.5, 'ap', 96.2, 1.1, (.5, .5), 'cold')]
Q = [('ap', 19.2, 1.4, (.5, .25), 'sick'), ('i57', 20, 1.2, (.5, .5), 'bw'), ('ap', 73, 1.5, (.5, .5), 'sick'), ('f79', 407, 1.5, (.4, .4), 'film'), ('ap', 23, 1.3, (.85, .25), 'sick'), ('l59', 5.6, 1.5, (.6, .5), 'bw'), ('f79', 430, 1.1, (.5, .5), 'film'), ('ap', 16.4, 1.1, (.65, .3), 'sick')]
C += [(9 + .25 * k,) + Q[k % 8] for k in range(8)]
WORDS = [('SUMQAYITDA', .04, .86, 1), ('ZƏHƏR', .88, 1.76, 1), ('UDURDULAR', 1.78, 2.62, 0), ('İNSANLARA', 2.65, 3.12, 0), ('İSƏ…', 3.14, 3.92, 0), ('HƏQİQƏTİ', 3.97, 4.42, 1), ('DEMƏDİLƏR', 4.44, 5.5, 0)]
def fit(w, c, s=200, f=F_PLAYB):
    while True:
        ti = text_img(w, f, s, c, shadow=.95, blur=18)
        if ti['w'] <= 940: return ti
        s -= 6
WT = [(fit(w, GOLD if g else IVORY), a, z) for w, a, z, g in WORDS]; Q1 = fit('Əvəzində onlara…', IVORY, 120, F_PLAYI); Q3 = fit('SÜD VERİRDİLƏR', GOLD, 200); Q2 = fit('NİYƏ?', GOLD, 330); SOON = text_img('TEZLİKLƏ', F_INTB, 64, IVORY, 26, shadow=0); LG = logo_img(560)
def softb(x, s): q = cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), s / 4.); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
def scaled(ti, s): return ti if s < 1.01 else dict(ti, a=cv2.resize(ti['a'], None, fx=s, fy=s), sh=cv2.resize(ti['sh'], None, fx=s, fy=s), w=int(ti['w'] * s), h=int(ti['h'] * s), pad=int(ti['pad'] * s))
def tr(t):
    if t < END:
        i = max(j for j, c in enumerate(C) if c[0] * B <= t + 1e-6); c = C[i]; dt = t - c[0] * B; z = 1.04 + (.30 if i % 3 else .05) * math.exp(-dt * 15) * (i > 0) + .16 * dt
        if c[1] == 'sign': fr = panel('ap', c[2] + dt, 1.0 * (1 + (z - 1.04) * .5), .505, .42, 'ap') * 1.15; bl = 18 * math.exp(-dt * 16) * (i > 0)          # the name stays sharp: it is the hook
        else: fr = grade(view(raw(c[1], c[2] + dt * 1.3), c[3] * z, *c[4]), c[5]) * 1.05; bl = 13 + 20 * math.exp(-dt * 16)
        fr = softb(fr, bl) if bl > 2.6 else fr; k = math.exp(-dt * 17) * (i > 0); M = cv2.getRotationMatrix2D((W / 2, H / 2), (3.6 if i % 2 else -3.6) * k, 1 + .03 * k); M[0, 2] += (70, -70, 0, 0)[i % 4] * k; M[1, 2] += (0, 0, 90, -90)[i % 4] * k
        fr = cv2.warpAffine(fr.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if dt < .034 and i and c[0] % 1 == 0: fr = fr + (1 - fr) * .14
        fr = fr * (1 - .42 * VIG)[..., None]
        if t < END: fr = fr * (1 - .68 * np.exp(-((YY - 1290) / 190) ** 2))[..., None]
        fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
        for ti, a, e in WT:
            if a <= t < e: q = scaled(ti, 1 + .45 * math.exp(-(t - a) * 20)); blit(fr, q, (W - q['w']) / 2, 1290 - q['h'] / 2, min((t - a) / .05 + .4, 1))
        blit(fr, LOGO_S, (W - 264) / 2, 148, .92); return np.clip(fr, 0, 1)
    fr = np.zeros((H, W, 3), np.float32) + np.exp(-((t - END) * 14)) * .5; o = 1 - ease((t - (TD - .3)) / .28)
    if t < MILK: blit(fr, Q1, (W - Q1['w']) / 2, 830, ease((t - 5.62) / .25)); return np.clip(fr, 0, 1)
    if t < WHY - .1:                                  # the glass: the only sharp picture besides the name
        d = t - MILK; z = 1.06 + .5 * math.exp(-d * 15) + .05 * d; fr = view(grade(raw('milk', 2.6 + d), 'milk'), z, .5, .48); fr = fr + (1 - fr) * .6 * math.exp(-d * 18); fr = fr * (1 - .5 * VIG)[..., None] * (1 - .6 * np.exp(-((YY - 1500) / 170) ** 2))[..., None]; fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
        q = scaled(Q3, 1 + .5 * math.exp(-d * 19)); blit(fr, q, (W - q['w']) / 2, 1500 - q['h'] / 2, min(d / .05 + .3, 1)); blit(fr, LOGO_S, (W - 264) / 2, 148, .92); return np.clip(fr * (1 - ease((t - WHY + .2) / .1)), 0, 1)
    fr = np.zeros((H, W, 3), np.float32)
    for ti, a, y, g in ((Q2, WHY, 720, 1 - ease((t - LOGO + .1) / .1)), (LG, LOGO, 800, o)):
        if t >= a and g > 0: x = scaled(ti, 1 + .8 * math.exp(-(t - a) * 19)); blit(fr, x, (W - x['w']) / 2, y + ti['h'] / 2 - x['h'] / 2, min((t - a) / .05 + .3, 1) * g)
    blit(fr, SOON, (W - SOON['w']) / 2, 1010, ease((t - LOGO - .2) / .2) * o); return np.clip(fr, 0, 1)
if __name__ == '__main__':
    if sys.argv[1] == 'still': Image.fromarray(np.hstack([cv2.resize((tr(float(t)) * 255).astype(np.uint8), (216, 384), interpolation=cv2.INTER_AREA) for t in sys.argv[3].split(',')])).save(sys.argv[2], quality=90); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '14', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(sys.argv[2]), int(sys.argv[3])): ff.stdin.write((tr(i / 30) * 255 + .5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print('done')
