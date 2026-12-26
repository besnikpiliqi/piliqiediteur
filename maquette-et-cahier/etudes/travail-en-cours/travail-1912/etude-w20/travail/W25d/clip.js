const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file://'+process.argv[2]); 
const r=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return !e.closest('[inert],svg,.sr')&&(e.scrollWidth>e.clientWidth+1)&&(cs.overflowX==='hidden'||cs.textOverflow==='ellipsis')&&e.clientWidth>0}).map(e=>e.outerHTML.slice(0,300)+' || parent: '+e.parentElement.className));
console.log(r.join('\n')); await b.close();})();
