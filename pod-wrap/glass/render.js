// Render each glass SVG to a print PDF (transparent background) and a preview PNG on dark glass.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of ['vertical','horizontal']){const s=fs.readFileSync(`glass_${n}.svg`,'utf8');
 await p.setContent(`<html><head><style>@page{margin:0}body{margin:0}svg{display:block}</style></head><body>${s}</body></html>`);
 await p.pdf({path:`pod-glass-panel_${n}_23.03x83.86in_PRINT.pdf`,width:'23.03in',height:'83.86in',omitBackground:true});
 const px=s.replace(/width="23.03in" height="83.86in"/,'width="460" height="1677"');
 await p.setViewportSize({width:460,height:1677});await p.setContent(`<html><body style="margin:0;background:transparent">${px}</body></html>`);
 await p.screenshot({path:`glass_${n}_art.png`,omitBackground:true});}
await b.close();})();
