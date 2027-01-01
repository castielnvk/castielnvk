import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
def get(a):
    col,id_,bb,w,h,ass,rs,out=a
    u=f"https://planetarycomputer.microsoft.com/api/data/v1/item/bbox/{bb}/{w}x{h}.png?collection={col}&item={id_}&"+'&'.join('assets='+x for x in ass)+f"&rescale={rs}&resampling=bilinear&dst_crs=EPSG:3857"
    return out,subprocess.run(['curl','-s','-g','-m','60','-o',out,'-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout
if __name__=='__main__':
    S=[(1987,'LT05_L2SP_167032_19870728_02_T1'),(1996,'LT05_L2SP_166032_19960627_02_T1'),(2010,'LT05_L2SP_166032_20100602_02_T1'),(2026,'LC08_L2SP_166032_20260801_02_T1')]
    A='49.62,40.14,50.42,40.66'; B='49.78,40.27,49.98,40.44'
    J=[('landsat-c2-l2',i,bb,w,h,('red','green','blue'),'7300,17500',f'{n}_{y}.png') for y,i in S for n,bb,w,h in (('a',A,720,620),('b',B,600,670))]
    with ThreadPoolExecutor(8) as e:
        for r in e.map(get,J): print(*r)
    from PIL import Image
    s=Image.new('RGB',(2400,1290))
    for k,(y,_) in enumerate(S):
        s.paste(Image.open(f'a_{y}.png').convert('RGB').resize((600,517)),(k*600,0)); s.paste(Image.open(f'b_{y}.png').convert('RGB'),(k*600,520))
    s.save('probe.jpg',quality=93)
