const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:900}});
for(const p of process.argv.slice(2)){await pg.goto('file://'+EC+p+'.html');await pg.evaluate(()=>document.fonts.ready);
const r=await pg.evaluate(()=>{const tw=document.querySelector('.cpt-card .cpt-tw');const t=tw.querySelector('table');
const over=[...tw.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().right>tw.getBoundingClientRect().right+0.5).slice(0,6).map(e=>e.tagName+'.'+e.className+':'+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').slice(0,20));
return {tw:tw.className,twr:Math.round(tw.getBoundingClientRect().right),tsw:t.scrollWidth,twsw:tw.scrollWidth,twcw:tw.clientWidth,over,cls:t.className,j:t.dataset.journal}});
console.log(p,JSON.stringify(r));}
await b.close();})();
