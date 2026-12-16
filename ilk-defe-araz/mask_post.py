#!/usr/bin/env python3
"""Clean person masks after segment.py: copy <clip>_m to <clip>_mraw first, then run
   python3 -I mask_post.py <frames_dir> ['{"ai4": [135, 241]}']. 5-frame temporal smoothing (not across scene cuts; edit `cuts`
   and the clip list per episode), smoothstep 0.35-0.85 to drop the soft halo, 1 px erode, slight feather."""
import os, glob, sys, numpy as np
from PIL import Image, ImageFilter
B=sys.argv[1]; lo,hi=0.35,0.85
# optional argv[2]: JSON {"clip": [cut frame numbers (first frame of a new scene)], ...}; default: all *_mraw clips, no cuts
import json
CUTS=json.loads(sys.argv[2]) if len(sys.argv)>2 else {os.path.basename(d)[:-5]: [] for d in glob.glob(B+"/*_mraw")}
for c in CUTS:
    raw=f"{B}/{c}_mraw"; out=f"{B}/{c}_m"
    ns=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(raw+"/*.png"))
    cache={}
    def A(n):
        if n not in cache: cache[n]=np.asarray(Image.open(f"{raw}/{n:04d}.png").split()[-1],np.float32)/255
        return cache[n]
    cuts=CUTS[c]
    seg=lambda k: sum(k>=x for x in cuts)
    S=set(ns)
    for n in ns:
        w=[(n-2,.1),(n-1,.2),(n,.4),(n+1,.2),(n+2,.1)]
        acc=sum(A(k if (k in S and seg(k)==seg(n)) else n)*wt for k,wt in w)
        x=np.clip((acc-lo)/(hi-lo),0,1); x=x*x*(3-2*x)
        a=Image.fromarray((x*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
        im=Image.new("RGBA",a.size,(255,255,255,0)); im.putalpha(a); im.save(f"{out}/{n:04d}.png")
    print(c,len(ns))
