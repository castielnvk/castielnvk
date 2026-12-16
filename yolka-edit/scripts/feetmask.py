import cv2, numpy as np, os
"""Temporally stable foreground mask for the carpet zone, per shot -> fgm/%04d.png"""
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
H, W = 1920, 1080
os.makedirs('fgm', exist_ok=True)
labq = lambda im: (cv2.cvtColor(im, cv2.COLOR_BGR2LAB) // 8).astype(np.int32)
def blur3(h, sg=1.0):
    kx = np.exp(-0.5 * (np.arange(-3, 4) / sg) ** 2); kx /= kx.sum()
    for ax in range(3):
        h = np.apply_along_axis(lambda v: np.convolve(v, kx, 'same'), ax, h)
    return h.astype(np.float32)
for k, (a, b) in enumerate(SH):
    hull = cv2.imread('sm/carpet%d.png' % k, 0)
    top = np.nonzero(hull.any(1))[0][0]
    C = cv2.dilate(hull, np.ones((31, 31), np.uint8)); C[top - 15:, :90] = 255
    ctop = np.nonzero(C.any(1))[0][0]
    cref = cv2.imread('sm/cref%d.png' % k); crok = cv2.imread('sm/crefok%d.png' % k, 0)
    cs = labq(cref)[(crok > 0) & (hull > 0)]
    Hc = np.zeros((32, 32, 32), np.float32); np.add.at(Hc, (cs[:, 0], cs[:, 1], cs[:, 2]), 1)
    Hf = np.zeros((32, 32, 32), np.float32)
    frames, alphas, mrs = [], [], []
    for i in range(a, b + 1):
        fr = cv2.imread('full/%04d.png' % (i + 1)); al = cv2.imread('alpha/%04d.png' % (i + 1), 0)
        frames.append(fr); alphas.append(al); mrs.append(cv2.imread('pm2/%04d.png' % (i + 1), 0))
        sel = cv2.erode((al > 240).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
        sel[:1450] = False; sel &= (C == 0)
        fq = labq(fr)[sel]; np.add.at(Hf, (fq[:, 0], fq[:, 1], fq[:, 2]), 1)
    Hc = blur3(Hc / Hc.sum()); Hf = blur3(Hf / max(Hf.sum(), 1))
    PC = Hc / (Hc + Hf + 1e-9)
    raw = []
    for fr, al, mr in zip(frames, alphas, mrs):
        q = labq(fr); pc = PC[q[..., 0], q[..., 1], q[..., 2]]
        hsv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV)
        redc = ((hsv[..., 0] < 12) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 90) & (hsv[..., 2] > 120)
        carpetlike = (pc > 0.6) | redc
        B = (al > 128) & ~(carpetlike & (al < 110)) & ~(redc & (hsv[..., 2] > 130) & (al < 200))
        B |= (cv2.erode((mr > 200).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0) & ~carpetlike & (al > 60)
        B = B.astype(np.uint8)
        B = cv2.morphologyEx(B, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        # keep only blobs connected to the legs above the carpet zone
        n, lab, st, _ = cv2.connectedComponentsWithStats(B, connectivity=8)
        keep = np.zeros(n, bool)
        above = lab[max(0, ctop - 60):ctop]
        keep[np.unique(above)] = True; keep[0] = False
        B = keep[lab].astype(np.uint8)
        B = cv2.morphologyEx(B, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        P_ = np.pad(B, 1); m2 = np.zeros((H + 4, W + 4), np.uint8); cv2.floodFill(P_, m2, (0, 0), 1)
        B = B | (1 - P_[1:-1, 1:-1])
        raw.append(B)
    raw = np.stack(raw).astype(np.float32); n = len(raw)
    for t in range(n):
        lo, hi = max(0, t - 10), min(n, t + 11)
        med = (raw[lo:hi].mean(0) > 0.4).astype(np.float32)
        # where the picture is moving use this frame's mask, where it is still use the temporal vote
        g = lambda j: cv2.cvtColor(frames[j], cv2.COLOR_BGR2GRAY).astype(np.float32)
        mot = np.maximum(np.abs(g(t) - g(lo)), np.abs(g(t) - g(hi - 1)))
        mot = cv2.dilate(cv2.GaussianBlur(mot, (0, 0), 3), np.ones((15, 15), np.uint8))
        w = np.clip((mot - 6) / 10, 0, 1)
        m = med * (1 - w) + raw[t] * w
        m = cv2.GaussianBlur(m, (5, 5), 0)
        cv2.imwrite('fgm/%04d.png' % (a + t + 1), (m * 255).astype(np.uint8))
    print('shot', k, flush=True)
