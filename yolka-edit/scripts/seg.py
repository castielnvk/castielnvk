import torch, torchvision, cv2, numpy as np, sys
torch.set_num_threads(4)
from torchvision.models.detection import maskrcnn_resnet50_fpn_v2, MaskRCNN_ResNet50_FPN_V2_Weights
m = maskrcnn_resnet50_fpn_v2(weights=MaskRCNN_ResNet50_FPN_V2_Weights.DEFAULT).eval()
m.transform.min_size = (540,); m.transform.max_size = 960
Y0 = 0
import os
os.makedirs('pm2', exist_ok=True)
with torch.no_grad():
    for i in range(1, 470):
        if os.path.exists('pm2/%04d.png' % i) and i < 14: continue
        im = cv2.resize(cv2.imread('full/%04d.png' % i), (540, 960))[:, :, ::-1].copy()
        t = torch.from_numpy(im).permute(2, 0, 1).float() / 255
        o = m([t])[0]
        pm = np.zeros(im.shape[:2], np.float32)
        for lab, sc, mk in zip(o['labels'], o['scores'], o['masks']):
            if lab == 1 and sc > 0.5:
                pm = np.maximum(pm, mk[0].numpy())
        pm = cv2.resize(pm, (1080, 1920))
        cv2.imwrite('pm2/%04d.png' % i, (pm * 255).astype(np.uint8))
        if i % 50 == 0: print(i, flush=True)
