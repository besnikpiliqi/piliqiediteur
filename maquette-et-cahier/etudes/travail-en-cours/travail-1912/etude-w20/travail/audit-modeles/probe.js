const { chromium } = require('playwright'); const FP = require('./fp.js');
(async()=>{
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1280,height:900}});
  await p.goto('file://'+process.argv[2]); await p.waitForTimeout(400);
  const r = await p.evaluate(FP); delete r.texte; console.log(JSON.stringify(r,null,1));
  await b.close();
})();
