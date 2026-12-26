const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1280,height:900}});await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
const d=await p.evaluate(()=>[...document.querySelectorAll('table.apercu__table')].map(t=>{const r=t.getBoundingClientRect(),c=t.closest('section');return {titre:(c&&c.querySelector('h2,h3')||{}).textContent,right:Math.round(r.right),w:Math.round(r.width),parent:t.parentElement.clientWidth,dans:!!t.closest('.fenetre'),vis:getComputedStyle(t).visibility}}));
console.log(path.basename(f),JSON.stringify(d));await p.close()}
await b.close()})();
