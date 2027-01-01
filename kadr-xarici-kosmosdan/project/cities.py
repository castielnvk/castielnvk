import json,subprocess
from concurrent.futures import ThreadPoolExecutor
from fetch import win,ls,s2,get
CT=dict(sum=('Sumqayıt',49.655,40.590,.13),gan=('Gəncə',46.365,40.685,.14),nax=('Naxçıvan',45.412,39.215,.11),min=('Mingəçevir',47.045,40.785,.14),lan=('Lənkəran',48.855,38.750,.10),sek=('Şəki',47.170,41.198,.09),agd=('Ağdam',46.945,39.995,.11),fuz=('Füzuli',47.145,39.605,.09),sus=('Şuşa',46.752,39.765,.08))
def q(col,pt,dt,cc):
    b=dict(collections=[col],intersects=dict(type='Point',coordinates=pt),datetime=dt,limit=100,query={'eo:cloud_cover':{'lt':cc}})
    for _ in range(3):
        try: return json.loads(subprocess.run(['curl','-s','-m','40','-X','POST','-H','Content-Type: application/json','-d',json.dumps(b),'https://planetarycomputer.microsoft.com/api/stac/v1/search'],capture_output=True).stdout)['features']
        except Exception: pass
    return []
K=lambda f:(round(f['properties']['eo:cloud_cover'],1),f['properties']['datetime'][:10],f['id'])
def one(k):
    n,x,y,w=CT[k]; o=[]
    a=sorted(K(f) for f in sum((q('landsat-c2-l2',[x,y],f'{r}-05-15/{r}-10-15',12) for r in (1986,1987,1988,1989,1990)),[]))
    b=sorted(K(f) for f in q('sentinel-2-l2a',[x,y],'2026-05-15/2026-10-20',4)); c=sorted(K(f) for f in q('sentinel-2-l2a',[x,y],'2019-05-15/2020-09-20',3)) if k in('agd','fuz','sus') else []
    return k,a[:3],b[:3],c[:2]
if __name__=='__main__':
    with ThreadPoolExecutor(5) as e: R=list(e.map(one,CT))
    J=[]; json.dump(R,open('csel.json','w'))
    for k,a,b,c in R:
        print(CT[k][0],[z[:2] for z in a],[z[:2] for z in b],[z[:2] for z in c]); bb=win(*CT[k][1:])
        if a: J+=ls(f'{k}1988_0',a[0][2],bb,1080,1920)
        if b: J+=s2(f'{k}2026_0',b[0][2],bb,1080,1920)
        if c: J+=s2(f'{k}2020_0',c[0][2],bb,1080,1920)
    with ThreadPoolExecutor(8) as e: print('failed',[r for r in e.map(get,J) if r[1] not in('200','have')])
