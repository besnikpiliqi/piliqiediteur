const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const f of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1280,height:900}});await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
const d=await p.evaluate(()=>{const t=[...document.querySelectorAll('table.apercu__table')].find(t=>t.closest('section').querySelector('h2').textContent.startsWith('Versements'));const g=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return [e.tagName,s.display,Math.round(r.x),Math.round(r.width),s.position]};return [g(t),g(t.tHead),g(t.tHead.rows[0]),g(t.tHead.rows[0].cells[0]),g(t.tBodies[0]),g(t.tBodies[0].rows[0]),g(t.tBodies[0].rows[0].cells[0]),g(t.tBodies[0].rows[0].cells[1])]});
console.log(path.basename(f),JSON.stringify(d));await p.close()}
await b.close()})();
