// usage: node voir.js <chemin sous EC> <largeur> <clair|sombre> <sortie.png> [selecteur]
const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const [,, p, w, th, out, sel] = process.argv;
  const b=await chromium.launch();
  const ctx=await b.newContext({viewport:{width:+w,height:900},colorScheme:th==='sombre'?'dark':'light',deviceScaleFactor:1});
  const pg=await ctx.newPage();
  await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
  const info=await pg.evaluate(()=>({h:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,mainw:document.querySelector('main').getBoundingClientRect().width}));
  console.log(JSON.stringify(info));
  const el=await pg.$(sel||'section.carte:last-of-type');
  await el.screenshot({path:out});
  await b.close();
})();
