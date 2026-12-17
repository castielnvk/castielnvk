// VISGLOBAL logo concepts — preview renderer
// node build.js  -> writes previews/*.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');


// Plane silhouette, nose pointing to +x, ~42 units long, centred on origin
const PLANE = 'M21 0c0-1.6-1.3-2.6-3-2.6H6L-5-19h-5l5.5 16.4H-12L-16-8h-4l2.5 8-2.5 8h4l4-5.4h7L-10 19h5L6 2.6h12c1.7 0 3-1 3-2.6z';

// ---------- Concept 1: Orbit ----------
const P1 = { name: 'Orbit', sub: 'Klassik və etibarlı', navy: '#0A1F44', green: '#1E5E3B', mint: '#3DDC97' };
function icon1(c, bg, id) {
  return `<svg viewBox="-130 -130 260 260" xmlns="http://www.w3.org/2000/svg">
  <defs><linearGradient id="o${id}" gradientUnits="userSpaceOnUse" x1="-112" y1="40" x2="110" y2="-10">
    <stop offset="0" stop-color="${c.orbitA}" stop-opacity="0"/><stop offset=".35" stop-color="${c.orbitA}"/><stop offset="1" stop-color="${P1.mint}"/></linearGradient></defs>
  <circle r="72" fill="${P1.green}"/>
  <g fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="3.5">
    <ellipse rx="30" ry="72"/><line x1="-72" x2="72"/><line x1="-62" x2="62" y1="-36" y2="-36"/><line x1="-62" x2="62" y1="36" y2="36"/><line y1="-72" y2="72"/>
  </g>
  <path d="M-112 30C-80 105 85 100 108-8" fill="none" stroke="${bg}" stroke-width="22" stroke-linecap="round"/>
  <path d="M-112 30C-80 105 85 100 108-8" fill="none" stroke="url(#o${id})" stroke-width="9" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(112 -26) rotate(-78) scale(1.25)" fill="${P1.mint}" stroke="${bg}" stroke-width="3" paint-order="stroke"/>
</svg>`;
}
function word1(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:.06em">
    <span style="font-weight:800;color:${c.t1}">VIS</span><span style="font-weight:300;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Concept 2: Visa stamp ----------
const P2 = { name: 'Viza möhürü', sub: 'Emosional və yaddaqalan', navy: '#0D1B2A', green: '#0F7B5F', gold: '#C9A227' };
function star(x, y, r, fill) {
  let d = '';
  for (let i = 0; i < 10; i++) {
    const a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r;
    d += (i ? 'L' : 'M') + (x + rr * Math.cos(a)).toFixed(2) + ' ' + (y + rr * Math.sin(a)).toFixed(2);
  }
  return `<path d="${d}Z" fill="${fill}"/>`;
}
function icon2(c, bg, id) {
  const stars = [-22, 0, 22].map(a => {
    const t = (90 + a) * Math.PI / 180;
    return star(97 * Math.cos(t), 97 * Math.sin(t), a === 0 ? 9 : 6.5, P2.gold);
  }).join('');
  return `<svg viewBox="-130 -130 260 260" xmlns="http://www.w3.org/2000/svg">
  <defs><path id="arc${id}" d="M-91 0A91 91 0 0 1 91 0"/>
    <clipPath id="gc${id}"><circle r="62"/></clipPath></defs>
  <circle r="121" fill="none" stroke="${c.ring}" stroke-width="6"/>
  <circle r="78" fill="none" stroke="${c.ring}" stroke-width="2"/>
  <text font-family="Inter" font-weight="800" font-size="25" letter-spacing="7" fill="${c.ring}">
    <textPath href="#arc${id}" startOffset="50%" text-anchor="middle">VISGLOBAL</textPath></text>
  ${stars}
  <circle cx="-97" r="3.5" fill="${P2.gold}"/><circle cx="97" r="3.5" fill="${P2.gold}"/>
  <circle r="62" fill="${P2.green}"/>
  <g clip-path="url(#gc${id})" fill="none" stroke="${P2.gold}" stroke-opacity=".55" stroke-width="2.5">
    <ellipse rx="26" ry="62"/><line x1="-62" x2="62"/><line x1="-62" x2="62" y1="-31" y2="-31"/><line x1="-62" x2="62" y1="31" y2="31"/><line y1="-62" y2="62"/>
  </g>
  <line x1="-72" y1="54" x2="24" y2="-19" stroke="${P2.gold}" stroke-width="4" stroke-dasharray="7 7" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(42 -33) rotate(-37) scale(1.45)" fill="${P2.gold}" stroke="${P2.green}" stroke-width="3" paint-order="stroke"/>
</svg>`;
}
function word2(c) {
  return `<div class="wm" style="font-family:'Inter';letter-spacing:.14em">
    <span style="font-weight:800;color:${c.t1}">VIS</span><span style="font-weight:800;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Concept 3: V monogram ----------
const P3 = { name: 'V monoqram', sub: 'Müasir və minimal', blue: '#123C8C', green: '#13896F' };
function icon3(c, bg, id) {
  return `<svg viewBox="-100 -100 200 200" xmlns="http://www.w3.org/2000/svg">
  <defs><linearGradient id="g${id}" gradientUnits="userSpaceOnUse" x1="-60" y1="-60" x2="70" y2="60">
    <stop offset="0" stop-color="${c.a}"/><stop offset="1" stop-color="${c.b}"/></linearGradient></defs>
  <g fill="none" stroke="url(#g${id})" stroke-opacity=".28" stroke-width="3">
    <circle r="80"/><ellipse rx="36" ry="80"/><line x1="-80" x2="80"/>
  </g>
  <line x1="-50" y1="-50" x2="-6" y2="50" stroke="${bg}" stroke-width="34" stroke-linecap="round"/>
  <path d="M-6 50Q18-14 46-40" fill="none" stroke="${bg}" stroke-width="28" stroke-linecap="round"/>
  <line x1="-50" y1="-50" x2="-6" y2="50" stroke="url(#g${id})" stroke-width="24" stroke-linecap="round"/>
  <path d="M-6 50Q18-14 46-40" fill="none" stroke="url(#g${id})" stroke-width="16" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(62 -55) rotate(-43) scale(1.2)" fill="${c.b}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
</svg>`;
}
function word3(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:-.02em;text-transform:lowercase">
    <span style="font-weight:700;color:${c.t1}">vis</span><span style="font-weight:700;color:${c.t2}">global</span></div>`;
}

// ---------- Concept 4: GL(globe)BAL wordmark ----------
const P4 = { name: 'GLOBAL wordmark', sub: 'Təmiz və korporativ', navy: '#102A43', green: '#3E8E68' };
function globeO(c, bg, id) {
  return `<svg viewBox="-50 -50 100 100" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="oc${id}"><circle r="40"/></clipPath></defs>
  <circle r="40" fill="none" stroke="${c.o}" stroke-width="12"/>
  <g clip-path="url(#oc${id})" fill="none" stroke="${c.o}" stroke-width="4.5"><ellipse rx="15" ry="40"/><line x1="-40" x2="40"/></g>
  <path d="${PLANE}" transform="translate(30 -31) rotate(-45) scale(1.05)" fill="${c.plane}" stroke="${bg}" stroke-width="5" paint-order="stroke"/>
</svg>`;
}
function word4(c, bg, id, size) {
  const o = size * 0.86;
  return `<div class="wm" style="font-family:'Inter';font-weight:800;letter-spacing:.01em;display:flex;align-items:center">
    <span style="color:${c.t1}">VIS</span><span style="color:${c.t2}">GL</span>
    <span style="display:inline-block;width:${o}px;height:${o}px;margin:0 ${size*0.01}px;transform:translateY(${size*0.005}px)">${globeO(c, bg, id)}</span>
    <span style="color:${c.t2}">BAL</span></div>`;
}

// ---------- Concept 5: Keyhole (visa opens doors) ----------
const P5 = { name: 'Açar dəliyi', sub: 'Viza = dünyaya açılan qapı', navy: '#0B2545', green: '#1B5E45', mint: '#7BD3A6' };
function icon5(c, bg, id) {
  return `<svg viewBox="-110 -110 220 220" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="kc${id}"><circle cy="-25" r="40"/></clipPath></defs>
  <circle cy="-25" r="54" fill="${c.body}"/>
  <path d="M-20 10L-38 84Q-40 94-30 94H30Q40 94 38 84L20 10Z" fill="${c.body}"/>
  <circle cy="-25" r="40" fill="${c.globe}"/>
  <g fill="none" stroke="${c.lines}" stroke-width="3" clip-path="url(#kc${id})">
    <ellipse cy="-25" rx="17" ry="40"/><line x1="-40" x2="40" y1="-25" y2="-25"/><line x1="-40" x2="40" y1="-45" y2="-45"/><line x1="-40" x2="40" y1="-5" y2="-5"/>
  </g>
  <path d="M0 78C0 30 22-38 52-68" fill="none" stroke="${c.trail}" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(64 -80) rotate(-45) scale(1.35)" fill="${c.plane}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
</svg>`;
}
function word5(c) {
  return `<div class="wm" style="font-family:'Inter';letter-spacing:.05em">
    <span style="font-weight:300;color:${c.t1}">VIS</span><span style="font-weight:800;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Concept 6: Origami paper plane over a globe of flight paths ----------
const P6 = { name: 'Origami', sub: 'Yüngül, kreativ, trend', navy: '#0A1A33', green: '#1F6B4A', leaf: '#3BAF7A' };
function icon6(c, bg, id) {
  return `<svg viewBox="-115 -115 230 230" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="${c.dots}" stroke-linecap="round">
    <circle r="98" stroke-width="4" stroke-dasharray="0.1 11"/>
    <ellipse rx="42" ry="98" stroke-width="3.5" stroke-dasharray="0.1 11" stroke-opacity=".6"/>
    <line x1="-98" x2="98" stroke-width="3.5" stroke-dasharray="0.1 11" stroke-opacity=".6"/>
  </g>
  <g stroke="${bg}" stroke-width="3" stroke-linejoin="round">
    <path d="M84-56L-88-8L-26 14Z" fill="${c.f1}"/>
    <path d="M84-56L-26 14L-16 66Z" fill="${c.f2}"/>
    <path d="M-26 14L-16 66L-44 38Z" fill="${c.f3}"/>
  </g>
</svg>`;
}
function word6(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:-.01em">
    <span style="font-weight:600;color:${c.t1}">Vis</span><span style="font-weight:600;color:${c.t2}">Global</span></div>`;
}

// ---------- Concept 7: G-globe ----------
const P7 = { name: 'G-qlobus', sub: 'Güclü, korporativ simvol', navy: '#102A54', green: '#2D6A4F', mint: '#52B788' };
function icon7(c, bg, id) {
  return `<svg viewBox="-110 -110 220 220" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="gq${id}"><circle r="62"/></clipPath></defs>
  <g clip-path="url(#gq${id})" fill="none" stroke="${c.mer}" stroke-width="4"><ellipse rx="28" ry="62"/><line y1="-62" y2="62"/></g>
  <path d="M55.2-46.3A72 72 0 1 0 71.3 10" fill="none" stroke="${c.ring}" stroke-width="22"/>
  <line x1="6" x2="83" stroke="${c.bar}" stroke-width="20"/>
  <path d="${PLANE}" transform="translate(80 -40) rotate(-42) scale(1.35)" fill="${c.plane}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
</svg>`;
}
function word7(c) {
  return `<div class="wm" style="font-family:'Inter';letter-spacing:.16em">
    <span style="font-weight:700;color:${c.t1}">VIS</span><span style="font-weight:700;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Concept 8: Passport (Claude's pick) ----------
const P8 = { name: 'Pasport', sub: 'Vizanın evi — pasportdan uçuşa', navy: '#14213D', green: '#2F5D50', apricot: '#F29E4C' };
function icon8(c, bg, id) {
  return `<svg viewBox="-120 -120 240 240" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="pc${id}"><circle cx="4" cy="-14" r="30"/></clipPath></defs>
  <g transform="rotate(-8)">
    <rect x="-62" y="-82" width="124" height="164" rx="14" fill="${c.cover}"/>
    <rect x="-62" y="-82" width="16" height="164" rx="8" fill="${c.spine}"/>
    <rect x="-52" y="-82" width="6" height="164" fill="${c.spine}"/>
    <circle cx="4" cy="-14" r="30" fill="none" stroke="${c.emb}" stroke-width="4.5"/>
    <g clip-path="url(#pc${id})" fill="none" stroke="${c.emb}" stroke-width="3">
      <ellipse cx="4" cy="-14" rx="12" ry="30"/><line x1="-26" x2="34" y1="-14" y2="-14"/><line x1="-26" x2="34" y1="-29" y2="-29"/><line x1="-26" x2="34" y1="1" y2="1"/>
    </g>
    <rect x="-22" y="34" width="52" height="6" rx="3" fill="${c.emb}"/>
    <rect x="-12" y="48" width="32" height="6" rx="3" fill="${c.emb}" opacity=".6"/>
  </g>
  <path d="M30-38C48-54 60-66 70-78" fill="none" stroke="${c.trail}" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(80 -88) rotate(-50) scale(1.3)" fill="${c.plane}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
</svg>`;
}
function word8(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:.03em">
    <span style="font-weight:800;color:${c.t1}">VIS</span><span style="font-weight:500;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Slot-4 options ----------
const P9 = { name: 'Qanadlı qlobus', sub: 'Premium, aviasiya nişanı', navy: '#0B1F3A', green: '#2E5E4E', gold: '#C8A24A' };
function icon9(c, bg, id) {
  const f = [[-52, -16, -122, -42], [-55, 0, -110, -18], [-52, 16, -96, 4]];
  const wings = f.map(([x1, y1, x2, y2]) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/><line x1="${-x1}" y1="${y1}" x2="${-x2}" y2="${y2}"/>`).join('');
  return `<svg viewBox="-128 -66 256 132" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="wq${id}"><circle r="44"/></clipPath></defs>
  <g stroke="${c.wing}" stroke-width="11" stroke-linecap="round">${wings}</g>
  <circle r="50" fill="${bg}"/><circle r="44" fill="${c.globe}"/>
  <g clip-path="url(#wq${id})" fill="none" stroke="${c.lines}" stroke-opacity=".45" stroke-width="3"><ellipse rx="18" ry="44"/><line x1="-44" x2="44"/><line x1="-44" x2="44" y1="-22" y2="-22"/><line x1="-44" x2="44" y1="22" y2="22"/></g>
  <path d="${PLANE}" transform="rotate(-35) scale(1.35)" fill="${c.plane}" stroke="${c.globe}" stroke-width="3" paint-order="stroke"/>
</svg>`;
}
function word9(c) {
  return `<div class="wm" style="font-family:'Inter';letter-spacing:.26em"><span style="font-weight:800;color:${c.t1}">VIS</span><span style="font-weight:800;color:${c.t2}">GLOBAL</span></div>`;
}

const P10 = { name: 'Xəritə pini', sub: 'Hədəfin — istədiyin ölkə', ocean: '#0A2F5C', green: '#0E7C61', sky: '#7FB8F0' };
function icon10(c, bg, id) {
  return `<svg viewBox="-130 -130 260 260" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="mp${id}"><circle cy="-22" r="38"/></clipPath></defs>
  <path d="M0 100C-18 64-60 30-60-22A60 60 0 1 1 60-22C60 30 18 64 0 100Z" fill="${c.pin}"/>
  <circle cy="-22" r="38" fill="${c.globe}"/>
  <g clip-path="url(#mp${id})" fill="none" stroke="${c.lines}" stroke-opacity=".6" stroke-width="3"><ellipse cy="-22" rx="16" ry="38"/><line x1="-38" x2="38" y1="-22" y2="-22"/><line x1="-38" x2="38" y1="-41" y2="-41"/><line x1="-38" x2="38" y1="-3" y2="-3"/></g>
  <path d="M-100 22Q0 74 86-28" fill="none" stroke="${bg}" stroke-width="18" stroke-linecap="round"/>
  <path d="M-100 22Q0 74 86-28" fill="none" stroke="${c.orbit}" stroke-width="6" stroke-linecap="round"/>
  <path d="${PLANE}" transform="translate(96 -44) rotate(-50) scale(1.3)" fill="${c.plane}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
</svg>`;
}
function word10(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:.02em"><span style="font-weight:700;color:${c.t1}">VIS</span><span style="font-weight:700;color:${c.t2}">GLOBAL</span></div>`;
}

const P11 = { name: 'Sonsuz marşrut', sub: '∞ — sonsuz imkanlar', indigo: '#1E2A78', green: '#1F6F4A', lime: '#A7D948' };
function icon11(c, bg, id) {
  const inf = 'M0 0C30-48 98-48 98 0C98 48 30 48 0 0C-30-48-98-48-98 0C-98 48-30 48 0 0Z';
  return `<svg viewBox="-120 -120 240 240" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="in${id}"><circle cx="-52" r="26"/></clipPath></defs>
  <path d="${inf}" fill="none" stroke="${c.loop}" stroke-width="14" stroke-linejoin="round"/>
  <circle cx="-52" r="26" fill="${c.globe}"/>
  <g clip-path="url(#in${id})" fill="none" stroke="${c.lines}" stroke-opacity=".6" stroke-width="2.5"><ellipse cx="-52" rx="11" ry="26"/><line x1="-78" x2="-26"/></g>
  <path d="${PLANE}" transform="translate(60 -35) scale(1.25)" fill="${c.plane}" stroke="${bg}" stroke-width="5" paint-order="stroke"/>
</svg>`;
}
function word11(c) {
  return `<div class="wm" style="font-family:'Inter Display';letter-spacing:.04em"><span style="font-weight:700;color:${c.t1}">VIS</span><span style="font-weight:300;color:${c.t2}">GLOBAL</span></div>`;
}

const P12 = { name: 'Kompas', sub: 'Düzgün istiqamət, etibarlı bələdçi', petrol: '#0F3B4C', pine: '#234F3C', sand: '#E2C98F' };
function icon12(c, bg, id) {
  const ticks = [0, 90, 180, 270].map(a => `<line x1="0" y1="-92" x2="0" y2="-76" transform="rotate(${a})"/>`).join('')
    + [45, 135, 225, 315].map(a => `<line x1="0" y1="-92" x2="0" y2="-84" transform="rotate(${a})"/>`).join('');
  return `<svg viewBox="-120 -120 240 240" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="kp${id}"><circle r="68"/></clipPath></defs>
  <circle r="100" fill="none" stroke="${c.ring}" stroke-width="8"/>
  <g stroke="${c.ring}" stroke-width="5" stroke-linecap="round">${ticks}</g>
  <g clip-path="url(#kp${id})" fill="none" stroke="${c.lines}" stroke-width="2.5" opacity=".5"><circle r="68"/><ellipse rx="30" ry="68"/><line x1="-68" x2="68"/></g>
  <path d="M0 0L-14-14L52-52Z" fill="${c.n}"/><path d="M0 0L14 14L52-52Z" fill="${c.n2}"/>
  <path d="M0 0L-14-14L-52 52Z" fill="${c.s}"/><path d="M0 0L14 14L-52 52Z" fill="${c.s2}"/>
  <path d="${PLANE}" transform="translate(66 -66) rotate(-45) scale(1.15)" fill="${c.n}" stroke="${bg}" stroke-width="4" paint-order="stroke"/>
  <circle r="6" fill="${bg}"/>
</svg>`;
}
function word12(c) {
  return `<div class="wm" style="font-family:'Inter';letter-spacing:.32em"><span style="font-weight:600;color:${c.t1}">VIS</span><span style="font-weight:600;color:${c.t2}">GLOBAL</span></div>`;
}

// ---------- Slot-4 typographic options (v5) ----------
function miniGlobe(fill, line, id) {
  return `<svg viewBox="-50 -50 100 100" style="width:100%;height:100%;display:block" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="mg${id}"><circle r="46"/></clipPath></defs><circle r="46" fill="${fill}"/>
  <g clip-path="url(#mg${id})" fill="none" stroke="${line}" stroke-width="6"><ellipse rx="19" ry="46"/><line x1="-46" x2="46"/><line x1="-46" x2="46" y1="-23" y2="-23"/><line x1="-46" x2="46" y1="23" y2="23"/></g></svg>`;
}

// A: lowercase, the dot of the i is a globe
const P13 = { name: 'i-nöqtəsi qlobus', sub: '“i” hərfinin nöqtəsi — yer kürəsi', ocean: '#0B3954', green: '#217A55', foam: '#A8DADC' };
function dotI(c, id) {
  return `<span style="position:relative;display:inline-block">ı<span style="position:absolute;left:50%;width:.34em;height:.34em;transform:translateX(-50%);top:-.05em">${miniGlobe(c.globe, c.gline, id)}</span></span>`;
}
function word13(c, bg, id) {
  return `<div class="wm" style="font-family:'Inter Display';font-weight:700;letter-spacing:-.025em">
    <span style="color:${c.t1}">v${dotI(c, id)}s</span><span style="color:${c.t2}">global</span></div>`;
}
function icon13(c, bg, id) {
  return `<div style="font-family:'Inter Display';font-weight:700;font-size:112px;line-height:1;color:${c.t1};display:flex;justify-content:center;align-items:center;height:100%;transform:translateY(12px)">${dotI(c, id)}</div>`;
}

// B: VIS as a visa stamp pressed onto the word
const P14 = { name: 'Viza möhürü yazı', sub: '“VIS” — pasporta vurulan möhür', ink: '#1B2A41', green: '#2E7D5B', paper: '#EFE6D2' };
function stampVIS(c, id, txt) {
  return `<span style="position:relative;display:inline-block;transform:rotate(-7deg);margin:0 .14em 0 .04em;padding:.07em .16em .05em;color:${c.stamp};border:.055em solid ${c.stamp};border-radius:.1em;box-shadow:inset 0 0 0 .03em ${c.bgfill},inset 0 0 0 .055em ${c.stamp};font-weight:800;letter-spacing:.04em">${txt}
    <span style="position:absolute;right:-.2em;top:-.26em;width:.36em;height:.36em;background:${c.bgfill};border-radius:50%;padding:.03em"><svg viewBox="-24 -24 48 48" style="width:100%;height:100%;display:block"><path d="${PLANE}" transform="rotate(-35)" fill="${c.stamp}"/></svg></span></span>`;
}
function word14(c, bg, id) {
  return `<div class="wm" style="font-family:'Inter';display:flex;align-items:center">${stampVIS({ ...c, bgfill: bg }, id, 'VIS')}<span style="font-weight:800;color:${c.t2};letter-spacing:.02em">GLOBAL</span></div>`;
}
function icon14(c, bg, id) {
  return `<div style="font-family:'Inter';font-size:60px;line-height:1;display:flex;justify-content:center;align-items:center;height:100%">${stampVIS({ ...c, bgfill: bg }, id, 'VG')}</div>`;
}

// C: the S is a runway / flight route ending in a take-off
const P15 = { name: 'S-marşrut', sub: '“S” hərfi — uçuş zolağı', mid: '#102542', green: '#2D6A4F', silver: '#C9D1D9' };
function routeS(c, bg, id) {
  const d = 'M8 62C16 74 56 72 55 54C54 37 9 39 9 20C9 4 42 1 52 12';
  return `<svg viewBox="0 -14 70 92" style="height:1em;width:.76em;display:block;overflow:visible" xmlns="http://www.w3.org/2000/svg">
    <path d="${d}" fill="none" stroke="${c.road}" stroke-width="15" stroke-linecap="round"/>
    <path d="${d}" fill="none" stroke="${c.dash}" stroke-width="2.6" stroke-dasharray="5 5"/>
    <circle cx="8" cy="62" r="4.5" fill="${c.dash}"/>
    <path d="${PLANE}" transform="translate(63 -2) rotate(-45) scale(.62)" fill="${c.plane}" stroke="${bg}" stroke-width="5" paint-order="stroke"/></svg>`;
}
function word15(c, bg, id) {
  return `<div class="wm" style="font-family:'Inter';font-weight:800;display:flex;align-items:center;letter-spacing:.02em">
    <span style="color:${c.t1}">VI</span><span style="display:inline-block;margin:0 .04em 0 .03em;transform:translateY(.005em)">${routeS(c, bg, id)}</span><span style="color:${c.t2}">GLOBAL</span></div>`;
}
function icon15(c, bg, id) {
  return `<div style="font-size:120px;display:flex;justify-content:center;align-items:center;height:100%">${routeS(c, bg, id)}</div>`;
}

// D: equator — the word is sliced by a flight line; top half blue, bottom half green
const P16 = { name: 'Ekvator', sub: 'Söz ekvatorla kəsilir, təyyarə xətt boyu uçur', blue: '#0E2C63', green: '#1F5F3F', leaf: '#5DBB8A' };
function word16(c, bg, id) {
  return `<div class="wm" style="font-family:'Inter';font-weight:800;letter-spacing:.03em;display:flex;align-items:center;position:relative">
    <span style="display:inline-block;line-height:.74;padding-top:.01em;background:linear-gradient(to bottom,${c.t1} 0 50%,${c.t2} 50% 100%);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative">VISGLOBAL
      <span style="position:absolute;left:0;right:0;top:calc(50% - .025em);height:.05em;background:${bg}"></span></span>
    <span style="display:inline-flex;align-items:center;margin-left:.06em">
      <span style="width:.7em;height:0;border-top:.035em dashed ${c.line}"></span>
      <svg viewBox="-24 -24 48 48" style="width:.55em;height:.55em;display:block"><path d="${PLANE}" fill="${c.plane}"/></svg></span></div>`;
}
function icon16(c, bg, id) {
  return `<div style="font-size:96px;display:flex;justify-content:center;align-items:center;height:100%;font-family:'Inter';font-weight:800">
    <span style="display:inline-block;line-height:.74;background:linear-gradient(to bottom,${c.t1} 0 50%,${c.t2} 50% 100%);-webkit-background-clip:text;background-clip:text;color:transparent;position:relative">VG
    <span style="position:absolute;left:-.1em;right:-.1em;top:calc(50% - .025em);height:.05em;background:${bg}"></span></span></div>`;
}

// ---------- concept table ----------
const concepts = [
  {
    n: 1, p: P1, swatches: [['Deep Navy', P1.navy], ['Forest Green', P1.green], ['Mint', P1.mint]],
    light: { t1: P1.navy, t2: P1.green, orbitA: P1.navy }, dark: { t1: '#fff', t2: P1.mint, orbitA: '#fff' }, darkBg: P1.navy,
    icon: icon1, word: word1, appBg: P1.navy, app: { orbitA: '#fff' },
  },
  {
    n: 2, p: P2, swatches: [['Midnight', P2.navy], ['Emerald', P2.green], ['Gold', P2.gold]],
    light: { t1: P2.navy, t2: P2.green, ring: P2.navy }, dark: { t1: '#fff', t2: P2.gold, ring: '#fff' }, darkBg: P2.navy,
    icon: icon2, word: word2, appBg: P2.navy, app: { ring: '#fff' },
  },
  {
    n: 3, p: P3, swatches: [['Royal Blue', P3.blue], ['Teal Green', P3.green], ['Qradiyent', `linear-gradient(135deg,${P3.blue},${P3.green})`]],
    light: { t1: P3.blue, t2: P3.green, a: P3.blue, b: P3.green }, dark: { t1: '#fff', t2: '#6FE3C2', a: '#fff', b: '#6FE3C2' },
    darkBg: `linear-gradient(135deg,${P3.blue},${P3.green})`, darkCut: '#125F7E',
    icon: icon3, word: word3, appBg: `linear-gradient(135deg,${P3.blue},${P3.green})`, appCut: '#125F7E', app: { a: '#fff', b: '#fff' },
  },
  {
    n: 4, p: P4, swatches: [['Navy', P4.navy], ['Forest Sage', P4.green], ['Mist', '#E8EFEA']],
    light: { t1: P4.navy, t2: P4.green, o: P4.green, plane: P4.navy }, dark: { t1: '#fff', t2: '#7FC8A2', o: '#7FC8A2', plane: '#fff' }, darkBg: P4.navy,
    icon: globeO, word: word4, wordOnly: true, appBg: P4.navy, app: { o: '#7FC8A2', plane: '#fff' },
  },
  {
    n: 5, p: P5, swatches: [['Deep Navy', P5.navy], ['Forest', P5.green], ['Mint', P5.mint]],
    light: { t1: P5.navy, t2: P5.green, body: P5.navy, globe: '#fff', lines: P5.green, trail: P5.mint, plane: P5.green },
    dark: { t1: '#fff', t2: P5.mint, body: '#fff', globe: P5.navy, lines: P5.mint, trail: P5.mint, plane: P5.mint }, darkBg: P5.navy,
    icon: icon5, word: word5, appBg: P5.green, app: { body: '#fff', globe: P5.green, lines: P5.mint, trail: P5.mint, plane: P5.mint },
  },
  {
    n: 6, p: P6, swatches: [['Midnight', P6.navy], ['Forest', P6.green], ['Leaf', P6.leaf]],
    light: { t1: P6.navy, t2: P6.green, dots: P6.navy, f1: P6.leaf, f2: P6.navy, f3: P6.green },
    dark: { t1: '#fff', t2: P6.leaf, dots: '#ffffff', f1: P6.leaf, f2: '#fff', f3: P6.green }, darkBg: P6.navy,
    icon: icon6, word: word6, appBg: P6.navy, app: {},
  },
  {
    n: 7, p: P7, swatches: [['Deep Blue', P7.navy], ['Forest', P7.green], ['Mint', P7.mint]],
    light: { t1: P7.navy, t2: P7.green, ring: P7.navy, bar: P7.green, mer: P7.green, plane: P7.mint },
    dark: { t1: '#fff', t2: P7.mint, ring: '#fff', bar: P7.mint, mer: '#ffffff55', plane: P7.mint }, darkBg: P7.navy,
    icon: icon7, word: word7, appBg: P7.navy, app: {},
  },
  {
    n: 8, p: P8, swatches: [['Midnight', P8.navy], ['Forest', P8.green], ['Apricot', P8.apricot]],
    light: { t1: P8.navy, t2: P8.green, cover: P8.green, spine: P8.navy, emb: P8.apricot, trail: P8.apricot, plane: P8.apricot },
    dark: { t1: '#fff', t2: P8.apricot, cover: P8.green, spine: '#0A1428', emb: P8.apricot, trail: P8.apricot, plane: P8.apricot }, darkBg: P8.navy,
    icon: icon8, word: word8, appBg: P8.navy, app: {},
  },
  {
    n: 9, p: P9, swatches: [['Navy', P9.navy], ['Forest', P9.green], ['Gold', P9.gold]],
    light: { t1: P9.navy, t2: P9.green, wing: P9.navy, globe: P9.green, lines: '#fff', plane: P9.gold },
    dark: { t1: '#fff', t2: P9.gold, wing: P9.gold, globe: P9.green, lines: '#fff', plane: '#fff' }, darkBg: P9.navy,
    icon: icon9, word: word9, aspect: 1.5, appBg: P9.navy, app: {},
  },
  {
    n: 10, p: P10, swatches: [['Ocean', P10.ocean], ['Emerald', P10.green], ['Sky', P10.sky]],
    light: { t1: P10.ocean, t2: P10.green, pin: P10.ocean, globe: P10.green, lines: '#fff', orbit: P10.sky, plane: P10.green },
    dark: { t1: '#fff', t2: P10.sky, pin: '#fff', globe: P10.green, lines: '#fff', orbit: P10.sky, plane: P10.sky }, darkBg: P10.ocean,
    icon: icon10, word: word10, appBg: P10.ocean, app: {},
  },
  {
    n: 11, p: P11, swatches: [['Indigo', P11.indigo], ['Forest', P11.green], ['Lime', P11.lime]],
    light: { t1: P11.indigo, t2: P11.green, loop: P11.indigo, globe: P11.green, lines: '#fff', plane: P11.green },
    dark: { t1: '#fff', t2: P11.lime, loop: '#fff', globe: P11.green, lines: '#fff', plane: P11.lime }, darkBg: P11.indigo,
    icon: icon11, word: word11, appBg: P11.indigo, app: {},
  },
  {
    n: 12, p: P12, swatches: [['Petrol', P12.petrol], ['Pine', P12.pine], ['Sand', P12.sand]],
    light: { t1: P12.petrol, t2: P12.pine, ring: P12.petrol, lines: P12.pine, n: P12.pine, n2: '#3D7A5E', s: P12.sand, s2: '#CDB277' },
    dark: { t1: '#fff', t2: P12.sand, ring: '#fff', lines: P12.sand, n: P12.sand, n2: '#CDB277', s: '#3D7A5E', s2: P12.pine }, darkBg: P12.petrol,
    icon: icon12, word: word12, appBg: P12.petrol, app: {},
  },
  {
    n: 13, p: P13, swatches: [['Ocean', P13.ocean], ['Forest', P13.green], ['Seafoam', P13.foam]], wordOnly: true, htmlIcon: true,
    light: { t1: P13.ocean, t2: P13.green, globe: P13.green, gline: '#fff' },
    dark: { t1: '#fff', t2: P13.foam, globe: P13.green, gline: P13.foam }, darkBg: P13.ocean,
    icon: icon13, word: word13, appBg: P13.ocean, app: {},
  },
  {
    n: 14, p: P14, swatches: [['Ink', P14.ink], ['Stamp Green', P14.green], ['Paper', P14.paper]], wordOnly: true, htmlIcon: true,
    light: { t2: P14.ink, stamp: P14.green }, dark: { t2: '#fff', stamp: '#7CCBA2' }, darkBg: P14.ink,
    icon: icon14, word: word14, appBg: P14.paper, appCut: P14.paper, app: { stamp: P14.green },
  },
  {
    n: 15, p: P15, swatches: [['Midnight', P15.mid], ['Forest', P15.green], ['Silver', P15.silver]], wordOnly: true, htmlIcon: true,
    light: { t1: P15.mid, t2: P15.mid, road: P15.green, dash: '#fff', plane: P15.green },
    dark: { t1: '#fff', t2: '#fff', road: P15.green, dash: P15.silver, plane: P15.silver }, darkBg: P15.mid,
    icon: icon15, word: word15, appBg: P15.mid, app: {},
  },
  {
    n: 16, p: P16, swatches: [['Deep Blue', P16.blue], ['Forest', P16.green], ['Leaf', P16.leaf]], wordOnly: true, htmlIcon: true,
    light: { t1: P16.blue, t2: P16.green, line: P16.leaf, plane: P16.green },
    dark: { t1: '#fff', t2: P16.leaf, line: P16.leaf, plane: P16.leaf }, darkBg: P16.blue,
    icon: icon16, word: word16, appBg: P16.blue, app: {},
  },
];
// SET=v1 -> original four; SET=v2 (default) -> V monogram (chosen) + three new concepts
const SETS = { v1: [1, 2, 3, 4], v2: [3, 5, 6, 7], v3: [3, 7, 8], v4: [9, 10, 11, 12], v5: [13, 14, 15, 16] };
const CHOSEN = [3, 7];
const SET = process.env.SET || 'v5';
const LETTER = SET === 'v4';
const active = SETS[SET].map((n, i) => ({ ...concepts.find(c => c.n === n), k: ['v4', 'v5'].includes(SET) ? 'ABCD'[i] : i + 1 }));
const OUT = path.join(__dirname, SET === 'v1' ? 'previews' : 'previews-' + SET);
fs.mkdirSync(OUT, { recursive: true });

const LIGHT = '#F6F7F9';

function lockup(c, cols, bg, id, size, iconSize) {
  if (c.wordOnly) return `<div style="font-size:${size}px">${c.word(cols, bg, id, size)}</div>`;
  return `<div class="lock" style="font-size:${size}px">
    <div style="width:${iconSize * (c.aspect || 1)}px;height:${iconSize}px">${c.icon(cols, bg, id)}</div>${c.word(cols)}</div>`;
}

function card(c) {
  const cut = c.darkCut || c.darkBg;
  const appCut = c.appCut || c.appBg;
  return `<section class="card" id="c${c.n}">
  <header><span class="num">${['v4', 'v5'].includes(SET) ? '4-CÜ YER · SEÇİM' : 'KONSEPT'} ${c.k}</span><span class="ttl">${c.p.name}</span><span class="sub">${c.p.sub}</span><span class="brand">VISGLOBAL · loqo təklifi</span></header>
  <div class="hero">${lockup(c, c.light, LIGHT, 'h' + c.n, 96, 230)}</div>
  <div class="row">
    <div class="tile" style="background:${c.darkBg}">${lockup(c, c.dark, cut, 'd' + c.n, 40, 100)}<span class="cap" style="color:#ffffffb0">Tünd fonda</span></div>
    <div class="tile" style="background:#E9ECF0">
      <div class="app" style="background:${c.appBg}"><div style="width:${c.htmlIcon ? 150 : c.wordOnly ? 104 : 140}px;height:${c.htmlIcon ? 150 : c.wordOnly ? 104 : 140}px">${c.icon({ ...c.dark, ...c.app }, appCut, 'a' + c.n)}</div></div>
      <span class="cap">İkon · avatar</span></div>
    <div class="tile pal" style="background:#fff">
      ${c.swatches.map(([n, v]) => `<div class="sw"><div class="chip" style="background:${v}"></div><b>${n}</b><i>${v.startsWith('#') ? v : 'navy → green'}</i></div>`).join('')}
      <span class="cap">Rəng palitrası · Inter</span></div>
  </div></section>`;
}

function overview() {
  return `<section class="ov" id="ov">
  <header><span class="brand" style="margin:0">VISGLOBAL</span><span class="sub" style="margin-left:16px">${SET === 'v5' ? '4-cü loqo: söz loqoları' : SET === 'v4' ? '4-cü loqo üçün seçimlər' : '4 loqo istiqaməti — ilkin baxış'}</span></header>
  <div class="grid">${active.map(c => `<div class="cell"><span class="tag">${c.k} · ${c.p.name}${SET === 'v3' && CHOSEN.includes(c.n) ? ' · ✓ seçilib' : ''}</span>${lockup(c, c.light, '#fff', 'o' + c.n, c.htmlIcon ? 64 : 42, 116)}</div>`).join('')}${active.length === 3 ? '<div class="cell"><span class="tag">4 · növbəti</span><span style="font-size:22px;color:#b3bac5">gələcək konsept</span></div>' : ''}</div></section>`;
}

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}
body{background:#ccc;font-family:Inter}
.card{width:1200px;height:900px;background:${LIGHT};display:flex;flex-direction:column;margin-bottom:20px}
header{height:70px;display:flex;align-items:center;padding:0 48px;gap:16px;border-bottom:1px solid #e2e5ea;background:#fff}
.num{font-weight:700;font-size:13px;letter-spacing:.18em;color:#8a93a3}
.ttl{font-weight:700;font-size:20px;color:#1b2536}
.sub{font-size:15px;color:#6b7585}
.brand{margin-left:auto;font-size:13px;letter-spacing:.12em;color:#9aa2af;font-weight:600}
.hero{flex:1;display:flex;align-items:center;justify-content:center}
.lock{display:flex;align-items:center;gap:.28em}
.wm{line-height:1;white-space:nowrap}
.row{height:270px;display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:16px;padding:0 24px 24px}
.tile{border-radius:18px;display:flex;align-items:center;justify-content:center;position:relative;overflow:hidden}
.cap{position:absolute;left:18px;bottom:12px;font-size:12px;letter-spacing:.08em;color:#7b8494;text-transform:uppercase;font-weight:600}
.app{width:170px;height:170px;border-radius:40px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px #0003}
.pal{gap:14px;padding-bottom:20px}
.sw{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:12px;color:#1b2536}
.chip{width:72px;height:72px;border-radius:50%;box-shadow:inset 0 0 0 1px #0001}
.sw i{font-style:normal;color:#7b8494;font-size:11px}
.ov{width:1200px;height:900px;background:#fff;display:flex;flex-direction:column}
.grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:1px;background:#e5e8ec}
.cell{background:${LIGHT};display:flex;align-items:center;justify-content:center;position:relative}
.tag{position:absolute;top:18px;left:22px;font-size:13px;font-weight:600;color:#7b8494;letter-spacing:.06em}
</style></head><body>${overview()}${active.map(card).join('')}</body></html>`;



module.exports = { concepts, lockup, LIGHT };
if (require.main === module) (async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1240, height: 1000 }, deviceScaleFactor: 2 });
  await pg.setContent(html);
  await pg.evaluate(() => document.fonts.ready);
  await (await pg.$('#ov')).screenshot({ path: path.join(OUT, '0-umumi-baxis.png') });
  for (const c of active) {
    const slug = c.p.name.toLowerCase().replace(/ö/g, 'o').replace(/ü/g, 'u').replace(/ə/g, 'e').replace(/ç/g, 'c').replace(/[^a-z0-9]+/g, '-');
    await (await pg.$('#c' + c.n)).screenshot({ path: path.join(OUT, `${c.k}-${slug}.png`) });
  }
  await b.close();
  console.log(fs.readdirSync(OUT));
})();
