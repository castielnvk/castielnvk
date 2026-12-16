import cv2, numpy as np, torch
import torch.jit._serialization as _s; torch.jit.load = _s.load
from PIL import Image
from simple_lama_inpainting import SimpleLama
torch.set_num_threads(4)
import os
os.environ['LAMA_MODEL'] = 'big-lama.pt'
lama = SimpleLama()
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
Y0 = 0
for k, (a, b) in enumerate(SH):
    med = cv2.imread('sm/med%d.png' % k)
    carpet = cv2.dilate(cv2.imread('sm/carpet%d.png' % k, 0), np.ones((31, 31), np.uint8))
    top = np.nonzero(carpet.any(1))[0][0]; carpet[top:, :90] = 255
    ac = cv2.imread('sm/ac%d.png' % k, 0)
    # people standing near/on the carpet in the median: union of their masks, so the floor is rebuilt under them
    pu = np.zeros(med.shape[:2], np.uint8)
    for i in range(a, b + 1):
        p = cv2.imread('pm2/%04d.png' % (i + 1), 0)
        pu[Y0:] = np.maximum(pu[Y0:], (p > 100).astype(np.uint8) * 255)
    near = cv2.dilate(carpet, np.ones((61, 61), np.uint8))
    pu = cv2.dilate(pu, np.ones((21, 21), np.uint8)) & near
    m = carpet | pu
    H = 1920
    # inpaint bottom area and top area separately at manageable size
    out = med.copy()
    for (y0, y1, mm) in [(1280, 1920, m), (0, 512, ac)]:
        crop = med[y0:y1]; mc = mm[y0:y1]
        res = lama(Image.fromarray(crop[:, :, ::-1]), Image.fromarray(mc))
        res = np.array(res)[:crop.shape[0], :crop.shape[1], ::-1]
        out[y0:y1][mc > 0] = res[mc > 0]
    cv2.imwrite('sm/plate%d.png' % k, out)
    print('plate', k, flush=True)
