const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{ const b=await chromium.launch();
 for (const p of process.argv.slice(2)) { const pg=await (await b.newContext({viewport:{width:390,height:900}})).newPage();
  await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
  const r=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));
  console.log(r.sw<=r.cw?'OK':'DEBORDE',r.sw,r.cw,p.split('/').pop().slice(0,50)); }
 await b.close();})();
