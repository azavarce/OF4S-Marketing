const { chromium } = require('playwright');
const O='#F26A1B';
// logo mark: rounded square with inner cutout
const rr=(x,y,w,h,r)=>`M${x+r},${y} h${w-2*r} a${r},${r} 0 0 1 ${r},${r} v${h-2*r} a${r},${r} 0 0 1 -${r},${r} h-${w-2*r} a${r},${r} 0 0 1 -${r},-${r} v-${h-2*r} a${r},${r} 0 0 1 ${r},-${r}z`;
const mark=(x,y,s,c)=>{return `<path fill-rule="evenodd" fill="${c}" d="${rr(x,y,s,s,s*.36)} ${rr(x+s*.25,y+s*.25,s*.5,s*.5,s*.11)}"/>`;};
const QR=require('fs').readFileSync('qr.txt','utf8').trim().split('|');
const qr=(x,y,s)=>`<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#fff"/><g transform="translate(${x},${y}) scale(${s/QR[1]})" fill="#000">${QR[0]}</g>`;
const old=(x,y,s)=>`<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#fff"/><rect x="${x+.4}" y="${y+.4}" width="${s-.8}" height="${s-.8}" fill="none" stroke="#999" stroke-width=".08" stroke-dasharray=".3 .2"/><text x="${x+s/2}" y="${y+s/2-.3}" font-size=".9" text-anchor="middle" fill="#666" font-weight="700">QR CODE</text><text x="${x+s/2}" y="${y+s/2+.9}" font-size=".6" text-anchor="middle" fill="#666">website URL needed</text>`;
// band artwork in inches, width 73.0, height 18 (bottom of side panel)
const W=73,H=30;
const band=(bg)=>`${bg?`<rect width="${W}" height="${H}" fill="#2a2a2a"/>`:''}
<g transform="translate(-1,0)">${mark(7,4.5,10,O)}
<path fill="#fff" d="${require('fs').readFileSync('text.txt','utf8')}"/>
${qr(57,4,11)}${process.env.CTA?`<path fill="#fff" d="${require('fs').readFileSync('cta.txt','utf8')}"/>`:''}</g>
<rect x="0" y="${H-6.25}" width="${W}" height="1.25" fill="${O}"/>`;
const head=`<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=block" rel="stylesheet"><style>@page{margin:0}body{margin:0}svg{display:block;font-family:Inter,Arial,sans-serif}</style>`;
const print=`<html><head>${head}</head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}in" height="${H}in" viewBox="0 0 ${W} ${H}">${band(false)}</svg></body></html>`;
// mockup of full side panel 73.0 x 81.9
const PH=81.9;
const mock=`<html><head>${head}</head><body style="background:#eee;padding:40px"><svg xmlns="http://www.w3.org/2000/svg" width="560" viewBox="-6 -6 ${W+12} ${PH+16}">
<rect width="${W}" height="${PH}" rx="4" fill="#2a2a2a"/>
<g transform="translate(0,${PH-H})">${band(false)}</g>
<text x="${W/2}" y="${PH+7}" font-size="2.4" text-anchor="middle" fill="#444">Side panel 73.0" W × 81.9" H — decal zone: bottom 30"</text></svg></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.setContent(print,{waitUntil:'networkidle'});
await p.pdf({path:`pod-side-decal_73.0x30in${process.env.CTA?'_with-CTA':''}_PRINT.pdf`,width:W+'in',height:H+'in',printBackground:true});
await p.setContent(mock,{waitUntil:'networkidle'});await p.screenshot({path:process.env.CTA?'pod-side-mockup_with-CTA.png':'pod-side-mockup.png',fullPage:true});
await b.close();})();
// full side panel: covers the whole pod side (74.8 x 90.6) + 2in bleed; design anchored to bottom, extra background on top
(async()=>{const B=2,FW=74.8,PH=90.6,ox=(FW-W)/2,bb=(PH-81.9)/2;
const full=`<html style="background:#2a2a2a"><head>${head}</head><body style="background:#2a2a2a"><svg xmlns="http://www.w3.org/2000/svg" width="${FW+2*B}in" height="${PH+2*B}in" viewBox="${-B} ${-B} ${FW+2*B} ${PH+2*B}"><rect x="${-B-1}" y="${-B-1}" width="${FW+2*B+2}" height="${PH+2*B+2}" fill="#2a2a2a"/><rect x="${-B}" y="${PH-bb-6.25}" width="${FW+2*B}" height="1.25" fill="${O}"/><g transform="translate(${ox},${PH-bb-H})">${band(false)}</g></svg></body></html>`;
const b=await chromium.launch();const p=await b.newPage();await p.setContent(full,{waitUntil:'networkidle'});
await p.pdf({path:`pod-side-FULL-PANEL_74.8x90.6in_+2in-bleed${process.env.CTA?'_with-CTA':''}_PRINT.pdf`,width:(FW+2*B)+'in',height:(PH+2*B)+'in',printBackground:true});await b.close();})();
