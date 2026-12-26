const { chromium } = require('playwright');
const fs=require('fs');
const URL = 'file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html';
(async()=>{
  const b=await chromium.launch(); const out=[];
  for(const scheme of ['light','dark']) for(const w of [320,390,1280]){
    const ctx=await b.newContext({viewport:{width:w,height:900},colorScheme:scheme}); const p=await ctx.newPage();
    await p.goto(URL);
    const r=await p.evaluate(()=>{
      const W=document.documentElement.clientWidth; const sw=document.documentElement.scrollWidth;
      const deb=[]; document.querySelectorAll('body *').forEach(e=>{ const cs=getComputedStyle(e); if(cs.display==='none'||cs.visibility==='hidden') return; const rc=e.getBoundingClientRect(); if(rc.width===0) return; if(rc.right>W+0.5||rc.left<-0.5){ if(!e.closest('.sr')&&!e.closest('[class*="sr"]')) deb.push(e.tagName+'.'+(e.className||'')+' '+Math.round(rc.left)+'→'+Math.round(rc.right)); } });
      // texte coupé : éléments avec overflow hidden et scrollWidth > clientWidth
      const coupe=[]; document.querySelectorAll('body *').forEach(e=>{ const cs=getComputedStyle(e); if(cs.display==='none') return; if((cs.overflowX==='hidden'||cs.textOverflow==='ellipsis') && e.scrollWidth>e.clientWidth+1 && e.innerText && e.innerText.trim()) coupe.push(e.tagName+'.'+e.className+' «'+e.innerText.slice(0,40)+'»'); });
      return {W,sw,deb:deb.slice(0,15),coupe:coupe.slice(0,15), bg:getComputedStyle(document.body).backgroundColor, color:getComputedStyle(document.body).color, font:getComputedStyle(document.body).fontFamily};
    });
    out.push(`${scheme} ${w}px : scrollWidth ${r.sw} / ${r.W} ; débordent ${JSON.stringify(r.deb)} ; coupés ${JSON.stringify(r.coupe)} ; fond ${r.bg} texte ${r.color} police ${r.font}`);
    if(w!==320){ await p.screenshot({path:`R-${scheme==='light'?'clair':'sombre'}-${w}.png`,fullPage:true}); }
    await ctx.close();
  }
  fs.writeFileSync('captures.txt',out.join('\n')+'\n'); console.log(out.join('\n'));
  await b.close();
})();
