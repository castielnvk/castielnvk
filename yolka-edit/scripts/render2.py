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
        bg = (P < 0.02)
        # match the static plate to this frame's exposure using the ring of untouched pixels around each region
        for ring, R in ((ringC, Rcs), (ringA, Ras)):
            m = shift(ring.astype(np.uint8), dx, dy).astype(bool) & bg
            if m.sum() > 500:
                gain = (f[m].mean(0) + 1) / (shift(medf, dx, dy)[m].mean(0) + 1)
            else:
                gain = np.ones(3, np.float32)
            a1 = (R * (1 - P))[..., None]
            f = f * (1 - a1) + pl * gain * a1
        # lift the AC shadow on the wall (not on people)
        f = f * (1 + (Gs - 1) * (1 - P)[..., None])
        # contact shadow under feet on the rebuilt floor
        sh = cv2.GaussianBlur(shift(P, 0, 8), (0, 0), 10) * Rcs * (1 - P)
        f = f * (1 - 0.35 * sh[..., None])
        a2 = (Ts * (1 - P))[..., None]
        f = f * (1 - a2) + tr * a2
        out = np.clip(f, 0, 255).astype(np.uint8)
        if ff: ff.stdin.write(out.tobytes())
        else: cv2.imwrite('g/r%04d.png' % i, out)
    print('shot', k, flush=True)
if ff: ff.stdin.close(); ff.wait()
