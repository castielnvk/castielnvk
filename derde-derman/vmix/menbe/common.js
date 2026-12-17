// Ortaq köməkçilər: loqo (orijinal vektor yollar), şriftlər, mətn
const NS='http://www.w3.org/2000/svg';
const C={dk:'#0E3C25',dk2:'#0A2E1C',sg:'#739677',ec:'#427156',sgL:'#8FB89B',mint:'#C5DCCB',lt:'#F0F5F1',wh:'#FFFFFF'};
// Tünd fon üçün: tünd hissələr ağ, adaçayı #8FB89B (müştərinin öz təqdimatındakı kimi)
const SCH={orig:{},tund:{'#0E3C25':'#FFFFFF','#739677':'#8FB89B','#427156':'#C5DCCB'}};
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
function grp(p,g,sch){const G=el('g',{},p);for(const o of DDP[g])el('path',{d:o.d,'fill-rule':'evenodd',fill:SCH[sch][o.c]||o.c},G);return G}
// layout: yan | ust | sym
function DD(p,layout,sch){const G=el('g',{},p);
 if(layout==='sym'){grp(G,'sym',sch);return G}
 if(layout==='yan'){grp(G,'sym',sch);grp(G,'text',sch);return G}
 const S=DDB.sym,T=DDB.text,sw=S[2]-S[0],tw=T[2]-T[0],W=Math.max(sw,tw),gap=55;
 grp(G,'sym',sch).setAttribute('transform',`translate(${(W-sw)/2-S[0]} ${-S[1]})`);
 grp(G,'text',sch).setAttribute('transform',`translate(${(W-tw)/2-T[0]} ${S[3]-S[1]+gap-T[1]})`);return G}
// g-ni eni w olacaq şəkildə (cx,cy) mərkəzinə qoy
function place(g,cx,cy,w,h){const b=g.getBBox();const k=h?Math.min(w/b.width,h/b.height):w/b.width;
 g.setAttribute('transform',`translate(${cx-(b.x+b.width/2)*k} ${cy-(b.y+b.height/2)*k}) scale(${k})`);return {w:b.width*k,h:b.height*k}}
// Araz Radio — verilmiş ağ PNG (486×194), dəyişdirilmədən
function araz(p,cx,cy,w){const h=w*194/486;return el('image',{href:'araz-radio_white.png',x:cx-w/2,y:cy-h/2,width:w,height:h},p)}
function T(p,str,x,y,o={}){const t=el('text',{x,y,'font-family':o.f||'Montserrat','font-weight':o.w||700,'font-size':o.s||40,fill:o.c||'#fff',
 'text-anchor':o.a||'start','letter-spacing':o.ls||0,style:'font-variant-ligatures:none'},p);t.textContent=str;if(o.op)t.setAttribute('fill-opacity',o.op);return t}
async function fontsReady(){await Promise.all(['500','600','700','800'].map(w=>document.fonts.load(`${w} 100px Montserrat`,'DƏəRrİıŞşĞğÇçÖöÜü'))
 .concat(['400','500','600','700'].map(w=>document.fonts.load(`${w} 100px Inter`,'Əə'))));await document.fonts.ready}
const FONTCSS=['500','600','700','800'].map(w=>`@font-face{font-family:Montserrat;font-weight:${w};src:url(fonts/Montserrat-${w}.ttf)}`).join('');
document.head.insertAdjacentHTML('beforeend',`<style>${FONTCSS} body{margin:0;overflow:hidden;background:transparent} svg{position:absolute;left:0;top:0}</style>`);
