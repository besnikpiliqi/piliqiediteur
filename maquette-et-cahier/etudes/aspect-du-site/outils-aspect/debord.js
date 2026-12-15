const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{const [f,w,t]=process.argv.slice(2);const b=await chromium.launch();const p=await (await b.newContext({viewport:{width:+w,height:800}})).newPage();
await p.goto('file://'+f);if(t)await p.addStyleTag({content:'html{font-size:200% !important}'});
const r=await p.evaluate(()=>{const W=document.documentElement.clientWidth;const o=[];for(const e of document.body.querySelectorAll('*')){if(e.closest('.annotation,.defil,.vue-ec.large'))continue;const b=e.getBoundingClientRect();if(b.right>W+1&&b.width>0)o.push((e.parentElement&&e.parentElement.className)+' > '+e.tagName+'.'+String(e.className.baseVal??e.className).slice(0,30)+' '+Math.round(b.right)+' '+(e.textContent||'').trim().slice(0,30))}return o.slice(0,12)});
console.log(r.join('\n'));await b.close()})();
