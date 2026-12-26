// capture « débloquée » (sans le rognage de hauteur de la page) de la zone du tableau à 390
const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const [,,p,th,out,sel]=process.argv;
  const b=await chromium.launch();
  const ctx=await b.newContext({viewport:{width:390,height:900},colorScheme:th==='sombre'?'dark':'light'});
  const pg=await ctx.newPage();
  await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
  await pg.addStyleTag({content:'main.main{max-height:none!important;overflow:visible!important}'});
  const r=await pg.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));
  console.log(JSON.stringify(r));
  const el=await pg.$(sel||'section:has(.dos13)'); await el.screenshot({path:out});
  await b.close();
})();
