const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const AV='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W24l/avant/';
(async()=>{
  const b=await chromium.launch();
  for (const base of [AV, EC]) for (const p of process.argv.slice(2)) {
    const pg=await (await b.newContext({viewport:{width:390,height:900}})).newPage();
    await pg.goto('file://'+base+p); await pg.evaluate(()=>document.fonts.ready);
    await pg.addStyleTag({content:'main.main{max-height:none!important;overflow:visible!important}'});
    console.log(base===AV?'avant':'après', p.split('/').pop(), JSON.stringify(await pg.evaluate(()=>{const m=document.querySelector('main');return {top:Math.round(m.getBoundingClientRect().top+scrollY),nat:Math.round(m.getBoundingClientRect().height),doc:document.documentElement.scrollHeight}})));
  }
  await b.close();
})();
