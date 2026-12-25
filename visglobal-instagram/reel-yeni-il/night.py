"""Bakı buxtası (Pexels 32535998, qürub) gecəyə çevrilir, arxasına real fişəng görüntüləri (Mixkit 4151, 4064) qoyulur,
qüllələr fişəngin önündə qalır, suda əksi görünür -> night.mp4. python3 night.py [--still t]"""
import subprocess, sys, numpy as np, cv2, os
W, H, FPS, D = 1080, 1920, 30, 5.4
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def rd(src, ss, vf, w, h):
    p = subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-i',src,'-t',str(D+.3),'-vf',f'fps={FPS},{vf}','-f','rawvideo','-pix_fmt','bgr24','-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    last = None
    while True:
        b = p.stdout.read(w*h*3)
        if len(b) == w*h*3: last = np.frombuffer(b, np.uint8).reshape(h, w, 3).astype(np.float32)/255
        yield last
base = rd('clips/px32535998.mp4', 3, 'crop=1215:2160:1300:0,scale=1080:1920', W, H)
f1 = rd('clips/burst.mp4', 8.6, 'scale=1500:-2,crop=1080:844', 1080, 844)
f2 = rd('clips/burst.mp4', 1.2, 'hflip,scale=1240:-2,crop=1080:698', 1080, 698)
HZ = 1010                                           # sahil xətti (px)
yy = np.arange(H, dtype=np.float32)[:, None, None]; xx = np.arange(W, dtype=np.float32)[None, :, None]
BL, RD, GR = [np.array(c, np.float32) for c in ([1.,.62,.0],[.14,.08,.95],[.16,.50,.10])]
rs = np.random.RandomState(7)                       # pəncərə işıqları: xırda, təsadüfi, bəziləri sönülü
WN = cv2.resize((rs.rand(H//7+1, W//6+1)**4*2.6).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST); WN = cv2.GaussianBlur(WN, (0, 0), .9)[..., None]
still = float(sys.argv[2]) if '--still' in sys.argv else None
enc = None if still is not None else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','night.mp4'], stdin=subprocess.PIPE)
for n in range(int(D*FPS)):
    b, a1, a2 = next(base), next(f1), next(f2); t = n/FPS
    if still is not None and n != int(still*FPS): continue
    lum = b.mean(2, keepdims=True)
    sky = np.clip((lum-.30)/.18, 0, 1)              # siluetlər fişəngi örtür
    sky = cv2.GaussianBlur(sky, (0, 0), 1.0)[..., None] * (yy < HZ)
    g = b**1.55                                      # gecə rəngi: tünd göy, üfüqdə az isti
    warm = np.exp(-((yy-HZ)/230)**2)
    tint = np.array([.62,.36,.22],np.float32)*(1-warm) + np.array([.42,.36,.62],np.float32)*warm
    night = g.mean(2, keepdims=True)*tint*.55 + g*tint*.35
    fw = np.zeros((H, W, 3), np.float32)
    fw[0:844] += np.clip(a1-.05, 0, 1)*1.25
    fw[250:250+698] += np.clip(a2-.05, 0, 1)*.8*np.clip(np.arange(698, dtype=np.float32)/140, 0, 1)[:, None, None]
    e = np.clip((HZ+20-yy)/160, 0, 1); fw *= e
    # Alov qüllələri bayraq rənglərində (LED), şəhər işıqları
    dark = (1-sky)*(yy < 880)*(yy > 630)*np.clip(np.minimum(xx-655, 1079-xx)/3, 0, 1)
    k1, k2 = np.clip((yy-722)/16, 0, 1), np.clip((yy-800)/16, 0, 1)
    flagc = BL*(1-k1) + RD*k1*(1-k2) + GR*k2
    sh = .62 + .38*np.sin(yy*.55 + t*5) * .5 + .25*np.sin(xx*.05 - yy*.03 + t*3.2)
    led = flagc*dark*np.clip(sh, .25, 1.2)*np.clip((880-yy)/45, 0, 1)*(.35+1.5*lum)
    hill = (yy > 850)*(yy < 1085)*(1-sky)
    win = np.clip((lum - cv2.GaussianBlur(lum, (0, 0), 5)[..., None])*7 - .3, 0, 1)*hill*WN*np.array([.32,.68,1.],np.float32)
    lights = led*1.5 + win*.9; lights = lights + cv2.GaussianBlur(lights, (0, 0), 12)*.8
    glow = cv2.GaussianBlur(fw, (0, 0), 38)
    amb = cv2.resize(glow, (1, 1), interpolation=cv2.INTER_AREA).reshape(1, 1, 3)
    out = night + lights + (fw*1.05 + glow*.55)*sky
    refl = np.zeros_like(fw); src = (fw + lights*1.2)[:HZ][::-1]; m = min(H-HZ, len(src)); refl[HZ:HZ+m] = src[:m]
    refl = cv2.GaussianBlur(refl, (0, 0), sigmaX=5, sigmaY=26)
    rip = .35 + 1.3*np.clip(lum/ (cv2.GaussianBlur(lum,(0,0),14)[...,None]+1e-4) - .72, 0, .8)
    out += refl*rip*1.0*(yy > HZ+38) + amb*.35*(yy > HZ+38)*lum
    out = 1-np.exp(-1.25*np.clip(out, 0, None)); img = (np.clip(out, 0, 1)*255+np.random.rand(H,W,1)*.9).clip(0,255).astype(np.uint8)
    if still is not None: cv2.imwrite('stills/night.jpg', img); cv2.imwrite('stills/base.jpg', (b*255).astype(np.uint8)); break
    enc.stdin.write(img.tobytes())
if enc: enc.stdin.close(); enc.wait(); print('night ok')
