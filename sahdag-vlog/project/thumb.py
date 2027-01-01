import sys; from scenes import *
fr=next(frames('IMG_9211',5.55,.04,freeze=True)); fr=grade(zoom(fr,1.06,.5,.3,dy=230),'party')
g=np.ones((H,1,1),np.float32); g[:620,0,0]=np.linspace(.35,1,620); g[1150:,0,0]=np.linspace(1,.3,H-1150); fr=(fr*g).astype(np.uint8)
blit(fr,text('ŞAHDAĞ','play',190,'white',tr=10),540,480); 
blit(fr,text('GÖZLƏNTİ vs REALLIQ','anton',104,GOLD,stroke=7),540,1280)
blit(fr,text('yeni il vlogu 2027','playi',70,'white'),540,1400)
blit(fr,load('fine.jpg',430,crop=(291,0,580,282),border=12),250,1715,1,-7); blit(fr,load('monkey.jpg',520,crop=(10,285,915,765),border=12),770,1700,1,5)
Image.fromarray(fr).save(sys.argv[1],quality=93)
