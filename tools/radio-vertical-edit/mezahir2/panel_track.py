# Build the Məzahir panel track (1611x1525, 30fps) for the 16:9 broadcast composite.
import numpy as np, cv2, json, subprocess, sys
W14 = sys.argv[1]; SRC = sys.argv[2]; OUT = sys.argv[3]
al = json.load(open(f'{W14}/align.json'))
OFF = {k: al[k]['off'] for k in ['v1', 'v2', 'v3']}
HGT = {'v1': 1190, 'v2': 1188, 'v3': 1198}
SHIFT = {'v1': (0.51, 1.73), 'v2': (0.0, 0.0), 'v3': (0.47, 3.28)}
CUTS = [59.40, 116.70]; XF = 0.4
TOTAL = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{SRC}/v0.bin'], capture_output=True, text=True).stdout)
FPS = 30; NF = int(round(TOTAL*FPS))
PW, PH = 1611, 1525; CY0 = 24; CH = int(round(1206*PH/PW))
M = {k: np.load(f'{W14}/{k}_M.npy') for k in OFF}; D2 = {k: np.load(f'{W14}/{k}_D2f.npy') for k in OFF}
RM = np.load(f'{W14}/ring_mask.npy')[..., None]; RB = np.load(f'{W14}/ring_bg.npy'); RG = np.load(f'{W14}/ring_gain.npy')
class Rd:
    def __init__(s, k, t0):
        s.k = k; s.h = HGT[k]; s.n = 1206*s.h*3
        s.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{t0-OFF[k]:.4f}', '-i', f'{SRC}/{k}.bin', '-vf', f'fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, bufsize=10**8)
        s.last = None
    def next(s):
        b = s.p.stdout.read(s.n)
        if len(b) == s.n: s.last = np.frombuffer(b, np.uint8).reshape(s.h, 1206, 3)
        return s.last
def clean(k, fr):
    f = fr.astype(np.float32); m = M[k][..., None]
    f = (f-255*m)/(1-m)-D2[k]
    if k == 'v3': f = f*(1-RM)+np.clip(RB*RG, 0, 255)*RM
    dx, dy = SHIFT[k]
    if dx or dy: f = cv2.warpAffine(f, np.float32([[1, 0, -dx], [0, 1, -dy]]), (1206, HGT[k]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    f = np.clip(f[CY0:CY0+CH], 0, 255).astype(np.uint8)
    return f
def grade(f):
    lab = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
    s = 0.85
    L = (lab[..., 0]-135.1)*(59.2/69.4)+129.3
    lab[..., 0] = lab[..., 0]*(1-s)+L*s; lab[..., 1] += 1.4*s; lab[..., 2] -= 4.4*s
    f = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
    return cv2.resize(f, (PW, PH), interpolation=cv2.INTER_LANCZOS4)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{PW}x{PH}', '-r', str(FPS), '-i', '-',
                        '-c:v', 'libx264', '-preset', 'slow', '-crf', '10', '-pix_fmt', 'yuv444p', OUT], stdin=subprocess.PIPE)
readers = {}
def get(k, t):
    if k not in readers: readers[k] = Rd(k, t)
    return clean(k, readers[k].next())
for n in range(NF):
    t = n/FPS
    if t < CUTS[0]-XF/2: srcs = [('v1', 1)]
    elif t < CUTS[0]+XF/2: a = (t-(CUTS[0]-XF/2))/XF; srcs = [('v1', 1-a), ('v2', a)]
    elif t < CUTS[1]-XF/2: srcs = [('v2', 1)]
    elif t < CUTS[1]+XF/2: a = (t-(CUTS[1]-XF/2))/XF; srcs = [('v2', 1-a), ('v3', a)]
    else: srcs = [('v3', 1)]
    for k in list(readers):
        if k not in [s[0] for s in srcs]: readers[k].p.kill(); del readers[k]
    acc = None
    for k, w in srcs:
        f = get(k, t).astype(np.float32)*w
        acc = f if acc is None else acc+f
    enc.stdin.write(grade(np.clip(acc, 0, 255).astype(np.uint8)).tobytes())
    if n % 300 == 0: print('frame', n, '/', NF, flush=True)
enc.stdin.close(); enc.wait(); print('done', NF)
