import cv2,numpy as np,glob
U='/root/.claude/uploads/eb31f317-2567-5b2e-8e7f-2731aa23448e/'
fs=sorted(glob.glob(U+'*BI_R*.mp4'))
N=113
TOP=320; BOT=1540
caps=[cv2.VideoCapture(f) for f in fs]
tops=[];bots=[]
for n in range(N):
    fr=[c.read()[1] for c in caps]
    S=np.stack(fr).astype(np.int16)
    med=np.median(S,0).astype(np.uint8)
    dev=np.abs(S-med[None]).max(0).max(-1)  # max channel deviation
    tops.append((med[:TOP],dev[:TOP]));bots.append((med[BOT:],dev[BOT:]))
np.savez_compressed('tmpl.npz',top=np.stack([t[0] for t in tops]),topd=np.stack([t[1] for t in tops]).astype(np.uint8),
  bot=np.stack([b[0] for b in bots]),botd=np.stack([b[1] for b in bots]).clip(0,255).astype(np.uint8))
f=100
for nm,(m,d) in [('top',tops[f]),('bot',bots[f])]:
    vis=m.copy(); vis[d>14]=(255,0,255)
    cv2.imwrite(f'tm_{nm}.png',vis)
