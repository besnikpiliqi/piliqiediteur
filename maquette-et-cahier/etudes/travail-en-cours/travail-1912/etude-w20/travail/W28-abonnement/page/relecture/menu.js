const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch();
  const out=[];
  for (const [nom,url] of [['SP17','file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html'],['SP8','file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public/SP8-abonnements.html']]){
    const p=await b.newPage({viewport:{width:390,height:844}}); const err=[]; p.on('pageerror',e=>err.push(e.message));
    await p.goto(url);
    const s=await p.$('details.menu-tel summary, .menu-tel summary, summary[aria-label*="enu"]');
    if(s){ await s.click(); await p.waitForTimeout(200);
      await p.screenshot({path:`R-menu-tel-${nom}.png`});
      out.push(nom+' menu ouvert : '+await p.evaluate(()=>{const d=document.querySelector('details[open]'); return d? d.innerText.replace(/\s+/g,' ').slice(0,400):'aucun';}));
      out.push(nom+' scrollWidth '+await p.evaluate(()=>document.documentElement.scrollWidth));
    } else out.push(nom+' pas de summary trouvé');
    out.push(nom+' erreurs '+JSON.stringify(err));
    await p.close();
  }
  // tableau des exemples à 1280
  const p=await b.newPage({viewport:{width:1280,height:900}}); await p.goto('file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html');
  const t=await p.$('table:has-text("Total la 1")'); if(t){ await t.screenshot({path:'R-tableau-exemples-1280.png'});
    const rows=await p.$$eval('table:has-text("Total la 1") tr',trs=>trs.map(tr=>[...tr.children].map(c=>{const r=c.getBoundingClientRect(); const cs=getComputedStyle(c); return c.innerText.replace(/\s+/g,' ').slice(0,30)+'@'+Math.round(r.top)+'/'+cs.verticalAlign+'/'+cs.paddingTop;}).join(' | ')));
    out.push(...rows.filter(r=>/1re|5e|Place|Total la/.test(r)));
    const th=await p.$$eval('table:has-text("Total la 1") th sup, table:has-text("Total la 1") td sup',x=>x.length); out.push('sup: '+th);
  }
  console.log(out.join('\n')); await b.close();
})();
