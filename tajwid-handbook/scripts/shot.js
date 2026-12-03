const {chromium}=require('playwright');
(async()=>{const [,,inp,out,w]=process.argv;const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:1,viewport:{width:+(w||900),height:800}});
await p.goto('file://'+require('path').resolve(inp));await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:out,fullPage:true});await b.close();})();
