const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:900}});const o=[];
for(const f of process.argv.slice(2)){await p.goto('file://'+f);o.push(await p.evaluate(()=>Math.round(document.querySelector('aside.annotation').getBoundingClientRect().height)))}
console.log(o.join(' '));await b.close()})();
