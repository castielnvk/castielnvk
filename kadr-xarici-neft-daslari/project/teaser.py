"""Neft Dasları teaser, 120 BPM beat-cut, 30 fps, no spoiler. teaser.py OUT A B | teaser.py still OUT t1,t2"""
from render import *
B = .5; TD = 10.25; END = 6.5
C = [(0, 'fly', .0), (1, 'fly', .9), (2, 7, .5, 1.1, (.5, .4), 'warm'), (2.5, 7, 3, 2.1, (.8, .34), 'warm'), (3, 'fly', 1.6), (3.5, 9, 1.0, 1.2, (.5, .5), 'now'), (4, 'nc', .030), (4.5, 7, 5, 1.9, (.2, .36), 'warm'), (5, 'nc', .05), (5.5, 9, 4.2, 1.5, (.5, .5), 'now'),
     (6, 4, 1.1, 2.0, (.6, .8), 'storm'), (6.5, 8, .2, 1.1, (.5, .5), 'storm'), (7, 4, 4.4, 2.2, (.5, .85), 'storm'), (7.5, 8, 1.2, 1.5, (.5, .3), 'storm'), (8, 8, 3.1, 1.2, (.45, .6), 'storm'), (8.5, 8, 5, 2.2, (.54, .36), 'storm'), (9, 8, 3.6, 1.9, (.4, .62), 'storm'), (9.5, 5, 3.6, 2.2, (.45, .5), 'past'), (10, 8, 1.3, 2.4, (.3, .25), 'storm'), (10.5, 8, 4.0, 1.5, (.5, .7), 'storm')]
Q = [(7, 1.0, 1.8, (.3, .3), 'warm'), (8, 1.2, 1.7, (.3, .3), 'storm'), (5, 1.0, 1.9, (.4, .5), 'past'), ('nc', .028), (8, 3.2, 1.4, (.4, .6), 'storm'), (6, 1.2, 1.5, (.5, .25), 'past'), (9, 3, 1.6, (.5, .5), 'now'), (8, 5.8, 2.6, (.54, .35), 'storm')]
C += [(11 + .25 * k,) + Q[k % 8] for k in range(8)]
WORDS = [('XƏZƏRİN', .04, .62, 1), ('ORTASINDA', .62, 1.2, 0), ('BİR ŞƏHƏR', 1.2, 2.2, 1), ('VAR', 2.2, 2.9, 0), ('AMMA', 3.03, 3.32, 0), ('DƏNİZ', 3.32, 4.2, 1), ('ÖZ', 4.25, 4.5, 0), ('HAQQINI', 4.5, 4.85, 1), ('İSTƏDİ', 4.85, 5.5, 0)]
def fit(w, c, s=200, f=F_PLAYB):
    while True:
        ti = text_img(w, f, s, c, shadow=.95, blur=18)
        if ti['w'] <= 940: return ti
        s -= 6
WT = [(fit(w, GOLD if g else IVORY), a, z) for w, a, z, g in WORDS]; Q1 = fit('Altında isə…', IVORY, 130, F_PLAYI); Q2 = fit('NƏ YATIR?', GOLD, 210); SOON = text_img('TEZLİKLƏ', F_INTB, 64, IVORY, 26, shadow=0); LG = logo_img(560)
def soft(x, s): q = cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), s / 4.); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
def scaled(ti, s): return ti if s < 1.01 else dict(ti, a=cv2.resize(ti['a'], None, fx=s, fy=s), sh=cv2.resize(ti['sh'], None, fx=s, fy=s), w=int(ti['w'] * s), h=int(ti['h'] * s), pad=int(ti['pad'] * s))
def tr(t):
    if t < END:
        i = max(j for j, c in enumerate(C) if c[0] * B <= t + 1e-6); c = C[i]; dt = t - c[0] * B; z = 1.04 + (.30 if i % 3 else .05) * math.exp(-dt * 15) * (i > 0) + .16 * dt
        if c[1] == 'fly': fr = flight(c[2] + dt * 1.5); fr = view(fr, z, .5, .42); bl = 2 + 18 * math.exp(-dt * 16) * (i > 0)           # the real satellite picture stays sharp: it is the hook
        elif c[1] == 'nc': fr = glow(sview('nc', 50.842, 40.2455, c[2] / z), t, 1.0); bl = 7 + 20 * math.exp(-dt * 16)
        else: fr = grade(view(raw(c[1], c[2] + dt * 1.3), c[3] * z, *c[4]), c[5]) * 1.05; bl = 13 + 20 * math.exp(-dt * 16)
        fr = soft(fr, bl) if bl > 2.6 else fr; k = math.exp(-dt * 17) * (i > 0); M = cv2.getRotationMatrix2D((W / 2, H / 2), (3.6 if i % 2 else -3.6) * k, 1 + .03 * k); M[0, 2] += (70, -70, 0, 0)[i % 4] * k; M[1, 2] += (0, 0, 90, -90)[i % 4] * k
        fr = cv2.warpAffine(fr.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if dt < .034 and i and c[0] % 1 == 0: fr = fr + (1 - fr) * .14
        fr = fr * (1 - .42 * VIG)[..., None]
        if t < 5.5: fr = fr * (1 - .68 * np.exp(-((YY - 1290) / 180) ** 2))[..., None]
        fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
        for ti, a, e in WT:
            if a <= t < e: q = scaled(ti, 1 + .45 * math.exp(-(t - a) * 20)); blit(fr, q, (W - q['w']) / 2, 1290 - q['h'] / 2, min((t - a) / .05 + .4, 1))
        blit(fr, LOGO_S, (W - 264) / 2, 148, .92); return np.clip(fr, 0, 1)
    fr = np.zeros((H, W, 3), np.float32) + np.exp(-((t - END) * 14)) * .5; q = 1 - ease((t - 8.86) / .12); o = 1 - ease((t - (TD - .3)) / .28)
    if t >= 6.75: blit(fr, Q1, (W - Q1['w']) / 2, 740, ease((t - 6.75) / .25) * q)
    for ti, a, y, g in ((Q2, 8.0, 880, q), (LG, 9.0, 800, o)):
        if t >= a and g > 0: x = scaled(ti, 1 + .8 * math.exp(-(t - a) * 19)); blit(fr, x, (W - x['w']) / 2, y + ti['h'] / 2 - x['h'] / 2, min((t - a) / .05 + .3, 1) * g)
    blit(fr, SOON, (W - SOON['w']) / 2, 1010, ease((t - 9.25) / .25) * o); return np.clip(fr, 0, 1)
if __name__ == '__main__':
    if sys.argv[1] == 'still': Image.fromarray(np.hstack([cv2.resize((tr(float(t)) * 255).astype(np.uint8), (216, 384), interpolation=cv2.INTER_AREA) for t in sys.argv[3].split(',')])).save(sys.argv[2], quality=90); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '14', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(sys.argv[2]), int(sys.argv[3])): ff.stdin.write((tr(i / 30) * 255 + .5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print('done')
