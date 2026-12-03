const {chromium}=require('playwright');(async()=>{const [,,i,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+require('path').resolve(i));await p.evaluate(()=>document.fonts.ready);await p.pdf({path:o,width:'210mm',height:'297mm',printBackground:true});await b.close();})();
