import cv2, numpy as np, os
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
os.makedirs('sm', exist_ok=True)
for k, (a, b) in enumerate(SH):
    fr = [cv2.imread('full/%04d.png' % (i + 1)) for i in range(a, b + 1, 3)]
    med = np.median(np.stack(fr), 0).astype(np.uint8)
    cv2.imwrite('sm/med%d.png' % k, med)
    hsv = cv2.cvtColor(med, cv2.COLOR_BGR2HSV)
    H, W = med.shape[:2]
    # carpet: bright or saturated pixels in bottom-left zone (floor is dark grey)
    zone = np.zeros((H, W), bool); zone[1680:, :760] = True
    hh=hsv[...,0]; c = (((hh<8)|(hh>170)) & (hsv[...,1]>130) & (hsv[...,2]>120)) & zone
    c = cv2.morphologyEx(c.astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(c)
    keep = np.zeros_like(c)
    for j in range(1, n):
        if st[j, 4] > 150: keep[lab == j] = 255
    ys, xs = np.nonzero(keep)
    # carpet top edge: per-column top, robust via rows
    pts = np.stack([xs, ys], 1)
    hull = cv2.convexHull(pts)
    carpet = np.zeros_like(c); cv2.fillPoly(carpet, [hull], 255)
    # AC: brighter-than-wall pixels top-right
    zone2 = np.zeros((H, W), bool); zone2[:260, 600:] = True
    v = hsv[..., 2].astype(int)
    wall = np.median(v[300:500, 650:1000])
    ac = ((v > wall + 12) | (v < wall - 45)) & zone2
    ac = cv2.morphologyEx(ac.astype(np.uint8) * 255, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(ac)
    j = 1 + np.argmax(st[1:, 4])
    x, y, w, h = st[j, :4]
    acm = np.zeros_like(c); acm[max(0, y - 25):y + h + 30, max(0, x - 25):] = 255
    cv2.imwrite('sm/carpet%d.png' % k, carpet)
    cv2.imwrite('sm/ac%d.png' % k, acm)
    print(k, 'carpet bbox', cv2.boundingRect(hull), 'ac', (x, y, w, h), 'wall', wall)
    vis = med.copy(); vis[carpet > 0] = (vis[carpet > 0] * 0.4 + np.array([0, 255, 0]) * 0.6).astype(np.uint8)
    vis[acm > 0] = (vis[acm > 0] * 0.4 + np.array([255, 0, 0]) * 0.6).astype(np.uint8)
    cv2.imwrite('f/mv%d.jpg' % k, cv2.resize(vis, (270, 480)))
