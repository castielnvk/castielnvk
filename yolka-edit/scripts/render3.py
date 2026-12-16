import cv2, numpy as np, subprocess, sys
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
V = sys.argv[1]; OUT = sys.argv[2]; ONLY = sys.argv[3] if len(sys.argv) > 3 else None
ff = None
if OUT != '-':
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30',
                           '-i', '-', '-i', V, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16',
                           '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
                           '-shortest', OUT], stdin=subprocess.PIPE)
H, W = 1920, 1080
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

def shift(img, dx, dy):
    return cv2.warpAffine(img, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)

def shadow_gain(img, acmask):
    """Smooth gain that lifts the AC's shadow on the wall to the surrounding wall brightness."""
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    L = cv2.GaussianBlur(g, (0, 0), 25)
    # samples of unshadowed wall: upper wall left of the AC, and wall further below it
    row = np.median(L[:, 150:450], axis=1).astype(np.float32)
    row = cv2.GaussianBlur(row.reshape(-1, 1), (1, 0), 20).reshape(-1) if False else row
    T = np.repeat(row[:, None], W, 1)
    G = np.clip(T / np.maximum(L, 1), 1.0, 1.35)
    zone = np.zeros((H, W), np.float32); zone[:400, 420:] = 1
    zone = cv2.GaussianBlur(zone, (0, 0), 30)
    return 1 + (G - 1) * zone

for k, (a, b) in enumerate(SH):
    if ONLY is not None and k != int(ONLY): continue
    med = cv2.imread('sm/med%d.png' % k)
    plate = cv2.imread('sm/plate%d.png' % k).astype(np.float32)
    C = cv2.dilate(cv2.imread('sm/carpet%d.png' % k, 0), np.ones((31, 31), np.uint8))
    top = np.nonzero(C.any(1))[0][0]
    C[top:, :90] = 255
    AC = cv2.imread('sm/ac%d.png' % k, 0)
    Rc = cv2.GaussianBlur(C, (21, 21), 0).astype(np.float32) / 255
    Ra = cv2.GaussianBlur(AC, (21, 21), 0).astype(np.float32) / 255
    ringC = (cv2.dilate(C, np.ones((41, 41), np.uint8)) > 0) & (C == 0)
    ringA = (cv2.dilate(AC, np.ones((41, 41), np.uint8)) > 0) & (AC == 0)
    # shadow gain from the median with the AC already removed
    medc = med.astype(np.float32) * (1 - Ra[..., None]) + plate * Ra[..., None]
    G = shadow_gain(medc.astype(np.uint8), AC)[..., None]
    hull = cv2.imread('sm/carpet%d.png' % k, 0)
    hull[np.nonzero(hull.any(1))[0][0]:, :12] = 255
    cref = cv2.imread('sm/cref%d.png' % k); crok = cv2.imread('sm/crefok%d.png' % k, 0)
    labq = lambda im: (cv2.cvtColor(im, cv2.COLOR_BGR2LAB) // 8).astype(np.int32)
    q = labq(cref)
    cs = q[(crok > 0) & (hull > 0)]
    Hc = np.zeros((32, 32, 32), np.float32); np.add.at(Hc, (cs[:, 0], cs[:, 1], cs[:, 2]), 1)
    Hf = np.zeros((32, 32, 32), np.float32)
    for i in range(a, b + 1, 2):
        fr = cv2.imread('full/%04d.png' % (i + 1)); al = cv2.imread('alpha/%04d.png' % (i + 1), 0)
        sel = cv2.erode((al > 240).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        sel[:1450] = False
        fq = labq(fr)[sel]; np.add.at(Hf, (fq[:, 0], fq[:, 1], fq[:, 2]), 1)
    Hc /= Hc.sum(); Hf /= max(Hf.sum(), 1)
    def gaussian_filter(h, sg):
        kx = np.exp(-0.5 * (np.arange(-3, 4) / sg) ** 2); kx /= kx.sum()
        for ax in range(3):
            h = np.apply_along_axis(lambda v: np.convolve(v, kx, 'same'), ax, h)
        return h.astype(np.float32)
    Hc = gaussian_filter(Hc, 1.0); Hf = gaussian_filter(Hf, 1.0)
    PC = Hc / (Hc + Hf + 1e-9)          # probability that a colour belongs to the carpet
    tree = cv2.imread('sm/tree%d.png' % k).astype(np.float32)
    T = cv2.imread('sm/treem%d.png' % k, 0).astype(np.float32) / 255
    medf = med.astype(np.float32)
    win = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
    hann = cv2.createHanningWindow((600, 400), cv2.CV_32F)
    for i in range(a, b + 1):
        f = cv2.imread('full/%04d.png' % (i + 1)).astype(np.float32)
        g = cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
        (dx, dy), resp = cv2.phaseCorrelate(win, g, hann)
        if abs(dx) > 25 or abs(dy) > 25 or resp < 0.05: dx = dy = 0
        al = cv2.imread('alpha/%04d.png' % (i + 1), 0).astype(np.float32) / 255
        # tighten the soft matte edge so no carpet fringe survives around shoes
        P = np.clip((al - 0.35) / 0.45, 0, 1)
        P = cv2.GaussianBlur(P, (3, 3), 0)
        pl, Rcs, Ras, tr, Ts, Gs = (shift(x, dx, dy) for x in (plate, Rc, Ra, tree, T, G))
        Gs = Gs.reshape(H, W, 1)
        fu = f.astype(np.uint8)
        q = labq(fu)
        pc = PC[q[..., 0], q[..., 1], q[..., 2]]
        pc = cv2.GaussianBlur(pc, (3, 3), 0)
        hs = shift(hull, dx, dy) > 0
        Cs = shift(C, dx, dy) > 0
        # foreground (people) inside the carpet zone
        hard = (al > 0.5).astype(np.uint8)
        mr = cv2.imread('pm2/%04d.png' % (i + 1), 0)
        hsv = cv2.cvtColor(fu, cv2.COLOR_BGR2HSV)
        redc = ((hsv[..., 0] < 12) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 90) & (hsv[..., 2] > 120)
        mrc = cv2.erode((mr > 200).astype(np.uint8), np.ones((13, 13), np.uint8)) & ((pc < 0.6) & ~redc).astype(np.uint8)
        core = (cv2.erode(hard, np.ones((5, 5), np.uint8)) | mrc)
        core = cv2.morphologyEx(core, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        ff2 = core.copy(); m2 = np.zeros((H + 2, W + 2), np.uint8); cv2.floodFill(ff2, m2, (W - 1, H - 1), 1)
        core = (core | (1 - ff2)).astype(np.float32)
        carpetlike = np.maximum(np.clip((pc - 0.45) / 0.3, 0, 1), redc.astype(np.float32))
        soft = np.clip((al - 0.3) / 0.5, 0, 1) * (1 - carpetlike)
        fgc = np.maximum(core, soft)
        # carpet visible in gaps between feet (enclosed by the hole fill) is still carpet
        brightred = redc & (hsv[..., 2] > 130) & (hsv[..., 1] > 120)
        # in shots without red/burgundy shoes, any bright carpet-red is carpet regardless of the matte
        gap = ((brightred & ((al < 0.85) | (k in (0, 1, 4, 7)))) | ((pc > 0.8) & (al < 0.85))).astype(np.uint8)
        gap = cv2.dilate(gap, np.ones((3, 3), np.uint8)).astype(np.float32)
        fgc = fgc * (1 - gap)
        fgc = cv2.GaussianBlur(fgc, (3, 3), 0)
        repf = Rcs * (1 - fgc)
        fg = (fgc > 0.5).astype(np.uint8)
        # edge decontamination: colours on the person's outline inside the carpet zone are replaced by
        # colours pulled outward from the solid interior, so no carpet tint survives on soles/edges
        interior = cv2.erode(fg, np.ones((9, 9), np.uint8)).astype(np.float32)
        edge = (fgc > 0.02) & (interior == 0) & Cs
        if edge.any():
            Fp = np.zeros_like(f); Wp = np.zeros_like(interior)
            for sg in (2, 4, 8):
                Fp += cv2.GaussianBlur(f * interior[..., None], (0, 0), sg) / sg
                Wp += cv2.GaussianBlur(interior, (0, 0), sg) / sg
            Fp = Fp / np.maximum(Wp, 1e-4)[..., None]
            ok = (Wp > 1e-3) & edge
            f = np.where(ok[..., None], Fp, f)
        bg = (P < 0.02)
        for ring, R in ((ringC, repf), (ringA, Ras)):
            m = shift(ring.astype(np.uint8), dx, dy).astype(bool) & bg
            if m.sum() > 500:
                gain = (f[m].mean(0) + 1) / (shift(medf, dx, dy)[m].mean(0) + 1)
            else:
                gain = np.ones(3, np.float32)
            a1 = R[..., None] if R is repf else (R * (1 - P))[..., None]
            f = f * (1 - a1) + pl * gain * a1
        Pc = np.where(Cs, fgc, P)
        # lift the AC shadow on the wall (not on people)
        f = f * (1 + (Gs - 1) * (1 - P)[..., None])
        # contact shadow under feet on the rebuilt floor
        sh = cv2.GaussianBlur(shift(Pc, 0, 8), (0, 0), 10) * Rcs * (1 - Pc)
        f = f * (1 - 0.35 * sh[..., None])
        a2 = (Ts * (1 - P))[..., None]
        f = f * (1 - a2) + tr * a2
        out = np.clip(f, 0, 255).astype(np.uint8)
        if ff: ff.stdin.write(out.tobytes())
        else: cv2.imwrite('g/r%04d.png' % i, out)
    print('shot', k, flush=True)
if ff: ff.stdin.close(); ff.wait()
