import subprocess,concurrent.futures as cf
V='/workspace/castielnvk/src_dl8/new.mp4'
# (start frame, end frame, L source start s | None, R kind, R source start s)
F=lambda t:round(t*30)
ins=[(12.0,13.9,86.0),(27.4,29.9,88.0),(41.0,43.3,90.6),(69.1,72.9,93.9)]
seg=[];c=0
for a,b,s in ins: seg+=[(c,F(a),None,None,0),(F(a),F(b),s,None,0)]; c=F(b)
seg+=[(c,F(74.0),None,None,0),(F(74.0),F(84.0),None,'full',74.0),(F(84.0),F(84.5),None,'hold',83.96),(F(84.5),F(107.1),84.5,'box',84.5)]
def mk(i):
    a,b,l,k,s=seg[i]; n=b-a; out=f'p{i}.mp4'; bl=f'color=black:s=1430x1360:r=30'
    inp=[];fc=[]
    if l is not None: inp+=['-ss',str(l),'-t',str(n/30+.2),'-i',V]; fc.append(f'[{len(inp)//6}:v]'.replace('1:v','0:v',1)+'fps=30,crop=1599:1520:179:262,scale=1430:1360[L]')
    else: fc.append(bl+'[L]')
    if k=='box': fc[0]='[0:v]fps=30,split[a][b];[a]crop=1599:1520:179:262,scale=1430:1360[L]'; fc.append('[b]crop=1599:1520:2068:262,scale=1430:1360[R]')
    elif k in('full','hold'):
        inp+=['-ss',str(s),'-t',str(n/30+.2 if k=='full' else .05),'-i',V]
        fc.append('[0:v]fps=30,crop=1872:1780:1200:10,scale=1430:1360'+(',tpad=stop_mode=clone:stop=60' if k=='hold' else '')+'[R]')
    else: fc.append(bl+'[R]')
    fc.append('[L][R]hstack=2,format=yuv420p[o]')
    subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map','[o]','-frames:v',str(n),'-r','30','-c:v','libx264','-preset','veryfast','-crf','13','-g','30',out],check=True); return out
with cf.ThreadPoolExecutor(3) as ex: outs=list(ex.map(mk,range(len(seg))))
open('p.txt','w').write(''.join(f"file '{o}'\n" for o in outs))
subprocess.run('ffmpeg -v error -y -f concat -i p.txt -c copy main2.mp4',shell=True,check=True)
print(seg)
