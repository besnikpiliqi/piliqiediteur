const { chromium } = require('playwright');
const F='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-1d/images-module-12-E12.6-limites-occasion.html';
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  for(const w of [1280,390]) for(const sch of ['light','dark']){
    const res=[];
    for(const oter of [false,true]){
      const ctx=await b.newContext({viewport:{width:w,height:900},locale:'fr-FR',colorScheme:sch});const p=await ctx.newPage();
      await p.goto('file://'+F);await p.evaluate(()=>document.fonts.ready);
      const r=await p.evaluate((oter)=>{const el=document.querySelector('.ajout--pleine');if(oter)el.classList.remove('ajout--pleine');
        return [...document.querySelectorAll('body *')].map(e=>{const r=e.getBoundingClientRect();return e.tagName+':'+Math.round(r.x)+','+Math.round(r.y)+','+Math.round(r.width)+','+Math.round(r.height)})},oter);
      res.push(r);await ctx.close();
    }
    const d=res[0].filter((x,i)=>x!==res[1][i]);
    console.log(w,sch,'differences',d.length,d.slice(0,5));
  }
  await b.close();
})();
