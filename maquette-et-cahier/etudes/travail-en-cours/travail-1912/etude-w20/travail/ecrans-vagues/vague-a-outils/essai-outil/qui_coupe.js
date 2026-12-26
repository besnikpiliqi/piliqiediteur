const { chromium } = require('playwright'); const path=require('path');
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  for (const f of process.argv.slice(2)) {
    const ctx=await b.newContext({viewport:{width:1280,height:900},locale:'fr-FR'}); const p=await ctx.newPage();
    await p.goto('file://'+path.resolve(f)); await p.evaluate(()=>document.fonts.ready);
    const r=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return !e.closest('[inert],svg,.sr')&&!e.classList.contains('sr')&&(e.scrollWidth>e.clientWidth+1)&&(cs.overflowX==='hidden'||cs.textOverflow==='ellipsis')&&e.clientWidth>0}).slice(0,3).map(e=>({tag:e.tagName,cls:e.className,txt:e.innerText.slice(0,80),parent:(e.parentElement.className||e.parentElement.tagName),sw:e.scrollWidth,cw:e.clientWidth,to:getComputedStyle(e).textOverflow})));
    console.log(f.split('/').slice(-1)[0], JSON.stringify(r));
    await ctx.close();
  }
  await b.close();
})();
