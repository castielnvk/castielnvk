import sys,json,subprocess,urllib.parse
from concurrent.futures import ThreadPoolExecutor
def q(a):
    n,t=a; u='https://datasets-server.huggingface.co/search?dataset=1aurent%2Funsplash-lite&config=default&split=train&length=30&query='+urllib.parse.quote(t)
    r=subprocess.run(['curl','-s','-m','40',u],capture_output=True,text=True).stdout
    try: R=[x['row'] for x in json.loads(r)['rows']]
    except Exception: return n,r[:200]
    o=[]
    for x in R:
        p=x.get('photo',x) if isinstance(x.get('photo'),dict) else x; f=json.dumps(x); o.append(x)
    json.dump(o,open(n+'.json','w')); return n,len(o)
if __name__=='__main__':
    with ThreadPoolExecutor(6) as e: print(list(e.map(q,[('wreck','shipwreck rusty ship sea'),('wreck2','old rusted ship hull bow'),('ice','ice floes sea frozen dark'),('ice2','cracked ice ocean aerial'),('storm','dark stormy sea waves'),('ship','old ship fog sea'),('under','underwater wreck')])))
    print(json.dumps(json.load(open('wreck.json'))[0])[:1500])
