const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch({args:['--lang=fr-FR']});
  const p=await b.newPage({viewport:{width:1280,height:800},locale:'fr-FR'});
  for(const f of ['images-remises-p1-p2/PR4-retirer','images-module-1d/images-remises-p1-p2-PR4-retirer']){
    await p.goto('file://'+EC+f+'.html'); await p.waitForTimeout(300);
    console.log(f, JSON.stringify(await p.evaluate(()=>({voile:Math.round(document.querySelector('#modal .ov').getBoundingClientRect().bottom),page:document.documentElement.scrollHeight}))));
  }
  await b.close();
})();
