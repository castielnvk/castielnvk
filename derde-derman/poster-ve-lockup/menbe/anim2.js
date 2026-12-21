// Dərdə Dərman — kapsul (D) və kardioqram (C) posterlərinin 15 saniyəlik animasiyası.
// poster.html?v=C|D&r=1&a=1 açılanda yüklənir; window.setT(t) kadrı t saniyəsinə qoyur.
// Vaxtlar anim.js (klinika variantı) ilə eynidir ki, səs effektləri də uyğun gəlsin:
//  0.0 açılış, ürək döyüntüsü · 0.3–1.5 kardioqram (C) · 1.0/1.15 loqolar
//  1.6 qonaq soldan · 2.0 aparıcı sağdan · 3.1 aparıcının adı · 3.9 qonağın adı + vəzifəsi
//  5.0 alt zolaq (tarix 5.3, saat 5.5) · 7.0, 11.0 işıq parıltısı · 9.0 təkrar döyüntü
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const P=(t,a,d)=>clamp((t-a)/d);
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c1=1.4,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const pulse=t=>Math.exp(-Math.pow((t-9.1)/.25,2))+Math.exp(-Math.pow((t-1.0)/.25,2))*.6;
let A={},VAR;
// transform atributu olan elementi CSS ilə hərəkət etdirmək üçün ayrıca <g>-yə bükürük
function wrap(e){const g=document.createElementNS(NS,'g');e.parentNode.insertBefore(g,e);g.appendChild(e);return g}
const $=id=>document.getElementById(id);
function initAnim(v){VAR=v;const R=$('S');document.body.style.background=v==='C'?'#F0F5F1':'#061E14';
 // işıq parıltısı qatı
 R.insertAdjacentHTML('afterbegin','<defs><linearGradient id="shG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>');
 const sh=el('g',{id:'sheen'},R);el('rect',{x:-200,y:-600,width:260,height:3200,fill:'url(#shG)',transform:'rotate(18 540 960)'},sh);
 A.sheen=sh.firstChild;A.sheenG=sh;
 A.bg=$('bg');A.lg=[...$('lg').children].map(wrap);
 A.g=[...$('gTx').children];A.h=[...$('hTx').children];
 const ft=[...$('ft').children];A.ftLine=ft[0];A.ftT=ft.slice(1);
 A.ftLine.style.strokeDasharray=1000;
 if(v==='C'){A.top=$('top');A.bot=$('bot');A.spot=$('spot');A.ecg=$('ecg');A.L=A.ecg.getTotalLength();A.ecg.style.strokeDasharray=A.L;
  A.pA=$('pA');A.pQ=$('pQ')}
 else{A.fQ=$('fQ');A.fA=$('fA');
  for(const k of ['fQ','fA']){const f=A[k];A[k+'rim']=f.querySelector('.rim');A[k+'img']=f.querySelector('image');
   A[k+'rimL']=A[k+'rim'].getTotalLength();A[k+'rim'].style.strokeDasharray=A[k+'rimL']}}
 window.setT=setT}
function line(e,t,a,dy=22){const p=eo(P(t,a,.5));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px)`;e.style.filter=p<1?`blur(${(1-p)*6}px)`:'none'}
function setT(t){
 // loqolar yuxarıdan
 A.lg.forEach((e,i)=>{const p=eo(P(t,1.0+i*.15,.7));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*-40}px)`});
 // adlar: əvvəl aparıcı, sonra qonaq + tam vəzifəsi sətir-sətir
 A.h.forEach((e,i)=>line(e,t,3.1+i*.35));
 A.g.forEach((e,i)=>line(e,t,i===0?3.9:4.25+(i-1)*.12,i===0?22:16));
 // alt zolaq: xətt çəkilir, tarix və saat
 A.ftLine.style.strokeDashoffset=1000*(1-eio(P(t,5.0,.8)));
 A.ftT.forEach((e,i)=>line(e,t,5.3+i*.2));
 // işıq parıltısı 7.0 və 11.0-da
 const sw=t<10?P(t,7.0,1.3):P(t,11.0,1.3);
 A.sheen.style.transform=`translateX(${-300+eio(sw)*1700}px)`;A.sheenG.style.opacity=(sw>0&&sw<1)?(VAR==='C'?.35:.13):0;
 const zq=1+0.03*eio(P(t,3,12));
 if(VAR==='C'){
  const tb=eo(P(t,0,.8));A.top.style.transform=`translateY(${(1-tb)*-300}px)`;A.bot.style.transform=`translateY(${(1-tb)*200}px)`;
  A.spot.style.opacity=eo(P(t,.4,1.4));
  const d=eio(P(t,.3,1.2));A.ecg.style.strokeDashoffset=A.L*(1-d);A.ecg.style.strokeWidth=12+6*pulse(t);
  const q=eo(P(t,1.6,1.0));A.pQ.style.opacity=q;A.pQ.style.transformOrigin='285px 1100px';A.pQ.style.transform=`translateX(${(1-q)*-180}px) scale(${zq})`;
  const a=eo(P(t,2.0,1.0));A.pA.style.opacity=a;A.pA.style.transformOrigin='785px 1100px';A.pA.style.transform=`translateX(${(1-a)*180}px) scale(${zq})`;
 }else{
  const fi=eo(P(t,0,1.1));A.bg.style.opacity=fi;
  for(const [k,a,dx] of [['fQ',1.6,-160],['fA',2.0,160]]){const p=P(t,a,1.0),e=eo(p),f=A[k];
   f.style.opacity=clamp(p*1.5);f.style.transform=`translate(${(1-e)*dx}px,${(1-e)*60}px)`;
   A[k+'rim'].style.strokeDashoffset=A[k+'rimL']*(1-eio(P(t,a+.2,1.2)));A[k+'rim'].style.strokeWidth=10+5*pulse(t);
   const im=A[k+'img'];im.style.transformBox='fill-box';im.style.transformOrigin='50% 30%';im.style.transform=`scale(${(1.1-0.1*e)*zq})`}
 }
}
