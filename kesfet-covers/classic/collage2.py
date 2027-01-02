import sys
D=sys.argv[1];K=140/480
H={1:(20,92,102),2:(25,107,53),3:(36,118,70),4:(58,123,51),5:(22,102,46),7:(28,110,67),8:(48,130,45)}
H={i:(a/K+160,b/K+160,c/K+130) for i,(a,b,c) in H.items()};H[6]=(290,552,360)
G,R,C='#0f4d39','#8f1626','#EFE0C2'
order=[5,1,7,3, 2,8,6,4];col=[G,C,R,C, R,G,C,G]
W,h,Y,hh=270,252,584,162
t=''
for n,i in enumerate(order):
  a,b,c=H[i];s=hh/(b-a);top=a-110
  t+=f'<div class="abs" style="overflow:hidden;left:{n%4*W}px;top:{Y+n//4*h}px;width:{W}px;height:{h}px;background:{col[n]}"><img style="position:absolute;max-width:none;width:{720*s:.1f}px;left:{W/2-c*s:.1f}px;top:{36-top*s:.1f}px" src="ny2/{i}.png"></div>\n'
for n,(f,w,a,b,c,co) in enumerate([('a',250,30,183,None,C),('b',300,67,198,138,R),('c',348,102,257,138,C)]):
  s=195/(b-a);x=0 if c is None else 180-c*s
  t+=f'<div class="abs" style="overflow:hidden;left:{n*360}px;top:{Y+2*h}px;width:360px;height:322px;background:{co}"><img style="position:absolute;max-width:none;width:{w*s:.1f}px;left:{x:.1f}px;top:{34-a*s:.1f}px" src="ny2/{f}.png"></div>\n'
s=open(D+'/K_130.html').read();i=s.index('<div class="abs" style="overflow');j=s.index('<div class="abs iss">')
s=s[:i]+t+s[j:];s=s.replace('NO. 130','NO. 131').replace('· I HİSSƏ','· II HİSSƏ').replace('.bot{top:1452px','.bot{top:1462px')
open(D+'/K_131.html','w').write(s)
