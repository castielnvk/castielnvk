const NS='http://www.w3.org/2000/svg';
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
const DEFS=`<defs>
<linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#46E8D2"/><stop offset=".5" stop-color="#14AFB4"/><stop offset="1" stop-color="#0A5F80"/></linearGradient>
<linearGradient id="g2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B9F6EC"/><stop offset="1" stop-color="#3FD9C6"/></linearGradient>
<linearGradient id="gh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2FD9C4"/><stop offset=".5" stop-color="#12A5B0"/><stop offset="1" stop-color="#0A5A7C"/></linearGradient>
<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7FF0DE"/><stop offset="1" stop-color="#46E8D2"/></linearGradient>
<linearGradient id="gd" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#139FA8"/><stop offset=".55" stop-color="#0A6C88"/><stop offset="1" stop-color="#063A50"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0A6C88"/><stop offset="1" stop-color="#063A50"/></linearGradient>
<linearGradient id="barM" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E6FCF8"/><stop offset="1" stop-color="#B9F6EC"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#2FD9C4" stop-opacity=".35"/><stop offset="1" stop-color="#2FD9C4" stop-opacity="0"/></radialGradient>
<filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#021E2B" flood-opacity=".45"/></filter>
</defs>`;
const cv=document.createElement('canvas').getContext('2d');
// ə = Sora-nın öz "e" hərfi 180° çevrilmiş
function word(p,str,x,y,wt,size,fill,anchor='start'){cv.font=`${wt} ${size}px Sora`;const xh=cv.measureText('x').actualBoundingBoxAscent;
 const runs=[];let buf='';for(const ch of str){if(ch==='ə'){if(buf)runs.push(buf);runs.push('ə');buf=''}else buf+=ch}if(buf)runs.push(buf);
 const ws=runs.map(r=>cv.measureText(r==='ə'?'e':r).width);const tot=ws.reduce((a,b)=>a+b,0);
 let cx=anchor==='middle'?x-tot/2:anchor==='end'?x-tot:x;const g=el('g',{},p);
 runs.forEach((r,i)=>{const a={style:'white-space:pre',x:cx,y,'font-family':'Sora','font-weight':wt,'font-size':size,fill};
  if(r==='ə')el('text',{...a,transform:`rotate(180 ${cx+ws[i]/2} ${y-xh/2})`},g).textContent='e';else el('text',a,g).textContent=r;cx+=ws[i];});return g}
const Dp=(a,h)=>`M0,${-h/2} H${a} A${h/2},${h/2} 0 0 1 ${a},${h/2} H0 Z`;
function DD(p,o){const G=el('g',{},p);const h=300,a=110,t=62,gap=26,m=el('g',{transform:'rotate(-40)'},G);
 const d=Dp(a,h)+` M${t},${-h/2+t} H${a} A${h/2-t},${h/2-t} 0 0 1 ${a},${h/2-t} H${t} Z`;
 el('path',{d,'fill-rule':'evenodd',fill:o.r,transform:`translate(${gap/2} 0)`},m);el('path',{d,'fill-rule':'evenodd',fill:o.l,transform:`translate(${-gap/2} 0) scale(-1 1)`},m);
 if(o.text){word(G,'Dərdə',330,-40,700,150,o.t1);word(G,'Dərman',330,120,800,150,o.t2);}return G}
function fitW(g,x,cy,w){const b=g.getBBox();const k=w/b.width;g.setAttribute('transform',`translate(${x-b.x*k} ${cy-(b.y+b.height/2)*k}) scale(${k})`);return g}
function fitH(g,x,cy,h){const b=g.getBBox();const k=h/b.height;g.setAttribute('transform',`translate(${x-b.x*k} ${cy-(b.y+b.height/2)*k}) scale(${k})`);return g}
function place(g,cx,cy,w){const b=g.getBBox();const k=w/b.width;g.setAttribute('transform',`translate(${cx-(b.x+b.width/2)*k} ${cy-(b.y+b.height/2)*k}) scale(${k})`);return g}
function T(p,str,x,y,wt,size,fill,anchor='start',ls=0){const t=el('text',{x,y,'font-family':'Plus Jakarta Sans','font-weight':wt,'font-size':size,fill,'text-anchor':anchor,'letter-spacing':ls},p);t.textContent=str;return t}
function tw(str,wt,size,fam='"Plus Jakarta Sans"'){cv.font=`${wt} ${size}px ${fam}`;return cv.measureText(str).width}
const Wh={l:'#BDF5EC',r:'#FFFFFF',t1:'#FFFFFF',t2:'#7FF0DE'},C={l:'url(#g2)',r:'url(#g1)',t1:'#0B3C4D',t2:'url(#gh)'},INK={l:'#0B3C4D',r:'#0B3C4D',t1:'#0B3C4D',t2:'#0B3C4D'};
async function fontsReady(){await Promise.all(['700','800'].map(w=>document.fonts.load(w+' 100px Sora','Dəex')).concat(['500','600','700','800'].map(w=>document.fonts.load(w+' 100px "Plus Jakarta Sans"','DƏəRr'))));}
const FONTS=`<link rel="stylesheet" href="@fontsource/sora/700.css"><link rel="stylesheet" href="@fontsource/sora/800.css">`+['500','600','700','800'].map(w=>`<link rel="stylesheet" href="@fontsource/plus-jakarta-sans/${w}.css">`).join('');
