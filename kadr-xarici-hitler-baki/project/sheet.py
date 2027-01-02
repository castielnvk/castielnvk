import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
ts=sys.argv[2:]; K=4; C=[ts[i::K] for i in range(K)]
list(ThreadPoolExecutor(K).map(lambda k: subprocess.run(['python3','render.py','still',','.join(C[k]),f'qc/_{k}.png']),range(K)))
I=[Image.open(f'qc/_{k}.png') for k in range(K)]; R=10; n=len(ts); im=Image.new('RGB',(R*240,-(-n//R)*427))
for i in range(n): im.paste(I[i%K].crop((i//K*240,0,i//K*240+240,427)),(i%R*240,i//R*427))
im.save(sys.argv[1],quality=90)
