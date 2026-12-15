import numpy as np, cv2
def grade(bgr):
    lab=cv2.cvtColor(bgr,cv2.COLOR_BGR2LAB).astype(np.float32)
    lab[...,0]=lab[...,0]*0.92+16
    lab[...,1]=128+(lab[...,1]-128)*0.9
    lab[...,2]=128+(lab[...,2]-128)*0.9-3
    return cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
