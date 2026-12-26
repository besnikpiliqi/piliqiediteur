const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1280,height:900}});await p.goto('file://'+path.resolve(process.argv[2]));
const d=await p.evaluate(()=>{const t=document.querySelector('table.p23-remb');return [...t.rows].slice(0,2).map(r=>[...r.cells].map(c=>{const s=getComputedStyle(c);return [c.textContent.trim().slice(0,30),Math.round(c.getBoundingClientRect().width),s.whiteSpace,s.paddingLeft,s.paddingRight,[...c.querySelectorAll('*')].map(x=>x.className+':'+Math.round(x.getBoundingClientRect().width)+':'+getComputedStyle(x).whiteSpace+':'+getComputedStyle(x).minWidth).slice(0,3)]}))});
console.log(JSON.stringify(d));await b.close()})();
