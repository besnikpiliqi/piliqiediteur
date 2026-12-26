const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
for(const f of process.argv.slice(2)){const out=[];for(const w of [1280,390]){const p=await (await b.newContext({viewport:{width:w,height:900},locale:'fr-FR'})).newPage();await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const a=document.querySelector('.annotation');const m=document.querySelector('#modal .ov > *, .voile > *');return [a?Math.round(a.getBoundingClientRect().bottom):null,m?Math.round(m.getBoundingClientRect().top+scrollY):null]});out.push(w+': bande bas '+r[0]+', fenêtre haut '+r[1]);}
console.log(path.basename(f),out.join(' | '));}
await b.close();})();
