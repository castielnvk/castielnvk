#!/usr/bin/env python3
"""Fill masks for frames skipped by segment.py (compute every 2nd frame to halve time), by averaging
   neighbours. usage: python3 -I mask_fill.py <frames_dir> <need.json>  (run before mask_post.py)"""
import json, os, sys, numpy as np
from PIL import Image
B, need = sys.argv[1], json.load(open(sys.argv[2]))
have = lambda c, n: os.path.exists(f"{B}/{c}_m/{n:04d}.png")
A = lambda c, n: np.asarray(Image.open(f"{B}/{c}_m/{n:04d}.png").split()[-1], np.float32)
k = 0
for c, n in need:
    if have(c, n): continue
    if have(c, n - 1) and have(c, n + 1): a = (A(c, n - 1) + A(c, n + 1)) / 2
    else:
        src = next(m for d in range(1, 6) for m in (n - d, n + d) if have(c, m)); a = A(c, src)
    im = Image.new("RGBA", (a.shape[1], a.shape[0]), (255, 255, 255, 0)); im.putalpha(Image.fromarray(a.astype(np.uint8))); im.save(f"{B}/{c}_m/{n:04d}.png"); k += 1
print("filled", k)
