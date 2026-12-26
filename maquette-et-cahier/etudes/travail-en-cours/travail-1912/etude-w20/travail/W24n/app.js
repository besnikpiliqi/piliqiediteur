// node app.js <chemin sous EC> <largeur> <clair|sombre> <sortie.png> [hauteur] [offset depuis le haut de #app]
const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const [,,p,w,th,out,h,off]=process.argv;
  const b=await chromium.launch();
  const pg=await (await b.newContext({viewport:{width:+w,height:900},colorScheme:th==='sombre'?'dark':'light'})).newPage();
  await pg.goto('file://'+EC+p); await pg.evaluate(()=>document.fonts.ready);
  const top=await pg.evaluate(()=>document.querySelector('#app').getBoundingClientRect().top+scrollY);
  await pg.screenshot({path:out,fullPage:true,clip:{x:0,y:top+(+off||0),width:+w,height:+h||1000}});
  await b.close();
})();
