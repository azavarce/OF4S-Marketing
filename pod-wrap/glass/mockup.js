// To-scale front elevation (from vendor drawing) with each glass decal on panel 1.
const {chromium}=require('playwright');const fs=require('fs');
const inner=n=>fs.readFileSync(`glass_${n}.svg`,'utf8').replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
const PW=23.03,DW=33.03,PH=83.86,F=1.6,M=1.2; // panel, door, height, outer frame, mullion
const TW=F+PW+M+DW+M+PW+F, TH=PH+2*F+1.2;
function pod(n,label,x0){
 const g=[];g.push(`<rect x="${x0}" y="0" width="${TW}" height="${TH}" rx="3.5" fill="#1f1f21"/>`);
 let x=x0+F;const glass=(w,h)=>`<rect x="${x}" y="${F}" width="${w}" height="${h}" fill="url(#gl)"/>`;
 g.push(glass(PW,PH));g.push(`<svg x="${x}" y="${F}" width="${PW}" height="${PH}" viewBox="0 0 23.03 83.86">${inner(n)}</svg>`);
 x+=PW+M;g.push(glass(DW,PH-.47));g.push(`<rect x="${x+3}" y="${F+34}" width="1.1" height="16" rx=".5" fill="#9a6a3c"/>`);
 x+=DW+M;g.push(glass(PW,PH));
 g.push(`<text x="${x0+TW/2}" y="${TH+6}" font-size="3.2" font-weight="700" text-anchor="middle" fill="#111">${label}</text>`);
 g.push(`<text x="${x0+F+PW/2}" y="${-2}" font-size="2" text-anchor="middle" fill="#666">Panel 1 · 23.03" × 83.86"</text>`);
 return g.join('');}
const gap=14,W=2*TW+gap+8,H=TH+16;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="${Math.round(1800*H/W)}" viewBox="-4 -6 ${W} ${H}" font-family="Inter,Arial">
<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/></linearGradient></defs>
${pod('orange','Option 1 — QR on orange',0)}${pod('frost','Option 2 — QR on frosted square',TW+gap)}</svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:Math.round(1800*H/W)}});
await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=block" rel="stylesheet"></head><body style="margin:0;background:#fff">${svg}</body></html>`,{waitUntil:'networkidle'});
await p.screenshot({path:'pod-glass-options-mockup.png'});await b.close();})();
