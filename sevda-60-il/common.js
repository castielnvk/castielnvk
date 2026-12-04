// Shared decorative generators. All animation durations divide the 10 s loop.
const LOOP = 10;
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const pick=(r,a)=>a[Math.floor(r()*a.length)];
const NS='http://www.w3.org/2000/svg';
function el(tag,attrs={},parent){const e=document.createElement(tag);for(const k in attrs){if(k==='style')e.style.cssText=attrs[k];else if(k==='html')e.innerHTML=attrs[k];else e.setAttribute(k,attrs[k])}if(parent)parent.appendChild(e);return e}

// 4-point star sparkle
function star(color){return `<svg viewBox="-10 -10 20 20" width="100%" height="100%"><path d="M0,-10 C1,-2 2,-1 10,0 C2,1 1,2 0,10 C-1,2 -2,1 -10,0 C-2,-1 -1,-2 0,-10Z" fill="${color}"/></svg>`}
function sparkles(parent,n,{seed=1,colors=['#f6dc8f','#fff'],area=[0,0,1920,1080],size=[10,34],avoid=null}={}){
  const r=rng(seed);
  for(let i=0;i<n;i++){
    let x,y,k=0;do{x=area[0]+r()*area[2];y=area[1]+r()*area[3];k++}while(avoid&&k<30&&x>avoid[0]&&x<avoid[0]+avoid[2]&&y>avoid[1]&&y<avoid[1]+avoid[3]);
    const s=size[0]+r()*(size[1]-size[0]);const d=pick(r,[2,2.5,5]);
    el('div',{style:`position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;filter:drop-shadow(0 0 ${s/3}px ${colors[0]});animation:twinkle ${d}s ease-in-out ${-r()*d}s infinite`,html:star(pick(r,colors))},parent);
  }
}
// gold dust rising
function dust(parent,n,{seed=2,colors=['#f3d58a','#ffffff'],op=.8}={}){
  const r=rng(seed);
  for(let i=0;i<n;i++){
    const s=2+r()*5;const d=pick(r,[5,10]);const c=pick(r,colors);
    el('div',{style:`position:absolute;left:${r()*1920}px;top:${1080+r()*60}px;width:${s}px;height:${s}px;border-radius:50%;background:${c};box-shadow:0 0 ${s*2}px ${c};--dx:${(r()-.5)*160}px;--op:${op*(.5+r()*.5)};animation:rise ${d}s linear ${-r()*d}s infinite`},parent);
  }
}
// confetti falling
function confetti(parent,n,{seed=3,colors=['#d9b866','#ffffff','#7fb3e8','#1f4f95'],x=[0,1920],size=1}={}){
  const r=rng(seed);
  for(let i=0;i<n;i++){
    const w=(8+r()*10)*size,h=(r()<.5?w*.45:w*1.6);const d=pick(r,[5,10]);const c=pick(r,colors);
    const wrap=el('div',{style:`position:absolute;left:${x[0]+r()*(x[1]-x[0])}px;top:0;--dx:${(r()-.5)*240}px;--rot:${(r()<.5?-1:1)*360*Math.ceil(r()*2)}deg;animation:fall ${d}s linear ${-r()*d}s infinite`},parent);
    el('div',{style:`width:${w}px;height:${h}px;background:${c};border-radius:${r()<.3?'50%':'2px'};box-shadow:inset 0 0 0 1px rgba(255,255,255,.25);opacity:.95;animation:flip ${pick(r,[1,2,2.5])}s linear infinite`},wrap);
  }
}
// bokeh circles
function bokeh(parent,n,{seed=4,colors=['rgba(255,255,255,.5)','rgba(160,200,245,.35)'],size=[40,200],blur=[2,10]}={}){
  const r=rng(seed);
  for(let i=0;i<n;i++){
    const s=size[0]+r()*(size[1]-size[0]);const c=pick(r,colors);
    el('div',{style:`position:absolute;left:${r()*1920-s/2}px;top:${r()*1080-s/2}px;width:${s}px;height:${s}px;border-radius:50%;background:radial-gradient(circle,${c} 0%,${c} 55%,transparent 72%);filter:blur(${blur[0]+r()*(blur[1]-blur[0])}px);--mx:${(r()-.5)*120}px;--my:${(r()-.5)*90}px;animation:drift 10s ease-in-out ${-r()*10}s infinite`},parent);
  }
}

// balloon
const BALLOON={
  blue:['#cfe5ff','#5b97dc','#1d4a8c'],navy:['#6f93d0','#1c3f7c','#0a1f45'],
  white:['#ffffff','#eef4fb','#b9c9dd'],gold:['#fff3c4','#d8b45f','#8a6524'],ice:['#ffffff','#b9dafb','#6c9fd8']
};
function balloon(kind,w=150,id=Math.random().toString(36).slice(2)){
  const [a,b,c]=BALLOON[kind];const h=w*1.22;
  return `<svg width="${w}" height="${h+w*1.9}" viewBox="0 0 100 ${122+190}" overflow="visible">
  <defs><radialGradient id="g${id}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="${a}"/><stop offset=".45" stop-color="${b}"/><stop offset="1" stop-color="${c}"/></radialGradient></defs>
  <path d="M50,120 C 48,160 58,190 46,230 C 38,260 54,285 50,310" stroke="rgba(200,170,100,.85)" stroke-width="1.1" fill="none"/>
  <path d="M50,2 C 82,2 98,30 98,55 C 98,88 70,112 50,118 C 30,112 2,88 2,55 C 2,30 18,2 50,2Z" fill="url(#g${id})"/>
  <path d="M44,118 L56,118 L53,125 L47,125Z" fill="${c}"/>
  <ellipse cx="32" cy="30" rx="9" ry="16" transform="rotate(-28 32 30)" fill="rgba(255,255,255,.55)"/>
  <ellipse cx="27" cy="52" rx="3" ry="5" fill="rgba(255,255,255,.35)"/>
  </svg>`;
}
function balloonCluster(parent,x,y,list,{seed=5,scale=1}={}){
  const r=rng(seed);
  list.forEach(([kind,dx,dy,w],i)=>{
    const d=pick(r,[5,10]);
    el('div',{style:`position:absolute;left:${x+dx*scale}px;top:${y+dy*scale}px;--r0:${-2-r()*3}deg;--r1:${2+r()*3}deg;transform-origin:50% 100%;animation:bob ${d}s ease-in-out ${-r()*d}s infinite;filter:drop-shadow(0 18px 22px rgba(20,50,100,.22))`,html:balloon(kind,w*scale)},parent);
  });
}

// vector rose (white / blue watercolor-ish)
let _rid=0;
function rose(size=200,palette='white'){
  const P={white:['#ffffff','#eef3f8','#c9d6e4','#9fb2c8'],blue:['#eaf4ff','#a9cdf2','#6d9fd6','#3f73b3'],ice:['#ffffff','#d9ebfb','#9cc3ea','#6a99cc']}[palette];
  const id='r'+(_rid++);let petals='';
  const ring=(n,rad,len,wid,rot,g)=>{for(let i=0;i<n;i++){const a=rot+i*360/n;petals+=`<path transform="rotate(${a}) translate(0,${-rad})" d="M0,${len*.15} C${-wid},${len*.1} ${-wid},${-len} 0,${-len} C${wid},${-len} ${wid},${len*.1} 0,${len*.15}Z" fill="url(#${id}${g})" stroke="${P[3]}" stroke-opacity=".35" stroke-width=".8"/>`}};
  ring(6,26,62,50,0,'a');ring(5,16,48,40,30,'b');ring(4,8,36,30,10,'a');ring(3,2,24,22,50,'b');
  return `<svg width="${size}" height="${size}" viewBox="-100 -100 200 200"><defs>
  <radialGradient id="${id}a" cx="50%" cy="85%" r="90%"><stop offset="0" stop-color="${P[2]}"/><stop offset=".5" stop-color="${P[1]}"/><stop offset="1" stop-color="${P[0]}"/></radialGradient>
  <radialGradient id="${id}b" cx="50%" cy="90%" r="90%"><stop offset="0" stop-color="${P[3]}"/><stop offset=".55" stop-color="${P[2]}"/><stop offset="1" stop-color="${P[1]}"/></radialGradient></defs>
  <g filter="drop-shadow(0 4px 6px rgba(40,70,110,.25))">${petals}
  <path d="M-6,0 C-6,-10 8,-10 8,0 C8,8 -3,10 -4,3 C-5,-3 3,-4 3,0" fill="none" stroke="${P[3]}" stroke-width="1.6" stroke-linecap="round"/></g></svg>`;
}
// hydrangea floret cluster
function hydrangea(size=160,seed=7,c=['#cfe3fa','#a9cbf0','#8db7e6','#e7f1fc']){
  const r=rng(seed);let s='';
  for(let i=0;i<34;i++){const a=r()*Math.PI*2,d=Math.sqrt(r())*70;const x=Math.cos(a)*d,y=Math.sin(a)*d*.85;const f=pick(r,c);const k=9+r()*5;
    s+=`<g transform="translate(${x},${y}) rotate(${r()*90})">${[0,90,180,270].map(t=>`<ellipse transform="rotate(${t}) translate(0,${-k*.6})" rx="${k*.55}" ry="${k*.75}" fill="${f}" stroke="#6f9bd0" stroke-opacity=".35" stroke-width=".6"/>`).join('')}<circle r="1.8" fill="#5f8cc4"/></g>`}
  return `<svg width="${size}" height="${size}" viewBox="-100 -100 200 200"><g filter="drop-shadow(0 3px 4px rgba(40,70,110,.2))">${s}</g></svg>`;
}
// gold line-art leaf branch
function branch(len=260,color='#c9a24e',seed=9,width=1.6){
  const r=rng(seed);let s=`<path d="M0,0 C${len*.3},${-len*.08} ${len*.65},${-len*.02} ${len},${-len*.18}" stroke="${color}" stroke-width="${width}" fill="none"/>`;
  for(let i=1;i<9;i++){const t=i/9;const x=len*t,y=-len*.1*t;const side=i%2?1:-1;const L=26+r()*22;
    s+=`<path transform="translate(${x},${y}) rotate(${side*55-15})" d="M0,0 C${L*.3},${-L*.35} ${L*.75},${-L*.3} ${L},0 C${L*.75},${L*.3} ${L*.3},${L*.35} 0,0Z M0,0 L${L*.85},0" stroke="${color}" stroke-width="${width*.8}" fill="${r()<.25?color:'none'}" fill-opacity=".55"/>`}
  return `<svg width="${len+40}" height="${len*.6}" viewBox="-10 ${-len*.4} ${len+40} ${len*.6}" overflow="visible">${s}</svg>`;
}
function place(parent,html,x,y,{rot=0,anim='',origin='50% 50%',z=1}={}){
  return el('div',{style:`position:absolute;left:${x}px;top:${y}px;transform:rotate(${rot}deg);transform-origin:${origin};z-index:${z}`,html:`<div style="transform-origin:${origin};animation:${anim}">${html}</div>`},parent);
}
// vertical cascade of white & blue flowers (replaces balloon clusters)
function bouquet(parent,cx,cy,{seed=60,mirror=false,scale=1,dark=false}={}){
  const r=rng(seed);const m=mirror?-1:1;const g=dark?'#d9b866':'#c9a24e';
  const items=[
    ['branch',-40,-330,300,-75],['branch',10,250,300,80],['branch',-20,-40,260,mirror?160:20],['branch',30,60,240,mirror?200:-20],
    ['hyd',-70,-200,210],['hyd',80,140,200],['hyd',-60,300,170],
    ['rose:blue',70,-310,140],['rose:white',-10,-110,250],['rose:blue',95,-40,170],
    ['rose:white',-60,130,210],['rose:ice',60,290,150],['rose:white',-20,-380,130],['rose:blue',-100,30,130]
  ];
  for(const [k,dx,dy,s,rot] of items){
    const x=cx+dx*m*scale,y=cy+dy*scale,S=s*scale;const d=pick(r,[5,10]);const del=-r()*d;
    if(k==='branch'){place(parent,branch(S,g,Math.floor(r()*99),1.5),x,y,{rot:mirror?180-rot:rot,origin:'0 0',anim:`sway ${d}s ease-in-out ${del}s infinite`});continue}
    const html=k==='hyd'?hydrangea(S,Math.floor(r()*99)):rose(S,k.split(':')[1]);
    place(parent,html,x-S/2,y-S/2,{rot:(r()-.5)*40,anim:`sway ${d}s ease-in-out ${del}s infinite`});
  }
}
