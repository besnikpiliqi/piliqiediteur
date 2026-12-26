const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:900}});
await pg.goto('file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'+process.argv[2]+'.html');await pg.evaluate(()=>document.fonts.ready);
console.log(JSON.stringify(await pg.evaluate(()=>{const t=document.querySelector('table.cpt-t');const tr=t.getBoundingClientRect();
return [...t.querySelectorAll('td,th')].filter(e=>e.scrollWidth>e.clientWidth||e.getBoundingClientRect().right>tr.right+0.5).map(e=>(e.dataset.l||e.textContent)+':'+e.scrollWidth+'>'+e.clientWidth+' r'+Math.round(e.getBoundingClientRect().right)+' t'+Math.round(tr.right))}),null,0));
await b.close()})();
