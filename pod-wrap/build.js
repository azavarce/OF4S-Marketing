const { chromium } = require('playwright');
const O='#F26A1B';
// logo mark: rounded square with inner cutout
const mark=(x,y,s,c)=>`<path fill-rule="evenodd" fill="${c}" d="M${x+s*.22},${y} h${s*.56} a${s*.22},${s*.22} 0 0 1 ${s*.22},${s*.22} v${s*.56} a${s*.22},${s*.22} 0 0 1 -${s*.22},${s*.22} h-${s*.56} a${s*.22},${s*.22} 0 0 1 -${s*.22},-${s*.22} v-${s*.56} a${s*.22},${s*.22} 0 0 1 ${s*.22},-${s*.22}z M${x+s*.38},${y+s*.25} h${s*.24} a${s*.13},${s*.13} 0 0 1 ${s*.13},${s*.13} v${s*.24} a${s*.13},${s*.13} 0 0 1 -${s*.13},${s*.13} h-${s*.24} a${s*.13},${s*.13} 0 0 1 -${s*.13},-${s*.13} v-${s*.24} a${s*.13},${s*.13} 0 0 1 ${s*.13},-${s*.13}z"/>`;
const QR=require('fs').readFileSync('qr.txt','utf8').trim().split('|');
const qr=(x,y,s)=>`<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#fff"/><g transform="translate(${x},${y}) scale(${s/QR[1]})" fill="#000">${QR[0]}</g>`;
const old=(x,y,s)=>`<rect x="${x}" y="${y}" width="${s}" height="${s}" fill="#fff"/><rect x="${x+.4}" y="${y+.4}" width="${s-.8}" height="${s-.8}" fill="none" stroke="#999" stroke-width=".08" stroke-dasharray=".3 .2"/><text x="${x+s/2}" y="${y+s/2-.3}" font-size=".9" text-anchor="middle" fill="#666" font-weight="700">QR CODE</text><text x="${x+s/2}" y="${y+s/2+.9}" font-size=".6" text-anchor="middle" fill="#666">website URL needed</text>`;
// band artwork in inches, width 74.8, height 18 (bottom of side panel)
const W=74.8,H=18;
const band=(bg)=>`${bg?`<rect width="${W}" height="${H}" fill="#2a2a2a"/>`:''}
${mark(5,3.2,7,O)}
<text x="14" y="6.6" font-size="3.1" font-weight="700" fill="#fff">Workspace</text>
<text x="14" y="10.1" font-size="3.1" font-weight="700" fill="#fff">Pod Rentals</text>
${qr(W-14,2.5,8.5)}
<text x="${W-9.75}" y="12.4" font-size=".75" text-anchor="middle" fill="#fff" letter-spacing=".05">SCAN TO BOOK</text>
<rect x="0" y="${H-4}" width="${W}" height="1" fill="${O}"/>`;
const head=`<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=block" rel="stylesheet"><style>@page{margin:0}body{margin:0}svg{display:block;font-family:Inter,Arial,sans-serif}</style>`;
const print=`<html><head>${head}</head><body><svg xmlns="http://www.w3.org/2000/svg" width="${W}in" height="${H}in" viewBox="0 0 ${W} ${H}">${band(false)}</svg></body></html>`;
// mockup of full side panel 74.8 x 90.6
const PH=90.6;
const mock=`<html><head>${head}</head><body style="background:#eee;padding:40px"><svg xmlns="http://www.w3.org/2000/svg" width="560" viewBox="-6 -6 ${W+12} ${PH+16}">
<rect width="${W}" height="${PH}" rx="4" fill="#2a2a2a"/>
<g transform="translate(0,${PH-H})">${band(false)}</g>
<text x="${W/2}" y="${PH+7}" font-size="2.4" text-anchor="middle" fill="#444">Side panel 74.8" W × 90.6" H — decal zone: bottom 18"</text></svg></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.setContent(print,{waitUntil:'networkidle'});
await p.pdf({path:'pod-side-decal_74.8x18in_PRINT.pdf',width:W+'in',height:H+'in',printBackground:true});
await p.setContent(mock,{waitUntil:'networkidle'});await p.screenshot({path:'pod-side-mockup.png',fullPage:true});
await b.close();})();
