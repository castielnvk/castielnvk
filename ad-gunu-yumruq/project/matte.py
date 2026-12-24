"""Hand cut-out masks for every source frame -> $TMPD/matte.npy. 'test' = 6 frames only."""
import os,sys,time,subprocess as sp,numpy as np,cv2,onnxruntime as ort
os.environ["HF_HUB_DISABLE_XET"]="1"
from huggingface_hub import hf_hub_download
from concurrent.futures import ThreadPoolExecutor
T=os.environ["TMPD"]
b=sp.run(["ffmpeg","-v","error","-i","source_clip.mp4","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,1280,720,3)
def net(repo):
    o=ort.SessionOptions(); o.intra_op_num_threads=2
    return ort.InferenceSession(hf_hub_download(repo,"onnx/model.onnx"),o)
def run(s,f,kind):
    x=cv2.resize(f,(1024,1024)).astype(np.float32)/255
    x=(x-[.485,.456,.406])/[.229,.224,.225] if kind=="b" else x-.5
    y=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze()
    if kind=="b" and (y.min()<0 or y.max()>1): y=1/(1+np.exp(-y))
    return (cv2.resize(y,(720,1280)).clip(0,1)*255).astype(np.uint8)
kind=sys.argv[1]; s=net({"b":"onnx-community/BiRefNet_lite-ONNX","i":"imgly/isnet-general-onnx"}[kind])
test="test" in sys.argv; idx=[20,60,90,103,115,130,200] if test else range(len(F))
t=time.time()
with ThreadPoolExecutor(2) as ex: M=list(ex.map(lambda i:run(s,F[i],kind),idx))
print(kind,(time.time()-t)/len(M),"s/frame")
if test:
    im=[np.where((m[...,None]>0),(F[i]*(m[...,None]/255.)+np.array([0,200,0])*(1-m[...,None]/255.)),[0,200,0]).astype(np.uint8) for i,m in zip(idx,M)]
    cv2.imwrite(T+f"/mt_{kind}.png",cv2.resize(np.hstack(im),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA)[...,::-1])
else: np.save(T+"/matte.npy",np.stack(M))
