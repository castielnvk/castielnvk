import sys
D=sys.argv[1]
K=190/440
H={1:(92,185,42),2:(32,145,52),3:(45,155,58),4:(55,175,62),5:(83,187,85),6:(15,155,80),7:(10,102,55),8:(22,140,85),9:(10,135,45)}
H[1]=((371-200)*K,(594-200)*K,(320-140)*K);H[7]=((228-200)*K,(508-200)*K,(290-140)*K)
order=[9,5,1, 3,6,2, 4,7,8]
col=['#0f4d39','#8f1626','#EFE0C2','#EFE0C2','#0f4d39','#8f1626','#8f1626','#EFE0C2','#0f4d39']
W,h,Y,hh=360,272,584,178
t=''
for n,i in enumerate(order):
  a,b,c=H[i];top=a/K+200-110;chin=b/K+200-110;cx=c/K+140;s=hh/(chin-top)
  t+=f'<div class="abs" style="overflow:hidden;left:{n%3*W}px;top:{Y+n//3*h}px;width:{W}px;height:{h}px;background:{col[n]}"><img style="position:absolute;max-width:none;width:{720*s:.1f}px;left:{W/2-cx*s:.1f}px;top:{38-top*s:.1f}px" src="ny/{i}.png"></div>\n'
s=open(D+'/K_93.html').read();css=s[:s.index('</style>')].replace('background:#000}','background:#0a2a1f}',1)
css+='.bot{top:1452px;text-align:center}.bot .k{padding-left:.34em}</style></head><body><div class="c">\n<div class="abs mast">KƏŞFET</div>\n'+t
css+='<div class="abs iss"><span>NO. 130</span><span>ARAZ 103.3 FM</span><span>DEKABR</span></div>\n<div class="abs bot"><div class="k">BAYRAM BURAXILIŞI · 2027</div><div class="t" style="font-size:88px">Yeni iliniz mübarək!</div></div>\n</div></body></html>'
open(D+'/K_130.html','w').write(css)
