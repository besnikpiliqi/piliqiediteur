const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch();
  for (const p of process.argv.slice(2)) {
    const pg=await (await b.newContext({viewport:{width:390,height:900}})).newPage();
    await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
    console.log(p, JSON.stringify(await pg.evaluate(()=>{
      const m=document.querySelector('main'); const t=document.querySelector('.dos13');
      const rows=[...document.querySelectorAll('.dos13 tbody tr')].map(r=>Math.round(r.getBoundingClientRect().height));
      const ann=document.querySelector('aside.annotation').getBoundingClientRect().height;
      return {top:Math.round(m.getBoundingClientRect().top+scrollY),mainH:Math.round(m.getBoundingClientRect().height),doc:document.documentElement.scrollHeight,table:t&&Math.round(t.getBoundingClientRect().height),rows,ann:Math.round(ann), sw:document.documentElement.scrollWidth}
    })));
  }
  await b.close();
})();
