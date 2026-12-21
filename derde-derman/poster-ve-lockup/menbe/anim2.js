// Dərdə Dərman — kapsul (D) və kardioqram (C) posterlərinin 15 saniyəlik animasiyası.
// poster.html?v=C|D&r=1&a=1 açılanda yüklənir; window.setT(t) kadrı t saniyəsinə qoyur.
// C vaxtları anim.js (klinika) ilə eynidir; D (kapsul) sürətlidir — TM cədvəlinə bax.
// C:
//  0.0 açılış, ürək döyüntüsü · 0.3–1.5 kardioqram (C) · 1.0/1.15 loqolar
//  1.6 qonaq soldan · 2.0 aparıcı sağdan · 3.1 aparıcının adı · 3.9 qonağın adı + vəzifəsi
//  5.0 alt zolaq (tarix 5.3, saat 5.5) · 7.0, 11.0 işıq parıltısı · 9.0 təkrar döyüntü
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const P=(t,a,d)=>clamp((t-a)/d);
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c1=1.4,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
// Vaxt cədvəli. Kapsul (D) sürətli versiyadır: hər şey 2-ci saniyəyə qədər açılır.
const TM={
 C:{lg:1.0,lgS:.15,lgD:.7,h:3.1,hS:.35,g:3.9,gR:4.25,gS:.12,ln:.5,ft:5.0,ftT:5.3,ftS:.2,sh:[7.0,11.0],pl:[1.0,9.1],z:3},
 D:{lg:.1,lgS:.1,lgD:.5,h:.75,hS:.2,g:.95,gR:1.1,gS:.08,ln:.4,tp:1.25,tpS:.12,ft:1.35,ftT:1.55,ftS:.1,sh:[5.0,10.5],pl:[1.3,7.5],z:2,
    fQ:.15,fA:.3,fd:.8,rimD:.05,rimL:.9}};
let K;
const pulse=t=>Math.exp(-Math.pow((t-K.pl[1])/.25,2))+Math.exp(-Math.pow((t-K.pl[0])/.25,2))*.6;
let A={},VAR;
// transform atributu olan elementi CSS ilə hərəkət etdirmək üçün ayrıca <g>-yə bükürük
function wrap(e){const g=document.createElementNS(NS,'g');e.parentNode.insertBefore(g,e);g.appendChild(e);return g}
const $=id=>document.getElementById(id);
function initAnim(v){VAR=v;K=TM[v];const R=$('S');document.body.style.background=v==='C'?'#F0F5F1':'#061E14';
 // işıq parıltısı qatı
 R.insertAdjacentHTML('afterbegin','<defs><linearGradient id="shG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>');
 const sh=el('g',{id:'sheen'},R);el('rect',{x:-200,y:-600,width:260,height:3200,fill:'url(#shG)',transform:'rotate(18 540 960)'},sh);
 A.sheen=sh.firstChild;A.sheenG=sh;
 A.bg=$('bg');A.lg=[...$('lg').children].map(wrap);
 A.g=[...$('gTx').children];A.h=[...$('hTx').children];
 const ft=[...$('ft').children];A.ftLine=ft[0];A.ftT=ft.slice(1);
 A.ftLine.style.strokeDasharray=1000;
 A.tp=$('tp')?[...$('tp').children]:[];
 A.bgEcg=$('bgEcg');if(A.bgEcg){A.bL=A.bgEcg.getTotalLength();A.bgEcg.style.strokeDasharray=A.bL}
 A.ico=$('icoR');
 if(v==='C'){A.top=$('top');A.bot=$('bot');A.spot=$('spot');A.ecg=$('ecg');A.L=A.ecg.getTotalLength();A.ecg.style.strokeDasharray=A.L;
  A.pA=$('pA');A.pQ=$('pQ')}
 else{A.fQ=$('fQ');A.fA=$('fA');
  for(const k of ['fQ','fA']){const f=A[k];A[k+'rim']=f.querySelector('.rim');A[k+'img']=f.querySelector('image');
   A[k+'rimL']=A[k+'rim'].getTotalLength();A[k+'rim'].style.strokeDasharray=A[k+'rimL']}}
 window.setT=setT}
function line(e,t,a,dy=22){const p=eo(P(t,a,K.ln));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*dy}px)`;e.style.filter=p<1?`blur(${(1-p)*6}px)`:'none'}
function setT(t){
 // loqolar yuxarıdan
 A.lg.forEach((e,i)=>{const p=eo(P(t,K.lg+i*K.lgS,K.lgD));e.style.opacity=p;e.style.transform=`translateY(${(1-p)*-40}px)`});
 // adlar: əvvəl aparıcı, sonra qonaq + tam vəzifəsi sətir-sətir
 A.h.forEach((e,i)=>line(e,t,K.h+i*K.hS));
 A.g.forEach((e,i)=>line(e,t,i===0?K.g:K.gR+(i-1)*K.gS,i===0?22:16));
 // alt zolaq: xətt çəkilir, tarix və saat
 A.ftLine.style.strokeDashoffset=1000*(1-eio(P(t,K.ft,.6)));
 A.ftT.forEach((e,i)=>line(e,t,K.ftT+i*K.ftS));
 // mövzu: nişan, sonra iki sətir
 A.tp.forEach((e,i)=>line(e,t,K.tp+(i<3?i*.05:(i-2)*K.tpS),i<3?14:24)); // panel, nişan, sonra sətirlər
 // işıq parıltısı 7.0 və 11.0-da
 const sw=t<(K.sh[0]+K.sh[1])/2?P(t,K.sh[0],1.3):P(t,K.sh[1],1.3);
 A.sheen.style.transform=`translateX(${-300+eio(sw)*1700}px)`;A.sheenG.style.opacity=(VAR==='C'&&sw>0&&sw<1)?.35:0; // kapsulda parıltı YOXDUR (müştəri bəyənmədi)
 const zq=1+0.03*eio(P(t,K.z,15-K.z));
 if(VAR==='C'){
  const tb=eo(P(t,0,.8));A.top.style.transform=`translateY(${(1-tb)*-300}px)`;A.bot.style.transform=`translateY(${(1-tb)*200}px)`;
  A.spot.style.opacity=eo(P(t,.4,1.4));
  const d=eio(P(t,.3,1.2));A.ecg.style.strokeDashoffset=A.L*(1-d);A.ecg.style.strokeWidth=12+6*pulse(t);
  const q=eo(P(t,1.6,1.0));A.pQ.style.opacity=q;A.pQ.style.transformOrigin='285px 1100px';A.pQ.style.transform=`translateX(${(1-q)*-180}px) scale(${zq})`;
  const a=eo(P(t,2.0,1.0));A.pA.style.opacity=a;A.pA.style.transformOrigin='785px 1100px';A.pA.style.transform=`translateX(${(1-a)*180}px) scale(${zq})`;
 }else{
  const fi=eo(P(t,0,.5));A.bg.style.opacity=fi;
  if(A.bgEcg){A.bgEcg.style.strokeDashoffset=A.bL*(1-eio(P(t,.85,.8)));A.bgEcg.style.strokeWidth=7+4*pulse(t)}
  if(A.ico)A.ico.style.transform=`translate(${t*2.4}px,${t*-3.2}px)`; // naxış çox yavaş sürüşür
  for(const [k,a,dx] of [['fQ',K.fQ,-160],['fA',K.fA,160]]){const p=P(t,a,K.fd),e=eo(p),f=A[k];
   f.style.opacity=clamp(p*1.5);f.style.transform=`translate(${(1-e)*dx}px,${(1-e)*60}px)`;
   A[k+'rim'].style.strokeDashoffset=A[k+'rimL']*(1-eio(P(t,a+K.rimD,K.rimL)));A[k+'rim'].style.strokeWidth=10+5*pulse(t);
   const im=A[k+'img'];im.style.transformBox='fill-box';im.style.transformOrigin='50% 30%';im.style.transform=`scale(${(1.1-0.1*e)*zq})`}
 }
}
