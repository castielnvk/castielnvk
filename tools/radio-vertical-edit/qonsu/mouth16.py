import cv2, json, numpy as np, subprocess
W_,H_=1920,1080; FPS=10
P={'L':(82,127,896,895),'R':(1030,127,1837,895)}
casc=cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
p=subprocess.Popen(['ffmpeg','-v','error','-i','/workspace/castielnvk/src_dl7/insta.mp4','-vf',f'fps={FPS},scale={W_}:{H_}','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
n=W_*H_; i=0; out=[]; box={}; prev={}
while True:
    b=p.stdout.read(n)
    if len(b)<n: break
    g=np.frombuffer(b,np.uint8).reshape(H_,W_); t=i/FPS; row={'t':t}
    for k,(x0,y0,x1,y1) in P.items():
        sub=g[y0:y1,x0:x1]
        if i%10==0 or k not in box:
            d=casc.detectMultiScale(sub,1.1,5,minSize=(140,140))
            if len(d): box[k]=max(d,key=lambda r:r[2]*r[3])
        row[k+'f']=[int(v) for v in box[k]] if k in box else None
        if k not in box: row[k]=0; continue
        x,y,w,h=box[k]
        m=sub[y+int(h*.62):y+int(h*1.02),x+int(w*.22):x+int(w*.78)].astype(np.int16)
        u=sub[y+int(h*.15):y+int(h*.5),x+int(w*.15):x+int(w*.85)].astype(np.int16)
        if k in prev and prev[k][0].shape==m.shape and prev[k][1].shape==u.shape:
            row[k]=float(np.abs(m-prev[k][0]).mean()-0.6*np.abs(u-prev[k][1]).mean())
        else: row[k]=0.0
        prev[k]=(m,u)
    out.append(row); i+=1
json.dump(out,open('mouth.json','w')); print(len(out))
