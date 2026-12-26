const { chromium } = require('playwright'); const path=require('path');
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  const extra=process.env.CSS||'';
  for(const f of process.argv.slice(2)){
    const ctx=await b.newContext({viewport:{width:1280,height:900},locale:'fr-FR'});
    const p=await ctx.newPage(); await p.goto('file://'+path.resolve(f)); await p.evaluate(()=>document.fonts.ready);
    if(extra) await p.addStyleTag({content:extra});
    const d=await p.evaluate(()=>{const t=document.querySelector('table.lx-t')||document.querySelector('.cx-t');const w=t.parentElement;
      return {wrap:w.clientWidth,table:t.scrollWidth,sw:document.documentElement.scrollWidth,
      cols:[...t.querySelectorAll('thead th')].map(e=>e.innerText.trim()+':'+Math.round(e.getBoundingClientRect().width)),
      wide:[...document.querySelectorAll('body *')].filter(e=>{if(e.closest('[inert],svg,.defile')||e.closest('details:not([open])'))return false;const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1}).slice(0,3).map(e=>e.className||e.tagName)}});
    console.log(f.split('/').pop(), JSON.stringify(d));
    await ctx.close();
  }
  await b.close();
})();
