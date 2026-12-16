import cv2, numpy as np, subprocess, sys
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
V = sys.argv[1]; OUT = sys.argv[2]
ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30',
                       '-i', '-', '-i', V, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16',
                       '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart',
                       '-shortest', OUT], stdin=subprocess.PIPE)
def shift(img, dx, dy, border=cv2.BORDER_REPLICATE):
    return cv2.warpAffine(img, np.float32([[1, 0, dx], [0, 1, dy]]), (1080, 1920), borderMode=border)
for k, (a, b) in enumerate(SH):
    med = cv2.imread('sm/med%d.png' % k)
    plate = cv2.imread('sm/plate%d.png' % k).astype(np.float32)
    C = cv2.dilate(cv2.imread('sm/carpet%d.png' % k, 0), np.ones((31, 31), np.uint8))
    top = np.nonzero(C.any(1))[0][0]
    C[top:, :90] = 255
    R = C | cv2.imread('sm/ac%d.png' % k, 0)
    R = cv2.GaussianBlur(R, (21, 21), 0).astype(np.float32) / 255
    tree = cv2.imread('sm/tree%d.png' % k).astype(np.float32)
    T = cv2.imread('sm/treem%d.png' % k, 0).astype(np.float32) / 255
    win = cv2.cvtColor(med, cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
    hann = cv2.createHanningWindow((600, 400), cv2.CV_32F)
    for i in range(a, b + 1):
        f = cv2.imread('full/%04d.png' % (i + 1)).astype(np.float32)
        g = cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2GRAY)[150:550, 0:600].astype(np.float32)
        (dx, dy), resp = cv2.phaseCorrelate(win, g, hann)
        if abs(dx) > 25 or abs(dy) > 25 or resp < 0.05: dx = dy = 0
        p = cv2.imread('pm2/%04d.png' % (i + 1), 0)
        pb = (p > 110).astype(np.uint8) * 255
        hsv = cv2.cvtColor(f.astype(np.uint8), cv2.COLOR_BGR2HSV)
        red = (((hsv[..., 0] < 10) | (hsv[..., 0] > 168)) & (hsv[..., 1] > 100) & (hsv[..., 2] > 125)).astype(np.uint8)
        red = cv2.dilate(red, np.ones((5, 5), np.uint8)) & (C > 0)
        pc = cv2.erode(pb, np.ones((5, 5), np.uint8)); pc[red > 0] = 0
        pb = np.where(C > 0, pc, cv2.dilate(pb, np.ones((5, 5), np.uint8)))
        P = cv2.GaussianBlur(pb, (5, 5), 0).astype(np.float32) / 255
        pl, Rs, tr, Ts = shift(plate, dx, dy), shift(R, dx, dy), shift(tree, dx, dy), shift(T, dx, dy)
        a1 = (Rs * (1 - P))[..., None]
        f = f * (1 - a1) + pl * a1
        a2 = (Ts * (1 - P))[..., None]
        f = f * (1 - a2) + tr * a2
        ff.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
    print('shot', k, flush=True)
ff.stdin.close(); ff.wait()
