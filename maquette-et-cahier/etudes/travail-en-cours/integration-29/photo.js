const {chromium}=require('playwright');const fs=require('fs');const E=process.argv[2],O=process.argv[3];
(async()=>{const b=await chromium.launch();const L=fs.readdirSync(E).filter(f=>f.endsWith('.html'));
await Promise.all([0,1,2].map(async k=>{for(let n=k;n<L.length;n+=3){const f=L[n];const p=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:2});await p.goto('file://'+E+'/'+f);await p.waitForTimeout(500);
const r=await p.evaluate(()=>{const w=document.querySelector('.fenetre');const x=w&&w.getBoundingClientRect();return {w:x?[x.top,x.bottom]:null,h:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth}});
let H=900;if(r.w&&r.w[1]>880){H=Math.ceil(r.w[1]-r.w[0])+120;await p.setViewportSize({width:1280,height:H});await p.waitForTimeout(200)}
await p.screenshot({path:O+'/'+f.replace('.html','.png'),fullPage:!r.w});console.log(f,JSON.stringify(r),H)}}));await b.close()})()
