import cv2, numpy as np, os
"""Per shot: estimate shift of every frame vs the shot median, and build a person-free carpet reference
(median over frames where that pixel is not covered by a person)."""
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
H, W = 1920, 1080
Y0 = 1500
def shift(img, dx, dy):
    return cv2.warpAffine(img, np.float32([[1, 0, dx], [0, 1, dy]]), (W, img.shape[0]), borderMode=cv2.BORDER_REPLICATE)
shifts = {}
for k, (a, b) in enumerate(SH):
    med = cv2.imread('sm/med%d.png' % k)
    win = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
    hann = cv2.createHanningWindow((600, 400), cv2.CV_32F)
    stack, valid = [], []
    for i in range(a, b + 1):
        f = cv2.imread('full/%04d.png' % (i + 1))
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
        (dx, dy), resp = cv2.phaseCorrelate(win, g, hann)
        if abs(dx) > 25 or abs(dy) > 25 or resp < 0.05: dx = dy = 0
        shifts[i] = (dx, dy)
        al = cv2.imread('alpha/%04d.png' % (i + 1), 0)
        occ = cv2.dilate((al > 10).astype(np.uint8), np.ones((25, 25), np.uint8))
        # bring frame into median coordinates
        fa = cv2.warpAffine(f, np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)[Y0:]
        oa = cv2.warpAffine(occ, np.float32([[1, 0, -dx], [0, 1, -dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)[Y0:]
        stack.append(fa); valid.append(oa == 0)
    S = np.stack(stack).astype(np.float32); Vd = np.stack(valid)
    S[~Vd] = np.nan
    ref = np.nanmedian(S, 0)
    cnt = Vd.sum(0)
    ok = cnt >= 2
    ref[~ok] = 0
    full = np.zeros((H, W, 3), np.uint8); full[Y0:] = np.nan_to_num(ref).astype(np.uint8)
    okf = np.zeros((H, W), np.uint8); okf[Y0:] = ok.astype(np.uint8) * 255
    cv2.imwrite('sm/cref%d.png' % k, full); cv2.imwrite('sm/crefok%d.png' % k, okf)
    print(k, 'valid frac', round(ok.mean(), 3), flush=True)
np.save('sm/shifts.npy', shifts)
