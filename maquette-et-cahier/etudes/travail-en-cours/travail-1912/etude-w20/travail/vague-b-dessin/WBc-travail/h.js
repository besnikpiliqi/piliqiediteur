const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:900}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);
const r=await p.evaluate(()=>{const o=[];o.push('doc '+document.documentElement.scrollHeight);
for(const s of ['body','aside.annotation','main','.voile','.fenetre','.fenetre__corps','header','.coque','.page','nav']){const e=document.querySelector(s);if(e){const r=e.getBoundingClientRect();o.push(s+' '+Math.round(r.top)+'+'+Math.round(r.height)+' '+getComputedStyle(e).position+' cls='+e.className)}}
return o.join(' | ')});console.log(f.split('/').pop(),r)}
await b.close()})();
