"""1080x1920 cover for v4: party frame + the two dancing meme stickers"""
from trend import *
fr=next(read('IMG_9212',12.9,1,0,1)); fr=zoom(grade(fr,'party'),1.12,.45,.5).copy()
g=np.linspace(1,0,620)[:,None,None]; fr[:620]=(fr[:620]*(1-.55*g)).astype(np.uint8); fr[1250:]=(fr[1250:]*(1-.6*np.linspace(0,1,670)[:,None,None])).astype(np.uint8)
blit(fr,text('ŞAHDAĞ','play',190,'#FFF6E4',tr=6),540,330)
blit(fr,text('yeni ili sakit qarşılayacaqdım','sub',56,'white',stroke=3,scol=(0,0,0,150)),540,480)
for n,w,x,y in(('toothless_1',700,270,1480),('happycat_1',640,820,1490)): blit(fr,list(sticker(n,w,1.2,14,1,228))[0],x,y)
Image.fromarray(fr).save('../Sahdag_Vlog_2027_cover.jpg',quality=93,subsampling=0)
