import sys, os, cv2, numpy as np, torch
sys.path.insert(0, os.path.abspath('rvm'))
from model import MattingNetwork
torch.set_num_threads(4)
net = MattingNetwork('resnet50').eval()
net.load_state_dict(torch.load('rvm/rvm_resnet50.pth', map_location='cpu'))
SH = [(0, 1), (2, 73), (74, 133), (134, 189), (190, 307), (308, 360), (361, 413), (414, 468)]
os.makedirs('alpha', exist_ok=True)
with torch.no_grad():
    for a, b in SH:
        rec = [None] * 4
        # warm up recurrent state on the first frames of the shot, then run forward
        order = list(range(a, min(a + 8, b + 1))) + list(range(a, b + 1))
        for n, i in enumerate(order):
            im = cv2.imread('full/%04d.png' % (i + 1))[:, :, ::-1].copy()
            t = torch.from_numpy(im).permute(2, 0, 1).float().unsqueeze(0) / 255
            fgr, pha, *rec = net(t, *rec, downsample_ratio=0.25)
            if n >= min(8, b - a + 1):
                cv2.imwrite('alpha/%04d.png' % (i + 1), (pha[0, 0].numpy() * 255).astype(np.uint8))
        print('shot', a, b, flush=True)
