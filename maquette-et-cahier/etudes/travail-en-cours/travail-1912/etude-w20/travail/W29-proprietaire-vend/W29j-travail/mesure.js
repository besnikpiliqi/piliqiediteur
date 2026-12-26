const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch({args:['--lang=fr-FR']});
 const c=await b.newContext({viewport:{width:1280,height:900},locale:'fr-FR',timezoneId:'Europe/Paris'});
 const p=await c.newPage();
 for(const f of process.argv.slice(2)){
  await p.goto('file://'+f);
  await p.waitForTimeout(400);
  const r=await p.evaluate(()=>{
   const o={sw:document.documentElement.scrollWidth,el:[]};
   for(const s of ['main.main','.fi-stack','.lx-page','.cx-tiles','.lx-card','.fi-ta','.fi-ta-ctn','table','.cx-t','.tbl-w','.lx-scroll']){
    const e=document.querySelector(s); if(e){const R=e.getBoundingClientRect();const cs=getComputedStyle(e);o.el.push([s,e.className,Math.round(R.width),e.scrollWidth,cs.overflowX,cs.minWidth,cs.tableLayout]);}
   }
   const t=document.querySelector('table');
   if(t){o.par=[];let e=t;while(e&&e!==document.body){const cs=getComputedStyle(e);o.par.push([e.tagName,e.className,Math.round(e.getBoundingClientRect().width),cs.overflowX,cs.display,cs.gridTemplateColumns.slice(0,40),cs.minWidth]);e=e.parentElement}
    o.th=[...t.querySelectorAll('thead th')].map(h=>[h.textContent.trim().slice(0,14),Math.round(h.getBoundingClientRect().width),h.className]);}
   return o;
  });
  console.log(f.split('/').pop(),JSON.stringify(r));
 }
 await b.close();
})();
