const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:900}});const out={};
for(const f of process.argv.slice(2)){const p=await c.newPage();await p.goto('file://'+f);
out[f]=await p.evaluate(()=>({h:document.documentElement.scrollHeight,main:document.querySelector('main.main').getBoundingClientRect().height}));await p.close()}
console.log(JSON.stringify(out));await b.close()})();
