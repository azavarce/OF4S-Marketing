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
const D0=F+PW+M+(DW-DGW)/2,P3=F+PW+M+DW+M,H=.8;
const seg=(x1,x2,y)=>`<rect x="${x1}" y="${y}" width="${x2-x1}" height="${H}" fill="#F26A1B"/>`;
const line=(y,gap)=>{let o=gap?seg(F,F+gap[0],y)+seg(F+gap[1],F+PW,y):seg(F,F+PW,y);
 const yd=y-F-(PH-DGH)/2;const left=(yd>23&&yd<60)?D0+4.75+.8:D0+.6;o+=seg(left,D0+DGW-1,y)+seg(P3,P3+PW,y);return o;};
const T=[[pod({base:'w/glass_rotated.svg',across:line(F+79)}),'Bottom','Like the side-panel design: a base line under the logo, ~9" off the floor'],
 [pod({base:'w/glass_rotated.svg',across:line(F+44.5,[6.4,16.6])}),'Handle height','Runs across at the handle, breaking around the name on the left glass'],
 [pod({base:'w/glass_rotated.svg',across:line(F+6)}),'Top','A header line just under the top frame, ~6" from the top']];
const gl=`<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/></linearGradient><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c6c0"/><stop offset="1" stop-color="#e9e7e3"/></linearGradient>`;
const tile=([c,t,d])=>`<div class="t"><svg viewBox="-7 -2 ${TW+14} ${TH+20}">${'<defs>'+gl+'</defs>'+c}</svg><b>${t}</b><span>${d}</span></div>`;
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&family=Archivo+Black&family=JetBrains+Mono:wght@700&display=block" rel="stylesheet"><style>
body{margin:0;font-family:Inter;background:#fff;color:#1a1a1a;width:2400px}.w{padding:50px 60px}h1{font-size:44px;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 50px}.t svg{width:100%;display:block}.t b{display:block;font-size:28px;margin-top:6px}.t span{font-size:20px;color:#666}
</style></head><body><div class="w"><h1>Orange line — where it could go</h1><div class="g">${T.map(tile).join('')}</div></div></body></html>`;
fs.writeFileSync('concepts.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:900}});
await p.goto('file://'+process.cwd()+'/concepts.html',{waitUntil:'networkidle'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
