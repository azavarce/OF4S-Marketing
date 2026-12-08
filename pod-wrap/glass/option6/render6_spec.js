const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/spec.html');await p.pdf({path:'pod-glass_OPTION6_PRINTER-SPEC-SHEET.pdf',width:'11in',height:'8.5in',printBackground:true});
await p.setViewportSize({width:1056,height:816});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
