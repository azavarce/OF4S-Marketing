// Render option 6 artwork SVGs to exact-size PDFs (transparent) + preview PNGs.
const {chromium}=require('playwright');const fs=require('fs');
const J=[['left','pod-glass_OPTION6_LEFT-glass_frosted-vinyl-cut_23.03x83.86in_PRINT.pdf'],
         ['right','pod-glass_OPTION6_RIGHT-glass_printed-graphics_23.03x83.86in_PRINT.pdf']];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [n,f] of J){const s=fs.readFileSync(n+'.svg','utf8');
 await p.setContent(`<html><head><style>@page{margin:0}body{margin:0}svg{display:block}</style></head><body>${s}</body></html>`);
 await p.pdf({path:f,width:'23.03in',height:'83.86in',omitBackground:true});
 await p.setViewportSize({width:461,height:1678});
 await p.setContent(`<html><body style="margin:0;background:#e9edf1">${s.replace(/width="23.03in" height="83.86in"/,'width="461" height="1678"')}</body></html>`);
 await p.screenshot({path:`/tmp/claude-0/-home-user-OF4S-Marketing/8cb423fa-d579-59bf-a0ee-ba66dece871d/scratchpad/${n}6.png`});console.log(f);}
await b.close();})();
