const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch(); const out={};
  for (const p of process.argv.slice(2)) {
    const pg=await (await b.newContext({viewport:{width:390,height:900}})).newPage();
    await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
    await pg.addStyleTag({content:'main.main{max-height:none!important;overflow:visible!important}'});
    out[p]=await pg.evaluate(()=>{const m=document.querySelector('main');return {top:Math.round(m.getBoundingClientRect().top+scrollY),nat:Math.round(m.getBoundingClientRect().height)}});
  }
  console.log(JSON.stringify(out)); await b.close();
})();
