// Render each glass SVG to a print PDF (transparent background, all text as outlines).
const {chromium}=require('playwright');const fs=require('fs');
const J=[['panel','pod-glass_OPTION1_left-glass_23.03x83.86in_PRINT.pdf',23.03,83.86],
 ['door','pod-glass_OPTION2_door_31.6x83.39in_PRINT.pdf',31.6,83.39],
 ['rotated','pod-glass_OPTION3_left-glass-vertical-text_23.03x83.86in_PRINT.pdf',23.03,83.86]];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [n,f,w,h] of J){await p.setContent(`<html><head><style>@page{margin:0}body{margin:0}svg{display:block}</style></head><body>${fs.readFileSync(`glass_${n}.svg`,'utf8')}</body></html>`);
 const out=process.env.SUF?f.replace('_PRINT',process.env.SUF+'_PRINT'):f;await p.pdf({path:out,width:w+'in',height:h+'in',omitBackground:true});console.log(out,w,h);}
await b.close();})();
