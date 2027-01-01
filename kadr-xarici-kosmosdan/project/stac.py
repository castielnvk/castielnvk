import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
def q(y):
    b=dict(collections=['landsat-c2-l2'],intersects=dict(type='Point',coordinates=[49.95,40.37]),datetime=f'{y}-04-01/{y}-10-31',limit=100,query={'eo:cloud_cover':{'lt':8}})
    r=subprocess.run(['curl','-s','-m','40','-X','POST','-H','Content-Type: application/json','-d',json.dumps(b),'https://planetarycomputer.microsoft.com/api/stac/v1/search'],capture_output=True).stdout
    try: f=json.loads(r)['features']
    except Exception: return y,r[:120]
    return y,sorted((round(x['properties']['eo:cloud_cover'],1),x['properties']['datetime'][:10],x['properties']['platform'],x['properties'].get('landsat:wrs_path'),x['id']) for x in f)
if __name__=='__main__':
    with ThreadPoolExecutor(6) as e:
        R=dict(e.map(q,range(1984,2027)))
    json.dump(R,open('scenes.json','w'))
    for y,v in sorted(R.items()): print(y,len(v),v[:3] if isinstance(v,list) else v)
