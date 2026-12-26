const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path=require('path');
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  for (const f of process.argv.slice(2)) {
    const p=await (await b.newContext({viewport:{width:1280,height:900},locale:'fr-FR'})).newPage();
    await p.goto('file://'+path.resolve(f)); await p.evaluate(()=>document.fonts.ready);
    console.log(path.basename(path.dirname(f)), JSON.stringify(await p.evaluate(()=>{
      const out=[];
      for (const t of document.querySelectorAll('main table')) {
        let e=t.parentElement; while(e && !/(auto|scroll|hidden)/.test(getComputedStyle(e).overflowX)) e=e.parentElement;
        const th=[...t.querySelectorAll('thead th')].map(x=>x.textContent.trim()+':'+Math.round(x.getBoundingClientRect().width));
        out.push({cadre:e&&e.className, sw:e&&e.scrollWidth, cw:e&&e.clientWidth, table:Math.round(t.getBoundingClientRect().width), tcls:t.className, th, pad:getComputedStyle(t.querySelector('td')).padding, font:getComputedStyle(t.querySelector('td')).fontSize});
      }
      return out;
    })));
  }
  await b.close();
})();
