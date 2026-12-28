import sys,torch,soundfile as sf,numpy as np
torch.set_num_threads(4)
from demucs.pretrained import get_model
from demucs.apply import apply_model
m=get_model("htdemucs"); vi=m.sources.index("vocals")
for n in sys.argv[1:]:
    x,sr=sf.read(f"work/sep/n{n}.wav",always_2d=True); x=np.repeat(x,2,1)[:,:2] if x.shape[1]==1 else x; t=torch.tensor(x.T,dtype=torch.float32); r=t.mean(0)
    o=apply_model(m,((t-r.mean())/r.std())[None],shifts=1,split=True)[0]*r.std()+r.mean(); v=o[vi].numpy().T; sf.write(f"work/sep/voc{n}.wav",v,sr); q=v.mean(1)
    print(n,[int(20*np.log10(np.sqrt((q[i:i+sr//2]**2).mean())+1e-6)) for i in range(0,len(q),sr//2)],flush=True)
