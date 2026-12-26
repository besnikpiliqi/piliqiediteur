const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch();
  for (const f of [process.argv[2], process.argv[3]]) {
    const pg=await (await b.newContext({viewport:{width:390,height:900}})).newPage();
    await pg.goto('file://'+f); await pg.evaluate(()=>document.fonts.ready);
    console.log(f.split('/').pop(), JSON.stringify(await pg.evaluate(()=>{const m=document.querySelector('main');const r=m.getBoundingClientRect();const t=document.querySelector('table.dos13, .tab13');const sec=t&&t.closest('section');return {doc:document.documentElement.scrollHeight,mainTop:r.top+scrollY,mainH:r.height,mainSH:m.scrollHeight,secTop:sec?sec.getBoundingClientRect().top+scrollY:null,secH:sec?sec.getBoundingClientRect().height:null}})));
  }
  await b.close();
})();
