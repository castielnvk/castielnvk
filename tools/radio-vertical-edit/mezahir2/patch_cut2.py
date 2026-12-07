import sys, numpy as np, cv2
src = open('/workspace/castielnvk/tools/radio-vertical-edit/mezahir2/panel_track.py').read()
src = src[:src.index('enc = subprocess')]
sys.argv = ['x', sys.argv[1], sys.argv[2], '/dev/null']
exec(src)
T0, T1, CUT = 116.40, 117.00, 116.70
readers = {}
def get(k, t):
    if k not in readers: readers[k] = Rd(k, t)
    return clean(k, readers[k].next())
n0 = int(round(T0*FPS)); n1 = int(round(T1*FPS))
for n in range(n0, n1):
    t = n/FPS
    k = 'v2' if t < CUT else 'v3'
    f = grade(get(k, t))
    cv2.imwrite(f'/tmp/claude-0/s/567811861160/scratchpad/w15/patch/p{n}.png', f)
print('ok', n0, n1)
