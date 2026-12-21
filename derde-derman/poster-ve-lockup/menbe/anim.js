// Dərdə Dərman — 15 saniyəlik animasiyalı poster. window.setT(t) kadrı t saniyəsinə qoyur.
// Vaxt cədvəli (səs effektləri make_audio.py-da eyni anlara bağlıdır):
//  0.0  fon qaranlıqdan açılır, ürək döyüntüsü      0.3–1.5 kardioqram çəkilir (pik ≈ 0.95)
//  0.8  xaçlar                                      1.0 loqolar
//  1.6  həkim soldan                                2.0 aparıcı sağdan
//  3.1  aparıcının kartı                            3.9 qonağın kartı
//  5.0  tarix/saat zolağı (saat əqrəbi 5.2–6.2)     7.0, 11.0 şüşə parıltısı
//  9.0  kardioqram yenidən döyünür                  15.0 son
const TL={dur:15};
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const P=(t,a,d)=>clamp((t-a)/d);                       // 0→1 irəliləyiş
const eo=x=>1-Math.pow(1-x,3);                         // easeOutCubic
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;      // easeInOutCubic
const eb=x=>{const c1=1.4,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}; // easeOutBack
let R={};
async function loadAnim(){
 const $=id=>document.getElementById(id);
 R={bg:$('bg'),ecg:$('ecg'),x1:$('x1'),x2:$('x2'),pn1:$('pn1'),pn2:$('pn2'),cv:$('cv'),imA:$('imA'),imQ:$('imQ'),
  lgD:$('lgD'),lgA:$('lgA'),cH:$('cH'),cG:$('cG'),cB:$('cB'),hand:$('hand'),dt:$('dt'),tm:$('tm'),hR:$('hR'),
  hN:[0,1].map(i=>$('hN'+i)),gN:[0,1].map(i=>$('gN'+i)),gR:[0,1,2,3].map(i=>$('gR'+i)),
  sheen:[...document.querySelectorAll('.sheen')]};
 R.L=R.ecg.getTotalLength();R.ecg.style.strokeDasharray=R.L;
 for(const k of ['x1','x2','pn1','pn2','cv'])R[k].style.transformBox='fill-box',R[k].style.transformOrigin='center';
 window.setT=setT;
}
function line(e,t,a,dy=22){const p=eo(P(t,a,.5));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px)`;e.style.filter=p<1?`blur(${(1-p)*6}px)`:'none'}
function setT(t){
 // fon: qaranlıqdan açılır + yavaş "Ken Burns"
 const fi=eo(P(t,0,1.1));R.bg.style.opacity=fi;R.bg.style.transform=`scale(${1.13-0.09*fi+0.03*eio(P(t,1,14))})`;
 // kardioqram çəkilir, 9.0-da yenidən parlayır
 const d=eio(P(t,.3,1.2));R.ecg.style.strokeDashoffset=R.L*(1-d);
 const glow=Math.exp(-Math.pow((t-9.1)/.25,2))+Math.exp(-Math.pow((t-1.0)/.25,2))*.6;
 R.ecg.style.strokeOpacity=.75+.25*glow;R.ecg.style.strokeWidth=4+3*glow;
 // xaçlar və şüşə panellər
 const xc=eb(P(t,.8,.8));R.x1.style.opacity=P(t,.8,.5);R.x1.style.transform=`scale(${.6+.4*xc}) translateY(${Math.sin(t*.9)*6}px)`;
 const xc2=eb(P(t,1.0,.8));R.x2.style.opacity=P(t,1.0,.5);R.x2.style.transform=`scale(${.6+.4*xc2}) translateY(${Math.sin(t*1.1+1)*5}px)`;
 for(const [k,a] of [['pn1',1.2],['pn2',1.4],['cv',1.3]]){const p=eo(P(t,a,.9));R[k].style.opacity=p;R[k].style.transform=`translateY(${(1-p)*40}px)`}
 // loqolar
 for(const [e,a] of [[R.lgD,1.0],[R.lgA,1.15]]){const p=eo(P(t,a,.7));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*-40}px)`}
 // insanlar: həkim soldan, aparıcı sağdan; sonra çox yavaş yaxınlaşma
 const zq=1+0.025*eio(P(t,3,12));
 const q=eo(P(t,1.6,1.0));R.imQ.style.opacity=q;R.imQ.style.transform=`translateX(${(1-q)*-180}px) scale(${zq})`;R.imQ.style.transformOrigin='300px 900px';
 const a=eo(P(t,2.0,1.0));R.imA.style.opacity=a;R.imA.style.transform=`translateX(${(1-a)*180}px) scale(${zq})`;R.imA.style.transformOrigin='785px 900px';
 // kartlar
 const card=(e,a,dx)=>{const p=P(t,a,.6),s=eb(p);e.style.opacity=clamp(p*1.6);e.style.transform=`translateX(${(1-eo(p))*dx}px) scale(${.94+.06*s})`};
 card(R.cH,3.1,70);R.hN.forEach((e,i)=>line(e,t,3.3+i*.12));line(R.hR,t,3.6);
 card(R.cG,3.9,-70);R.gN.forEach((e,i)=>line(e,t,4.1+i*.12));R.gR.forEach((e,i)=>line(e,t,4.4+i*.12,16));
 const b=eo(P(t,5.0,.6));R.cB.style.opacity=b;R.cB.style.transform=`translateY(${(1-b)*70}px)`;
 line(R.dt,t,5.3);line(R.tm,t,5.5);
 R.hand.style.transform=`rotate(${-360*(1-eio(P(t,5.2,1.0)))}deg)`;
 // şüşə parıltısı
 const sw=Math.max(P(t,7.0,1.1)*(t<10?1:0),P(t,11.0,1.1)*(t>=10?1:0));
 R.sheen.forEach((e,i)=>{const p=clamp(sw*1.25-i*.12);e.style.transform=`translateX(${-160+p*480}%)`});
}
