import os, sys, cv2, numpy as np, torch, shutil
torch.set_num_threads(4)
from sam2.build_sam import build_sam2_video_predictor
pred = build_sam2_video_predictor('configs/sam2.1/sam2.1_hiera_s.yaml', 'sam/sam2.1_hiera_small.pt', device='cpu')
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
Y0 = 1500
os.makedirs('samm', exist_ok=True)
rng = np.random.default_rng(0)
only = [int(x) for x in sys.argv[1:]] or range(len(SH))
for k in only:
    a, b = SH[k]
    d = 'samf/%d' % k
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    for i in range(a, b + 1):
        cv2.imwrite('%s/%05d.jpg' % (d, i - a), cv2.imread('full/%04d.png' % (i + 1))[Y0:], [cv2.IMWRITE_JPEG_QUALITY, 95])
    hull = cv2.imread('sm/carpet%d.png' % k, 0)[Y0:]
    inner = cv2.erode(hull, np.ones((25, 25), np.uint8)) > 0
    with torch.inference_mode():
        st = pred.init_state(video_path=d)
        for t in sorted(set([0, (b - a) // 2, b - a])):
            al = cv2.imread('alpha/%04d.png' % (a + t + 1), 0)[Y0:]
            free = inner & (cv2.dilate((al > 20).astype(np.uint8), np.ones((41, 41), np.uint8)) == 0)
            ys, xs = np.nonzero(free)
            if len(xs) == 0: continue
            idx = rng.choice(len(xs), min(8, len(xs)), replace=False)
            pos = np.stack([xs[idx], ys[idx]], 1)
            near = (cv2.dilate(hull, np.ones((61, 61), np.uint8)) > 0) & (cv2.erode((al > 240).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)
            ys, xs = np.nonzero(near)
            neg = np.zeros((0, 2), int)
            if len(xs):
                idx = rng.choice(len(xs), min(8, len(xs)), replace=False)
                neg = np.stack([xs[idx], ys[idx]], 1)
            pts = np.concatenate([pos, neg]).astype(np.float32)
            lab = np.array([1] * len(pos) + [0] * len(neg), np.int32)
            pred.add_new_points_or_box(st, frame_idx=t, obj_id=1, points=pts, labels=lab)
        for fidx, oids, logits in pred.propagate_in_video(st):
            m = torch.sigmoid(logits[0, 0]).numpy()
            out = np.zeros((1920, 1080), np.uint8); out[Y0:] = (m * 255).astype(np.uint8)
            cv2.imwrite('samm/%04d.png' % (a + fidx + 1), out)
        pred.reset_state(st)
    print('shot', k, flush=True)
