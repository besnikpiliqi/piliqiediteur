const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch();
  for (const url of ['file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public/SP8-abonnements.html','file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html']){
  for(const w of [390]){ const p=await b.newPage({viewport:{width:w,height:900}}); await p.goto(url);
    const r=await p.evaluate(()=>{ const W=document.documentElement.clientWidth; const o=[]; document.querySelectorAll('a.btn.btn-sec').forEach(e=>{const rc=e.getBoundingClientRect(); const cs=getComputedStyle(e); o.push(e.textContent.trim()+' '+Math.round(rc.left)+'→'+Math.round(rc.right)+' vis='+cs.visibility+' disp='+cs.display+' parent='+e.parentElement.className+' pdisp='+getComputedStyle(e.parentElement).display);}); return o;});
    console.log(url.split('/').pop(), w, r); await p.close(); }
  }
  await b.close();
})();
