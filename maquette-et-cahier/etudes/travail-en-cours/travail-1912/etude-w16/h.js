const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:900}});const p=await c.newPage();
await p.goto('file://'+process.argv[2]);
console.log(JSON.stringify(await p.evaluate(()=>{const o=[];for(const e of document.body.children){const r=e.getBoundingClientRect();o.push([e.tagName,e.className,Math.round(r.height)])}
const m=document.querySelector('main.main');return {h:document.documentElement.scrollHeight,body:o,main:m&&m.getBoundingClientRect().height, mainCs:m&&getComputedStyle(m).maxHeight}})));await b.close()})();
