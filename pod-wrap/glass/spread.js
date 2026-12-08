const {chromium}=require('playwright');const fs=require('fs');
const inner=f=>fs.readFileSync(f,'utf8').replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
const DOOR=fs.readFileSync('door_outline.txt','utf8');const QR=fs.readFileSync('qr.txt','utf8').trim().split('|');
const PW=23.03,DW=33.03,PH=83.86,DGW=31.6,DGH=83.39,F=1.6,M=1.2,TW=F+PW+M+DW+M+PW+F,TH=PH+2*F+1.2;
const rr=(x,y,w,h,r)=>`M${x+r},${y} h${w-2*r} a${r},${r} 0 0 1 ${r},${r} v${h-2*r} a${r},${r} 0 0 1 -${r},${r} h-${w-2*r} a${r},${r} 0 0 1 -${r},-${r} v-${h-2*r} a${r},${r} 0 0 1 ${r},-${r}z`;
const OL='stroke="#111" stroke-width=".32" stroke-linejoin="round" paint-order="stroke"';
const qr=(x,y,s,pad=.6)=>{const n=+QR[1];return `<path fill="#fff" ${OL} d="${rr(x-pad,y-pad,s+2*pad,s+2*pad,.7)}"/><g transform="translate(${x},${y}) scale(${s/n})" fill="#1a1a1a">${QR[0]}</g>`};
const txt=(t,x,y,sz,o={})=>`<text x="${x}" y="${y}" font-size="${sz}" font-family="${o.f||'Inter'}" font-weight="${o.w||700}" text-anchor="middle" letter-spacing="${o.ls||0}" fill="${o.fill||'#fff'}" ${o.ol===false?'':OL}>${t}</text>`;
// p1 = extra art on panel 1 (panel coords), base = svg file for panel1, across = art in pod coords
function pod({base,p1='',across='',floor=''}){
 const g=[`<rect x="0" y="0" width="${TW}" height="${TH}" rx="3.5" fill="#1f1f21"/>`];let x=F;
 const P1x=x;g.push(`<rect x="${x}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`);
 g.push(`<svg x="${x}" y="${F}" width="${PW}" height="${PH}" viewBox="0 0 ${PW} ${PH}" overflow="hidden">${base?inner(base):''}${p1}</svg>`);
 x+=PW+M;const dx=x+(DW-DGW)/2,dy=F+(PH-DGH)/2;
 g.push(`<g transform="translate(${dx},${dy})"><path d="${DOOR}" fill="url(#gl)" stroke="#111" stroke-width=".25"/><rect x="2.2" y="30.9" width="1.9" height="22.3" rx=".9" fill="#9a6a3c"/></g>`);
 x+=DW+M;g.push(`<rect x="${x}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`);
 return floor+g.join('')+across;}
const D0=F+PW+M+(DW-DGW)/2,DY=F+(PH-DGH)/2,P3=F+PW+M+DW+M;
const mark=(x,y,s)=>`<path fill-rule="evenodd" fill="#F26A1B" ${OL} d="${rr(x,y,s,s,s*.36)} ${rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>`;
const A=5.97; // "Pod Rentals" width per unit font size (Inter Bold)
function lockup(cx,ytop,ybot){ // logo bottom, two-line name reading upward, in pod coords
 const L=ybot-ytop;const ws=L/(1.9+.55+A);const ms=1.9*ws,gap=.55*ws,band=1.83*ws,x1=cx-band/2+.73*ws;
 return `<g transform="translate(${x1},${ybot-ms-gap}) rotate(-90)"><text font-family="Inter" font-weight="700" font-size="${ws}" fill="#fff" ${OL}><tspan x="0" y="0">Workspace</tspan><tspan x="0" y="${ws*1.1}">Pod Rentals</tspan></text></g>`+mark(cx-ms/2,ybot-ms,ms);}
const qrc=(cx,ytop,qs=8.6)=>qr(cx-qs/2,ytop+.6,qs)+txt('BOOK A POD',cx,ytop+qs+1.2+1.4+1.0,1.38,{f:'Archivo Black',w:400,ls:.1});
const oline=(x,w,y)=>`<rect x="${x}" y="${y}" width="${w}" height=".8" fill="#F26A1B"/>`;
const L1=F+PW/2,R3=P3+PW/2,DC=D0+(4.75+DGW-.95)/2;
// 1 bookends: name+logo on the left glass, QR on the right glass, door clear
const c1=pod({across:lockup(L1,F+24,F+72)+qrc(R3,F+22)+oline(F,PW,F+78.5)});
// 2 one line-up across all three: logo | name | QR at the same height
const c2=pod({across:mark(L1-5.5,F+22,11)+txt('Workspace',DC,F+26.6,3.6)+txt('Pod Rentals',DC,F+30.6,3.6)+qrc(R3,F+22)+oline(F,PW,F+78.5)});
// 3 left glass + door: name+logo on the left, QR on the door next to the handle
const c3=pod({across:lockup(L1,F+24,F+72)+qrc(D0+11.5,DY+27)+oline(F,PW,F+78.5)});
const T=[[c1,'1 · Bookends (left + right glass)','Name and logo on the left, QR on the right, door stays clear. Balanced, and it frames the entrance.'],
 [c2,'2 · One line-up (all three)','Logo, name and QR side by side at the same height, read left to right. Most "designed" look.'],
 [c3,'3 · Left glass + door','Name and logo on the left, QR right next to the handle where people reach. Note: the QR moves when the door opens.']];
const gl=`<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/></linearGradient><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c6c0"/><stop offset="1" stop-color="#e9e7e3"/></linearGradient>`;
const tile=([c,t,d])=>`<div class="t"><svg viewBox="-7 -2 ${TW+14} ${TH+20}">${'<defs>'+gl+'</defs>'+c}</svg><b>${t}</b><span>${d}</span></div>`;
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&family=Archivo+Black&family=JetBrains+Mono:wght@700&display=block" rel="stylesheet"><style>
body{margin:0;font-family:Inter;background:#fff;color:#1a1a1a;width:2400px}.w{padding:50px 60px}h1{font-size:44px;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 50px}.t svg{width:100%;display:block}.t b{display:block;font-size:28px;margin-top:6px}.t span{font-size:20px;color:#666}
</style></head><body><div class="w"><h1>Spreading the design across the panels</h1><p style='font-size:22px;color:#666;margin:-18px 0 28px'>Orange line on one glass only (bottom of the left glass). Everything else stays clear.</p><div class="g">${T.map(tile).join('')}</div></div></body></html>`;
fs.writeFileSync('concepts.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:900}});
await p.goto('file://'+process.cwd()+'/concepts.html',{waitUntil:'networkidle'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
