const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:900}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);
console.log(f.split('/').slice(-2).join('/'),await p.evaluate(()=>{const out=[];for(const e of document.querySelectorAll('.p24-tab .pastille, .fenetre__pied .bouton')){const r=e.getBoundingClientRect();const t=(e.closest('td')||e.closest('.fenetre')).getBoundingClientRect();if(r.right>t.right+1||r.left<t.left-1)out.push([e.textContent,Math.round(r.right),Math.round(t.right)].join(' '))}return out}))}
await b.close()})();
