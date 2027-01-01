import json,math,os,subprocess
from concurrent.futures import ThreadPoolExecutor
def win(lon,lat,w):                                   # 9:16 window in web-mercator
    my=math.degrees(math.log(math.tan(math.pi/4+math.radians(lat)/2))); h=w*16/9; f=lambda m: math.degrees(2*math.atan(math.exp(math.radians(m)))-math.pi/2)
    return f'{lon-w/2:.5f},{f(my-h/2):.5f},{lon+w/2:.5f},{f(my+h/2):.5f}'
A=win(49.90,40.37,.63); P=win(50.335,40.455,.17); C=dict(bul=win(49.856,40.362,.085),ags=win(49.897,40.386,.06),sta=win(49.919,40.428,.06))
SEL=json.load(open('sel.json')); OLD=json.load(open('scenes.json'))
def get(a):
    col,i,bb,w,h,ass,rs,out=a
    if os.path.exists(out) and os.path.getsize(out)>20000: return out,'have'
    u=f"https://planetarycomputer.microsoft.com/api/data/v1/item/bbox/{bb}/{w}x{h}.png?collection={col}&item={i}&"+'&'.join('assets='+x for x in ass)+f"&rescale={rs}&resampling=cubic&dst_crs=EPSG:3857"
    for _ in range(3):
        r=subprocess.run(['curl','-s','-g','-m','70','-o',out,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if r=='200': break
    return out,r
LR=(('c',('red','green','blue')),('w',('swir16','nir08','green'))); SR=(('c',('B04','B03','B02')),('w',('B11','B08','B03')))
def ls(tag,i,bb,w,h): return [('landsat-c2-l2',i,bb,w,h,a,'7000,23000',f'w/{tag}_{k}.png') for k,a in LR]
def s2(tag,i,bb,w,h): return [('sentinel-2-l2a',i,bb,w,h,a,'950,6800',f'w/{tag}_{k}.png') for k,a in SR]
J=[]
def best(y): return [x[2] for x in SEL['ls'].get(str(y),[])] 
for y in range(1988,2027):
    ids=best(y)[:1] if best(y) else None
    if y>=2017: ids=[x[4] for x in OLD[str(y)] if x[4][:4] in('LC08','LC09')][:1]
    if not ids: ids=[x[4] for x in OLD[str(y)]][:3]
    for k,i in enumerate(ids):
        J+=ls(f'A{y}_{k}',i,A,1800,3200)
        if 1995<=y<=2016: J+=ls(f'P{y}_{k}',i,P,1080,1920)
for y in range(2017,2027): J+=s2(f'P{y}_0',SEL['s2'][str(y)]['T39TVE'][0][2],P,1080,1920)
for n,bb in C.items():
    J+=ls(f'{n}1988_0',best(1988)[0],bb,1080,1920)+s2(f'{n}2026_0','S2C_MSIL2A_20260916T072611_R049_T39TUE_20260916T105811',bb,1080,1920)
for k,t in enumerate(('TUE','TVE')): J+=s2(f'B2026_{k}',f'S2C_MSIL2A_20260916T072611_R049_T39{t}_20260916T105811',win(49.875,40.365,.25),1620,2880)
if __name__=='__main__':
    print(len(J)); 
    with ThreadPoolExecutor(12) as e: bad=[r for r in e.map(get,J) if r[1] not in('200','have')]
    print('failed',bad)
