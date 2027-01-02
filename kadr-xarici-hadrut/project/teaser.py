"""Hadrut teaser, 120 BPM beat-cut, 30 fps, no spoiler (no hearts, no horse, no answer). teaser.py OUT A B | teaser.py still OUT t1,t2"""
from render import *
B = .5; TD = 10.8; END = 5.5; ASK = 6.55; DAY = 7.6; HOUR = 8.35; LOGO = 9.2
VIG = np.clip(np.hypot((XX - W / 2) / W, (YY - H / 2) / H) * 1.5 - .35, 0, 1)
C = [(0, 'a4', .4, 1.0, (.5, .45), 'ai'), (1, 'a4', 2.0, 1.4, (.4, .35), 'ai'), (2, 'fog', 2, 1.1, (.5, .4), 'night'), (2.5, 'a4', 3.6, 1.6, (.6, .4), 'ai'), (3, 'h26', 471, 1.2, (.6, .5), 'night'), (3.5, 'a4', 5.6, 1.3, (.42, .65), 'ai'), (4, 'fog', 12.5, 1.1, (.5, .4), 'night'), (4.5, 'a4', 6.2, 1.5, (.5, .7), 'ai'), (5, 'a4', 1.4, 1.9, (.55, .3), 'ai'),
     (5.5, 'fog', 70, 1.3, (.58, .5), 'night'), (6, 'a4', 4.5, 1.1, (.5, .5), 'ai'), (6.5, 'bk', 537, 1.1, (.5, .5), 'bw'), (7, 'bk', 548.3, 1.1, (.5, .5), 'bw'), (7.5, 'bk', 197, 1.2, (.4, .5), 'bw'), (8, 'bk', 394.5, 1.1, (.6, .5), 'bw'), (8.5, 'bk', 515.5, 1.1, (.4, .5), 'bw')]
Q = [('a4', .8, 1.8, (.5, .3), 'ai'), ('bk', 399, 1.2, (.4, .5), 'bw'), ('h26', 541.5, 1.2, (.5, .5), 'night'), ('a4', 5.9, 1.5, (.4, .7), 'ai'), ('bk', 120, 1.2, (.35, .4), 'bw'), ('fog', 13.5, 1.4, (.4, .4), 'night'), ('b35', 17, 1.1, (.5, .5), 'bw'), ('a4', 2.8, 1.3, (.5, .4), 'ai')]
C += [(9 + .25 * k,) + Q[k % 8] for k in range(8)]
WORDS = [('HADRUTDA', .04, .58, 1), ('KİMSƏ', .59, 1.05, 0), ('GECƏLƏR', 1.07, 1.78, 0), ('QƏBİRLƏRİ', 1.80, 2.34, 1), ('AÇIRDI', 2.37, 3.2, 0), ('BÜTÖV', 3.28, 3.60, 0), ('AİLƏLƏR', 3.62, 4.24, 0), ('YOX', 4.28, 4.54, 1), ('OLURDU', 4.56, 5.5, 1)]
def fit(w, c, s=200, f=F_PLAYB):
    while True:
        ti = text_img(w, f, s, c, shadow=.95, blur=18)
        if ti['w'] <= 940: return ti
        s -= 6
WT = [(fit(w, GOLD if g else IVORY), a, z) for w, a, z, g in WORDS]; Q1 = fit('Qəbirləri', IVORY, 190, F_PLAYI); Q2 = fit('KİM AÇIRDI?', GOLD, 230); D1 = fit('4 YANVAR', IVORY, 210); D2 = fit('21:00', GOLD, 330); LG = logo_img(420)
def softb(x, s): q = cv2.GaussianBlur(cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), s / 4.); return cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC)
def scaled(ti, s): return ti if s < 1.01 else dict(ti, a=cv2.resize(ti['a'], None, fx=s, fy=s), sh=cv2.resize(ti['sh'], None, fx=s, fy=s), w=int(ti['w'] * s), h=int(ti['h'] * s), pad=int(ti['pad'] * s))
def tr(t):
    if t < END:
        i = max(j for j, c in enumerate(C) if c[0] * B <= t + 1e-6); c = C[i]; dt = t - c[0] * B; z = 1.04 + (.30 if i % 3 else .05) * math.exp(-dt * 15) * (i > 0) + .16 * dt
        fr = grade(view(raw(c[1], c[2] + dt * 1.3), c[3] * z, *c[4]), c[5]) * (1.25 if c[5] == 'night' else 1.1); bl = 11 + 20 * math.exp(-dt * 16)
        fr = softb(fr, bl) if bl > 2.6 else fr; k = math.exp(-dt * 17) * (i > 0); M = cv2.getRotationMatrix2D((W / 2, H / 2), (3.6 if i % 2 else -3.6) * k, 1 + .03 * k); M[0, 2] += (70, -70, 0, 0)[i % 4] * k; M[1, 2] += (0, 0, 90, -90)[i % 4] * k
        fr = cv2.warpAffine(fr.astype(np.float32), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if dt < .034 and i and c[0] % 1 == 0: fr = fr + (1 - fr) * .14
        fr = fr * (1 - .42 * VIG)[..., None]
        if t < END: fr = fr * (1 - .68 * np.exp(-((YY - 1290) / 190) ** 2))[..., None]
        fr = np.ascontiguousarray(np.clip(fr + DITHER, 0, 1), np.float32)
        for ti, a, e in WT:
            if a <= t < e: q = scaled(ti, 1 + .45 * math.exp(-(t - a) * 20)); blit(fr, q, (W - q['w']) / 2, 1290 - q['h'] / 2, min((t - a) / .05 + .4, 1))
        blit(fr, LOGO_S, (W - 264) / 2, 148, .92); return np.clip(fr, 0, 1)
    o = 1 - ease((t - (TD - .35)) / .32); fl = min(flick(t), 1.05)
    if t < DAY:                                                       # silence, then one torch and the question
        d = t - END; k = ease((d - .15) / .5); fr = softb(grade(raw('a4', .6 + d * .5), 'ai'), 6) if 0 else grade(view(raw('a4', .6 + d * .5), 1.15 + .05 * d, .5, .36), 'ai'); fr = softb(fr, 9) * k * .8 * torch(t, .5, .36, .8, .05) * (1 - ease((t - DAY + .12) / .1)); fr = np.ascontiguousarray(np.clip(fr + DITHER * k, 0, 1), np.float32)
        blit(fr, Q1, (W - Q1['w']) / 2, 1010, ease((t - 5.95) / .2) * (1 - ease((t - DAY + .12) / .1)))
        if t >= ASK: q = scaled(Q2, 1 + .5 * math.exp(-(t - ASK) * 19)); blit(fr, q, (W - q['w']) / 2, 1270 + Q2['h'] / 2 - q['h'] / 2, min((t - ASK) / .05 + .3, 1) * (1 - ease((t - DAY + .12) / .1)))
        return np.clip(fr, 0, 1)
    fr = np.zeros((H, W, 3), np.float32) + np.array([.10, .035, .02], np.float32) * torch(t, .5, .42, 1.2, 0)
    for ti, a, y in ((D1, DAY, 560), (D2, HOUR, 790), (LG, LOGO, 1290)):
        if t >= a: x = scaled(ti, 1 + .8 * math.exp(-(t - a) * 19)); blit(fr, x, (W - x['w']) / 2, y + ti['h'] / 2 - x['h'] / 2, min((t - a) / .05 + .3, 1) * o)
    for a in (DAY, HOUR): fr = fr + .35 * math.exp(-(t - a) * 22) * (t >= a)
    return np.clip(fr * o, 0, 1)
if __name__ == '__main__':
    if sys.argv[1] == 'still': Image.fromarray(np.hstack([cv2.resize((tr(float(t)) * 255).astype(np.uint8), (216, 384), interpolation=cv2.INTER_AREA) for t in sys.argv[3].split(',')])).save(sys.argv[2], quality=90); sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-threads', '1', '-crf', '14', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', sys.argv[1]], stdin=subprocess.PIPE)
    for i in range(int(sys.argv[2]), int(sys.argv[3])): ff.stdin.write((tr(i / 30) * 255 + .5).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); print('done')
