const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
for(const f of process.argv.slice(2)){const p=await (await b.newContext({viewport:{width:1280,height:900},locale:'fr-FR'})).newPage();await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const t=document.querySelector('.tw table');return {ths:[...t.querySelectorAll('thead th')].map(e=>[e.textContent.trim(),Math.round(e.getBoundingClientRect().width)]),row:[...t.querySelectorAll('tbody tr:first-child td, tbody tr:nth-child(3) td')].map(e=>[Math.round(e.getBoundingClientRect().width),e.innerHTML.slice(0,260),getComputedStyle(e).whiteSpace])}});
console.log(JSON.stringify(r,null,0));}
await b.close();})();
