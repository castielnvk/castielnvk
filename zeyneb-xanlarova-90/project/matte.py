import os,subprocess as sp,numpy as np,cv2,onnxruntime as ort
os.environ["HF_HUB_DISABLE_XET"]="1"
from huggingface_hub import hf_hub_download
from concurrent.futures import ThreadPoolExecutor
o=ort.SessionOptions(); o.intra_op_num_threads=2; s=ort.InferenceSession(hf_hub_download("imgly/isnet-general-onnx","onnx/model.onnx"),o); inp=s.get_inputs()[0].name
# name: (clip, t0, t1, bottom crop fraction, single frame?)
J={"reagan1":("p_reagan",2.3,0,1,1),"reagan2":("p_trio",.8,0,.75,1),"crown":("p_crown",3,0,.86,1),"port":("p_port",.3,0,1,1),"cape":("p_cape",3.5,0,.75,1),"redbg":("p_redbg",3.2,0,1,1),"leyli":("p_leyli",.5,0,.75,1),"asli":("p_leyli",2.8,0,.75,1),"chin":("p_reagan",.6,0,.87,1),
"fan":("p_fan",1.7,4.9,.86,0),"kaftan":("kaftan",0,2.5,1,0),"kaftan2":("kaftan2",0,2.6,1,0),"smile2":("smile2",0,2.6,.9,0),"hat":("hat",.1,2.6,1,0),"gold":("p_gold",1.3,3.8,.75,0)}
def run(f):
    h,w=f.shape[:2]; x=cv2.resize(f,(1024,1024)).astype(np.float32)/255-.5
    return (cv2.resize(s.run(None,{inp:x.transpose(2,0,1)[None]})[0].squeeze(),(w,h)).clip(0,1)*255).astype(np.uint8)
for n,(c,a,b,cr,one) in J.items():
    p=f"clips/{c}.mp4"; w,h=map(int,sp.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.split(","))
    F=np.frombuffer(sp.run(["ffmpeg","-v","error","-ss",str(a),"-i",p]+(["-frames:v","1"] if one else ["-t",str(b-a)])+["-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3)[:,:int(h*cr)]
    with ThreadPoolExecutor(2) as ex: M=np.stack(list(ex.map(run,F)))
    np.savez(f"mt/{n}.npz",f=F,m=M); print(n,F.shape,flush=True)
