const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:390,height:900}});
await pg.goto('file://'+EC+process.argv[2]+'.html');
const r=await pg.evaluate(()=>{let e=document.querySelector('.tabp .tw');const o=[];while(e&&e!==document.documentElement){const cs=getComputedStyle(e);o.push(e.tagName+'.'+e.className+' w='+Math.round(e.getBoundingClientRect().width)+' disp='+cs.display+' ov='+cs.overflowX+' minw='+cs.minWidth);e=e.parentElement}return o});
console.log(r.join('\n'));await b.close()})();
