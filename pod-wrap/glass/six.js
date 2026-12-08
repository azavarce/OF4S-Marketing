const {chromium}=require('playwright');const fs=require('fs');
const inner=f=>fs.readFileSync(f,'utf8').replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
const DOOR=fs.readFileSync('door_outline.txt','utf8');const QR=fs.readFileSync('qr.txt','utf8').trim().split('|');
const PW=23.03,DW=33.03,PH=83.86,DGW=31.6,DGH=83.39,F=1.6,M=1.2,TW=F+PW+M+DW+M+PW+F,TH=PH+2*F+1.2;
const rr=(x,y,w,h,r)=>`M${x+r},${y} h${w-2*r} a${r},${r} 0 0 1 ${r},${r} v${h-2*r} a${r},${r} 0 0 1 -${r},${r} h-${w-2*r} a${r},${r} 0 0 1 -${r},-${r} v-${h-2*r} a${r},${r} 0 0 1 ${r},-${r}z`;
const OL='stroke="#111" stroke-width=".32" stroke-linejoin="round" paint-order="stroke"';
const qr=(x,y,s,pad=.6)=>{const n=+QR[1];return `<path fill="#fff" ${OL} d="${rr(x-pad,y-pad,s+2*pad,s+2*pad,.7)}"/><g transform="translate(${x},${y}) scale(${s/n})" fill="#1a1a1a">${QR[0]}</g>`};
const txt=(t,x,y,sz,o={})=>`<text x="${x}" y="${y}" font-size="${sz}" font-family="${o.f||'Inter'}" font-weight="${o.w||700}" text-anchor="middle" letter-spacing="${o.ls||0}" fill="${o.fill||'#fff'}" ${o.ol===false?'':OL}>${t}</text>`;
// p1 = extra art on panel 1 (panel coords), base = svg file for panel1, across = art in pod coords
function pod({base,p1='',across='',floor='',defs=''}){
 const g=[`<rect x="0" y="0" width="${TW}" height="${TH}" rx="3.5" fill="#1f1f21"/>`];let x=F;
 const P1x=x;g.push(`<rect x="${x}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`);
 g.push(`<svg x="${x}" y="${F}" width="${PW}" height="${PH}" viewBox="0 0 ${PW} ${PH}" overflow="hidden">${base?inner(base):''}${p1}</svg>`);
 x+=PW+M;const dx=x+(DW-DGW)/2,dy=F+(PH-DGH)/2;
 g.push(`<g transform="translate(${dx},${dy})"><path d="${DOOR}" fill="url(#gl)" stroke="#111" stroke-width=".25"/><rect x="2.2" y="30.9" width="1.9" height="22.3" rx=".9" fill="#9a6a3c"/></g>`);
 x+=DW+M;g.push(`<rect x="${x}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`);
 return `<defs>${defs}</defs>`+floor+g.join('')+across;}
const D0=F+PW+M+(DW-DGW)/2,DY=F+(PH-DGH)/2,P3=F+PW+M+DW+M;
const mark=(x,y,s,fill='#F26A1B')=>`<path fill-rule="evenodd" fill="${fill}" ${fill=='#F26A1B'?OL:''} d="${rr(x,y,s,s,s*.36)} ${rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>`;
const A=5.97,L1=F+PW/2,R3=P3+PW/2,DC=D0+(4.75+DGW-.95)/2;
// safe areas: frame overlap from the drawing + 1" breathing room
const SAFE={l:.87+1,r:.59+1,t:1.38+1,b:1.18+1};
const clipP=(id,x0)=>`<clipPath id="${id}"><rect x="${x0+SAFE.l}" y="${F+SAFE.t}" width="${PW-SAFE.l-SAFE.r}" height="${PH-SAFE.t-SAFE.b}"/></clipPath>`;
const wm=(cx,ytop,sz)=>txt('Workspace',cx,ytop+sz*.73,sz)+txt('Pod Rentals',cx,ytop+sz*.73+sz*1.15,sz); // returns block of height ~1.9sz
const qrc=(cx,ytop,qs=8.6)=>qr(cx-qs/2,ytop+.6,qs)+txt('BOOK A POD',cx,ytop+qs+1.2+1.4+1.0,1.38,{f:'Archivo Black',w:400,ls:.1});
function lockTop(cx,ytop,ybot,maxBand){ // logo on top, two-line name below reading upward
 let ws=Math.min((ybot-ytop-10)/A,maxBand/1.83);const ms=Math.min(8,1.9*ws),gap=2,L=A*ws,yb=ytop+ms+gap+L,band=1.83*ws,x1=cx-band/2+.73*ws;
 return mark(cx-ms/2,ytop,ms)+`<g transform="translate(${x1},${yb}) rotate(-90)"><text font-family="Inter" font-weight="700" font-size="${ws}" fill="#fff" ${OL}><tspan x="0" y="0">Workspace</tspan><tspan x="0" y="${ws*1.1}">Pod Rentals</tspan></text></g>`;}
const T0=F+18; // common top line for logo / QR (QR centre ~61" off the floor)
// 1 Vertical bold
const c1=pod({across:`<rect x="${F+SAFE.l+.6}" y="${F+12}" width=".5" height="${66}" fill="#F26A1B"/>`+lockTop(L1+1.3,T0,F+76,13.5)+qrc(R3,T0)});
// 2 Modern geometric (shape high)  /  3 Modern geometric (shape low)
function geo(top){const s=26,x=F-5;return `<g clip-path="url(#c1)">${mark(x,top,s,'#F26A1B')}</g>`+wm(R3,top,3.1)+qrc(R3,top+3.1*1.9+3)}
const c2=pod({defs:clipP('c1',F),across:geo(T0)}),c3=pod({defs:clipP('c1',F),across:geo(F+40)});
// 4 Centered & clean (door stack + side lines)
const ly=T0+8+2.2+3.2*.95;
const c4=pod({across:mark(DC-3.75,T0-4,7.5)+wm(DC,T0+5.7,3.2)+qrc(DC,T0+5.7+3.2*1.9+2.6)+
 `<rect x="${F+PW-SAFE.r-11}" y="${ly-2.4}" width="11" height=".5" fill="#F26A1B"/><rect x="${P3+SAFE.l}" y="${ly-2.4}" width="11" height=".5" fill="#F26A1B"/>`});
// 5 Split layout
const c5=pod({across:mark(L1-3.75,T0,7.5)+wm(L1,T0+9.8,3.1)+`<rect x="${L1-3}" y="${T0+9.8+3.1*1.9+1.6}" width="6" height=".45" fill="#F26A1B"/>`+
 `<rect x="${D0+4.75+2.4}" y="${DY+44}" width=".45" height="${30}" fill="#F26A1B"/>`+qrc(R3,T0)});
// 6 Subtle pattern (frosted logo shape) + logo & name centred on the door + QR on the right glass
const c6=pod({defs:clipP('c6',F),across:`<g clip-path="url(#c6)">${mark(F-16.3,F+27,37.5,'rgba(255,255,255,.5)')}</g>`+mark(DC-4,T0,8)+wm(DC,T0+10.3,3.4)+qrc(R3,T0)});
const T=[[c1,'1 · Vertical bold','Logo on top, name reading upward, thin orange line; QR on the right glass, top aligned with the logo'],
 [c2,'2 · Modern geometric (high)','Big orange logo shape cut 1" before the frame; name + QR on the right glass, aligned to the top of the shape'],
 [c3,'3 · Modern geometric (low)','Same, with the shape lower on the glass; right side lines up with the top of the shape'],
 [c4,'4 · Centered & clean','Logo, name and QR centred on the door; short orange lines on both side glasses stop before the frame'],
 [c5,'5 · Split layout','Logo + name on the left, QR on the right (tops aligned), thin orange line on the door beside the handle'],
 [c6,'6 · Frosted logo shape ★','Big frosted logo shape on the left glass, kept inside the glass; logo + name centred on the door, QR on the right']];
const gl=`<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/></linearGradient><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c6c0"/><stop offset="1" stop-color="#e9e7e3"/></linearGradient>`;
const tile=([c,t,d])=>`<div class="t"><svg viewBox="-7 -2 ${TW+14} ${TH+20}">${'<defs>'+gl+'</defs>'+c}</svg><b>${t}</b><span>${d}</span></div>`;
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&family=Archivo+Black&family=JetBrains+Mono:wght@700&display=block" rel="stylesheet"><style>
body{margin:0;font-family:Inter;background:#fff;color:#1a1a1a;width:2400px}.w{padding:50px 60px}h1{font-size:44px;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 50px}.t svg{width:100%;display:block}.t b{display:block;font-size:28px;margin-top:6px}.t span{font-size:20px;color:#666}
</style></head><body><div class="w"><h1>Front glass — six layouts</h1><p style='font-size:22px;color:#666;margin:-18px 0 28px'>Drawn to scale from the pod drawing. Nothing touches the black frame: everything stays at least 1" inside the visible glass.</p><div class="g">${T.map(tile).join('')}</div></div></body></html>`;
fs.writeFileSync('concepts.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:900}});
await p.goto('file://'+process.cwd()+'/concepts.html',{waitUntil:'networkidle'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
