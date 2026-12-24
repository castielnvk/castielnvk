import sys,os,time,numpy as np,cv2,onnxruntime as ort
o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('T','2'))
s=ort.InferenceSession(os.path.expanduser('~/.u2net/isnet-general-use.onnx'),o,providers=['CPUExecutionProvider']);n=s.get_inputs()[0].name
def seg(bgr):
    H,W=bgr.shape[:2];x=cv2.resize(bgr,(1024,1024))[:,:,::-1].astype(np.float32)/255-.5
    m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min()+1e-6)
    return cv2.resize(m,(W,H))
if __name__=="__main__":
    im=cv2.imread(sys.argv[1]);t=time.time();m=seg(im);print(round(time.time()-t,2),'s');cv2.imwrite('m.png',np.hstack([im,(im*m[...,None]).astype(np.uint8)]))
