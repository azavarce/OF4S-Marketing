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
// 1 frosted logo shape framing the QR
const s1=22,mx=(PW-s1)/2,my=17;
const c1=pod({p1:`<path fill-rule="evenodd" fill="rgba(255,255,255,.6)" d="${rr(mx,my,s1,s1,s1*.36)} ${rr(mx+s1*.25,my+s1*.25,s1*.5,s1*.5,s1*.11)}"/>`+qr(PW/2-4.3,my+s1/2-4.3,8.6)
 +txt('Workspace',PW/2,my+s1+6,3.1)+txt('Pod Rentals',PW/2,my+s1+9.6,3.1)+txt('BOOK A POD',PW/2,my+s1+13.4,1.3,{f:'Archivo Black',w:400,ls:.1})});
// 2 orange line across all three panels
const ly=F+79;const c2=pod({base:'w/glass_rotated.svg',across:`<rect x="${F}" y="${ly}" width="${TW-2*F}" height=".8" fill="#F26A1B"/>`+
 [PW+F,PW+F+M+DW].map(v=>`<rect x="${v}" y="${ly-.2}" width="${M}" height="1.2" fill="#1f1f21"/>`).join('')});
// 3 short copy line above the QR
const c3=pod({base:'w/glass_rotated.svg',p1:txt('Quiet, on demand.',PW/2,18.4,2.05)});
// 4 spec tag
const c4=pod({base:'w/glass_rotated.svg',p1:`<rect x="${PW/2-5.4}" y="77.6" width="10.8" height=".22" fill="#F26A1B"/>`+txt('6-PERSON POD',PW/2,80.2,1.35,{f:'JetBrains Mono',w:700,ls:.15})});
// 6 floor decal in front of the door
const fy=TH,doorC=F+PW+M+DW/2;
const floorBg=`<rect x="-6" y="${TH-1}" width="${TW+12}" height="18" fill="url(#fl)"/>`;
const c6=pod({base:'w/glass_rotated.svg',floor:floorBg,across:`<g transform="translate(${doorC},${fy+8}) scale(1,.3)"><circle r="14" fill="#F26A1B"/>${qr(-4.6,-8.2,9.2,.5)}
 <text y="7.4" font-size="2.6" font-family="Archivo Black" text-anchor="middle" fill="#fff" letter-spacing=".1">SCAN TO BOOK</text></g>`});
const T=[[c1,'1 · Frosted logo shape','A big frosted version of the logo; the QR sits in its clear centre'],
 [c2,'2 · Orange line across the front','Thin orange stripe across all three glass panels'],
 [c3,'3 · Short copy line','A few words above the QR so people know why to scan'],
 [c4,'4 · Spec tag','Small "6-PERSON POD" label under the logo'],
 [c6,'5 · Floor decal','Round orange sticker on the floor where people stand to open the door']];
const gl=`<linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/></linearGradient><linearGradient id="fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9c6c0"/><stop offset="1" stop-color="#e9e7e3"/></linearGradient>`;
const tile=([c,t,d])=>`<div class="t"><svg viewBox="-7 -2 ${TW+14} ${TH+20}">${'<defs>'+gl+'</defs>'+c}</svg><b>${t}</b><span>${d}</span></div>`;
const html=`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;800&family=Archivo+Black&family=JetBrains+Mono:wght@700&display=block" rel="stylesheet"><style>
body{margin:0;font-family:Inter;background:#fff;color:#1a1a1a;width:2400px}.w{padding:50px 60px}h1{font-size:44px;margin:0 0 30px}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 50px}.t svg{width:100%;display:block}.t b{display:block;font-size:28px;margin-top:6px}.t span{font-size:20px;color:#666}
</style></head><body><div class="w"><h1>Creative add-ons — ideas</h1><div class="g">${T.map(tile).join('')}</div></div></body></html>`;
fs.writeFileSync('concepts.html',html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:900}});
await p.goto('file://'+process.cwd()+'/concepts.html',{waitUntil:'networkidle'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
