const { chromium } = require('playwright');
(async()=>{
  const [,, f, out] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1280,height:900}});
  await p.goto('file://'+f); await p.waitForTimeout(500);
  console.log(await p.evaluate(()=>[...document.body.children].map(e=>e.tagName+'.'+e.className+'#'+e.id).join('\n')));
  await p.screenshot({path:out, fullPage:true});
  await b.close();
})();
