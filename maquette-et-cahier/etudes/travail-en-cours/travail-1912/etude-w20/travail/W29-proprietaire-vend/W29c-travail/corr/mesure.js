const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  const pages=process.argv.slice(2);
  for(const f of pages) for(const w of [1280,390]){
    const ctx=await b.newContext({viewport:{width:w,height:900},locale:'fr-FR'});const p=await ctx.newPage();
    await p.goto('file://'+EC+f);await p.evaluate(()=>document.fonts.ready);
    const r=await p.evaluate(()=>{
      const al=[...document.querySelectorAll('[role=alert]')].find(x=>x.textContent.includes('Rien n’est facturé'));
      if(!al) return null;
      const bloc=al.parentElement, par=bloc.parentElement;
      const cs=getComputedStyle(par);
      const kids=[...par.children].filter(e=>e.getBoundingClientRect().height>0);
      return {par:par.tagName+'.'+par.className,disp:cs.display,rowGap:cs.rowGap,ecarts:kids.slice(1).map((e,i)=>({c:(e.className||e.tagName)+'|'+e.textContent.trim().slice(0,25),g:Math.round(e.getBoundingClientRect().top-kids[i].getBoundingClientRect().bottom)}))};
    });
    console.log(f.split('/').pop().slice(0,40),w,JSON.stringify(r));
    await ctx.close();
  }
  await b.close();
})();
