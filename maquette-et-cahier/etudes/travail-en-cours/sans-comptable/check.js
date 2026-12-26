const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const R=process.cwd()+'/sans-comptable/';
for(const n of fs.readdirSync(R).filter(f=>f.endsWith('.html')))for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});await p.goto('file://'+R+n);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const out=[];for(const e of document.querySelectorAll('main *, .voile *')){const s=getComputedStyle(e),b=e.getBoundingClientRect();if(!b.width||s.visibility=='hidden')continue;
if(e.scrollWidth>e.clientWidth+1&&s.display!='inline'&&!['INPUT','SELECT'].includes(e.tagName))out.push(e.tagName+'.'+e.className+' '+e.scrollWidth+'>'+e.clientWidth);
if(b.right>innerWidth+1)out.push('dépasse '+e.tagName+'.'+e.className)}
const v=document.querySelector('.fenetre__corps');return {page:document.documentElement.scrollWidth,out:out.slice(0,6),corps:v?[v.scrollHeight,v.clientHeight]:null}});
console.log(n.replace('images-module-11-',''),w,JSON.stringify(r));await p.close()}await b.close()})()
