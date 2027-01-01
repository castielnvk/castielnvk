import sys,os,math; os.chdir('../sat'); sys.path.insert(0,'.'); from fetch import get,win; os.chdir('../neft')
from concurrent.futures import ThreadPoolExecutor
a,b,c,d=map(float,win(49.875,40.365,.25).split(',')); m=lambda la: math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2))); im=lambda y: math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2); mid=im((m(b)+m(d))/2)
J=[('sentinel-2-l2a',f'S2C_MSIL2A_20260916T072611_R049_T39{t}_20260916T105811',bb,1080,1920,('B04','B03','B02'),'950,6800',f'sat/b{i}{t}.png') for t in('TUE','TVE') for i,bb in enumerate((f'{a},{mid},{a+.125},{d}',f'{a+.125},{mid},{c},{d}',f'{a},{b},{a+.125},{mid}',f'{a+.125},{b},{c},{mid}'))]
with ThreadPoolExecutor(8) as e: print([r[1] for r in e.map(get,J)])
from PIL import Image
o=Image.new('RGB',(2160,3840))
for i in range(4):
    x=Image.open(f'sat/b{i}TUE.png').convert('RGBA'); x.alpha_composite(Image.open(f'sat/b{i}TVE.png').convert('RGBA')); o.paste(x.convert('RGB'),((i%2)*1080,(i//2)*1920))
o.save('ph/full_baku.jpg',quality=96)
