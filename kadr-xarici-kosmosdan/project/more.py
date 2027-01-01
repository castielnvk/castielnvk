import json,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from fetch import win,s2,get,P,SEL
from cities import CT,q,K
R={r[0]:r for r in json.load(open('csel.json'))}; J=[]
for k in('agd','fuz','sus'): J+=[(*a[:6],'0,5850',a[7]) for a in s2(f'{k}2020_0',R[k][3][0][2],win(*CT[k][1:]),1080,1920)]
for y in range(2017,2022): J+=[(*a[:6],'0,5850',a[7]) for a in s2(f'P{y}_0',SEL['s2'][str(y)]['T39TVE'][0][2],P,1080,1920)]
for a in J:
    if os.path.exists(a[7]): os.remove(a[7])
for k in('sum','lan'):                                  # the window crosses a tile edge: same-day neighbour tiles
    n,x,y,w=CT[k]; day=R[k][2][0][2].split('_')[2][:8]; f=q('sentinel-2-l2a',[x,y-w*.55],f'{day[:4]}-{day[4:6]}-{day[6:]}/{day[:4]}-{day[4:6]}-{day[6:]}',20); t0=R[k][2][0][2].split('_')[4]
    i=[z['id'] for z in f if z['id'].split('_')[4]!=t0]; print(k,t0,i[:3])
    if i: J+=s2(f'{k}2026_1',i[0],win(x,y,w),1080,1920)
J+=s2('agd2026b_0',R['agd'][2][2][2],win(*CT['agd'][1:]),1080,1920)
def night(a):
    y,d=a; o=f'n/az{y}_{d}.png'
    subprocess.run(['curl','-s','-m','60','-o',o,f"https://gibs.earthdata.nasa.gov/wms/epsg3857/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.3.0&LAYERS=VIIRS_SNPP_GapFilled_BRDF_Corrected_DayNightBand_Radiance&STYLES=&CRS=EPSG:3857&BBOX=4940000,4268000,5660000,5548000&WIDTH=1440&HEIGHT=2560&FORMAT=image/png&TIME={d}"]); return o,os.path.getsize(o)
N=[(y,f'{y}-{m}') for y in(2019,2026) for m in('08-30','09-04','09-12','09-22','09-28','10-02','10-10')]
with ThreadPoolExecutor(12) as e:
    b=list(e.map(night,N)); r=list(e.map(get,J))
print([x[1] for x in b]); print('failed',[x for x in r if x[1]!='200'])
