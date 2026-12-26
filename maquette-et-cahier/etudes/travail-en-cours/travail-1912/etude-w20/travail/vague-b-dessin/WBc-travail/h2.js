const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:900}});
await p.goto('file://'+process.argv[2]);
console.log(await p.evaluate(()=>{const t=document.querySelector('.p24-papier table.com');const r=t.rows[1];return [t.getBoundingClientRect().height, r.getBoundingClientRect().height, r.getBoundingClientRect().width, [...r.cells].map(c=>{const x=c.getBoundingClientRect();const s=getComputedStyle(c);return [c.textContent.slice(0,15),Math.round(x.left),Math.round(x.top),Math.round(x.width),Math.round(x.height),s.display].join(' ')})].join('\n')}));
await p.screenshot({path:'s.png',clip:{x:0,y:1300,width:390,height:700}});
await b.close()})();
