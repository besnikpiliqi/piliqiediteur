const { chromium } = require('playwright'); const path=require('path');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch({args:['--lang=fr-FR']});
  for(const w of [1280,390]){
    const p=await b.newPage({viewport:{width:w,height:w===390?844:800},locale:'fr-FR',timezoneId:'Europe/Paris'});
    for(const n of ['PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer']){
      await p.goto('file://'+EC+'images-module-1d/images-remises-p1-p2-'+n+'.html'); await p.waitForTimeout(400);
      const r=await p.evaluate(()=>{const a=document.querySelector('.annotation').getBoundingClientRect();const m=document.querySelector('#modal .mod').getBoundingClientRect();return [a.bottom,a.height,m.top,m.bottom,document.documentElement.scrollHeight]});
      console.log(w,n,JSON.stringify(r));
    }
    await p.close();
  }
  await b.close();
})();
