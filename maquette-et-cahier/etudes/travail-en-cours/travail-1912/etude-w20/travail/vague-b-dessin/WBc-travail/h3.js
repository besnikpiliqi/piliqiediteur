const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);
console.log(f.split('/').pop(),await p.evaluate(()=>{const w=s=>{const e=document.querySelector(s);return e?Math.round(e.getBoundingClientRect().width):0};const t=document.querySelector('.p24-papier table.com');return ['doc '+document.documentElement.scrollHeight,'fen '+w('.fenetre'),'pap '+w('.p24-papier'),'tab '+w('.p24-papier table.com'),'row '+(t?Math.round(t.rows[1].getBoundingClientRect().height):0),'sw '+document.documentElement.scrollWidth]}))}
await b.close()})();
