const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24m/avant/';
(async()=>{
  const b=await chromium.launch(); const rel=process.argv[2];
  for (const [nom,base] of [['avant',AV],['nouv',EC]]) {
    const pg=await (await b.newContext({viewport:{width:1280,height:900}})).newPage();
    await pg.goto('file://'+base+rel); await pg.evaluate(()=>document.fonts.ready);
    const el=await pg.$(process.argv[3]);
    await el.screenshot({path:`/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24m/nav-${nom}.png`});
    console.log(nom, JSON.stringify(await el.boundingBox()));
  }
  await b.close();
})();
