"""1080x1920 cover in the Reel's style. Text kept inside the centre 1080x1080 (y 420-1500) for the grid crop."""
import sys, subprocess, math, numpy as np, cv2
from PIL import Image
import render as R
from timeline import SRC

def grab(clip, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", SRC[clip], "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(464, 832, 3)

c = R.BG.copy()
f1 = grab(5, 21.1)   # director dancing with the children
f2 = grab(6, 44.4)   # dance circle (used as soft background)
bg = cv2.GaussianBlur(cv2.resize(f2, (R.WD, R.HT)), (0, 0), 30).astype(np.float32)
c = c * 0.7 + (bg * 0.55 + R.NAVY * 0.45) * 0.3
R.blit(c, R.GLOW_G, 900, 300); R.blit(c, R.GLOW_R, 150, 1650)
for spr, sx, sy, r0, spin in R.BIGSTARS:
    M = cv2.getRotationMatrix2D((spr.shape[1] / 2, spr.shape[0] / 2), r0, 1.0)
    R.blit(c, cv2.warpAffine(spr, M, spr.shape[1::-1]), sx, sy)
c *= R.VIGN

# tilted photo print
img = R.crop_content(f1, 450, 232, 464, 700, 700)
border = 24
pw = ph = 700 + 2 * border
photo = np.full((ph, pw, 3), 250, np.float32); photo[border:-border, border:-border] = img
rgba = np.dstack([photo, np.full((ph, pw), 255, np.float32)])
big = int(math.hypot(pw, ph)) + 20
M = cv2.getRotationMatrix2D((pw / 2, ph / 2), -4, 1.0); M[0, 2] += (big - pw) / 2; M[1, 2] += (big - ph) / 2
rot = cv2.warpAffine(rgba, M, (big, big), borderValue=(0, 0, 0, 0)); al = rot[..., 3] / 255
sh = np.zeros_like(al); sh[24:, 10:] = cv2.GaussianBlur(al, (0, 0), 22)[:-24, :-10] * 0.6
X0, Y0 = int(540 - big / 2), int(800 - big / 2)
R.put(c, np.zeros((big, big, 3), np.float32), X0, Y0, mask=sh)
R.put(c, rot[..., :3], X0, Y0, mask=al)

PF = "PlayfairDisplay_900Black_Italic.ttf"
R.blit(c, R.HEADER_TOP, 540, 284); R.blit(c, R.HEADER, 540, 330)
hw = R.HEADER.shape[1] / 2 + 10
R.blit(c, R.SSTAR, 540 - hw, 328, scale=0.75); R.blit(c, R.SSTAR, 540 + hw, 328, scale=0.75)
t1 = R.text_sprite("Yeni il", R.font(PF, 165), R.WHITE, shadow=12)
t2 = R.text_sprite("bayramı", R.font(PF, 135), R.GOLD, shadow=12)
R.blit(c, t1, 540, 1250); R.blit(c, t2, 540, 1395)
ly = 1492; lw = 420
c[ly:ly + 5, 540 - lw // 2:540 + lw // 2] = np.array(R.GOLD, np.float32)
R.blit(c, R.SSTAR, 540 - lw // 2 - 22, ly + 2, scale=0.6); R.blit(c, R.SSTAR, 540 + lw // 2 + 22, ly + 2, scale=0.6)
Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).save(sys.argv[1], quality=93)
print("ok")
