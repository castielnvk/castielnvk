import sys,subprocess
from common import V,GAPS,DUR
import numpy as np
n=int(sys.argv[1]);o=sys.argv[2]; ts=np.linspace(float(sys.argv[3]),float(sys.argv[4]),n*8); P=[]
for k in range(n): P.append(subprocess.Popen(['python3','render.py','still',','.join(f'{x:.2f}' for x in ts[k*8:k*8+8]),f'qc/r{k}.jpg']))
[p.wait() for p in P]
from PIL import Image
I=[Image.open(f'qc/r{k}.jpg') for k in range(n)]; im=Image.new('RGB',(1920,427*n)); [im.paste(x,(0,427*k)) for k,x in enumerate(I)]; im.save(o); print([round(float(x),1) for x in ts])
