// To-scale front elevation (from vendor drawing); door glass traced (handle recess + hinge notches).
const {chromium}=require('playwright');const fs=require('fs');
const inner=n=>fs.readFileSync(`glass_${n}.svg`,'utf8').replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
const DOOR=fs.readFileSync('door_outline.txt','utf8');
const PW=23.03,DW=33.03,PH=83.86,DGW=31.6,DGH=83.39,F=1.6,M=1.2;
const TW=F+PW+M+DW+M+PW+F, TH=PH+2*F+1.2;
function pod(where,label,x0){
 const g=[`<rect x="${x0}" y="0" width="${TW}" height="${TH}" rx="3.5" fill="#1f1f21"/>`];
 let x=x0+F;const side=n=>{g.push(`<rect x="${x}" y="${F}" width="${PW}" height="${PH}" fill="url(#gl)"/>`);
  if(n)g.push(`<svg x="${x}" y="${F}" width="${PW}" height="${PH}" viewBox="0 0 ${PW} ${PH}">${inner(n)}</svg>`);};
 side(where==='door'?null:where);x+=PW+M;
 const dx=x+(DW-DGW)/2,dy=F+(PH-DGH)/2;
 g.push(`<g transform="translate(${dx},${dy})"><path d="${DOOR}" fill="url(#gl)" stroke="#111" stroke-width=".25"/>`+
  `<rect x="2.2" y="30.9" width="1.9" height="22.3" rx=".9" fill="#9a6a3c"/>`+
  (where==='door'?inner('door'):'')+`</g>`);
 x+=DW+M;side(null);
 g.push(`<text x="${x0+TW/2}" y="${TH+6}" font-size="3.2" font-weight="700" text-anchor="middle" fill="#111">${label}</text>`);
 return g.join('');}
const LIGHT=process.env.LIGHT==='1';const gap=14,W=3*TW+2*gap+8,H=TH+16;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="2400" height="${Math.round(2400*H/W)}" viewBox="-4 -6 ${W} ${H}" font-family="Inter,Arial">
<defs><linearGradient id="gl" x1="0" y1="0" x2="1" y2="1">${LIGHT?'<stop offset="0" stop-color="#f4f4f2"/><stop offset=".6" stop-color="#e3e4e2"/><stop offset="1" stop-color="#d2d4d3"/>':'<stop offset="0" stop-color="#5d7488"/><stop offset=".55" stop-color="#3f5466"/><stop offset="1" stop-color="#33424f"/>'}</linearGradient></defs>
${pod('panel','Option 1 — Left glass',0)}${pod('door','Option 2 — Door',TW+gap)}${pod('rotated','Option 3 — Left glass, vertical text',2*(TW+gap))}</svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:Math.round(2400*H/W)}});
await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=block" rel="stylesheet"></head><body style="margin:0;background:#fff">${svg}</body></html>`,{waitUntil:'networkidle'});
await p.screenshot({path:(process.env.OUT||'pod-glass-options-mockup')+(LIGHT?'_light-background.png':'.png')});await b.close();})();
