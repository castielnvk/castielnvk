from render import *
f=azv('az2026',47.62,39.0,6.3)*1.1+azl(47.62,39.0,6.3)*np.array([.94,.80,.54],np.float32)*.8; g=issv(1.15,1830,1500)
fr=f.copy(); m=np.clip((YY*1920-900)/90,0,1)[...,None]; n=np.zeros_like(fr); n[900:]=g[520:1540]; fr=fr*(1-m)+n*m
band=np.exp(-((YY*1920-960)/330)**4)[...,None]; fr*=1-.80*band
plogo(fr,300,560,1)
put(fr,'38 YENİ İL',IN,38,GO,W/2,760,1,16); fr[790:793,440:640]=np.array(GO)/255
PB='../king/fonts/package/700Bold/PlayfairDisplay_700Bold.ttf'
put(fr,'AZƏRBAYCAN',PB,138,IV,W/2,930); put(fr,'KOSMOSDAN',PB,138,GO,W/2,1075); put(fr,'1988 → 2027' if False else '1988 — 2027',CI,78,IV,W/2,1190)
Image.fromarray((np.clip(fr,0,1)*255).astype(np.uint8)).save('Azerbaycan_kosmosdan_cover.jpg',quality=95); Image.open('Azerbaycan_kosmosdan_cover.jpg').resize((506,900)).save('qc/th.jpg')
