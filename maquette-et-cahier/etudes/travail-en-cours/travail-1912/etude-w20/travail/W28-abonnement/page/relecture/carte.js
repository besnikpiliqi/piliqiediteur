const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
  const err=[]; p.on('pageerror',e=>err.push(e.message));
  await p.goto('file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/carte/proposition-stock/abonnements-a-la-carte-v9-stockage.html');
  const out=[];
  // cocher « Votre comptable » et l'option factures
  await p.evaluate(()=>{ const c=document.querySelector('.options [data-fonction="comptable"]')||document.querySelector('[data-fonction="comptable"]'); if(!c.checked){c.click();} });
  await p.evaluate(()=>{ const o=document.querySelector('[data-option="fact"]'); if(!o.checked){o.click();} });
  for(const n of [30,40,50,500,510]){
    await p.fill('#c-fact',String(n)); await p.dispatchEvent('#c-fact','input');
    const r=await p.evaluate(()=>{const r=document.getElementById('c-recap'); return r.innerText.replace(/\s+/g,' ');});
    out.push(`carte, Votre comptable + ${n} factures en tout : ${r}`);
  }
  // même cas dans SP17, volet client
  const q=await b.newPage(); await q.goto('file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html');
  for(const n of [30,40,50,500]){ await q.fill('#cli-factures',String(n)); await q.dispatchEvent('#cli-factures','change');
    out.push(`SP17 client, ${n} factures : `+await q.evaluate(()=>document.getElementById('cli-recap').innerText.replace(/\s+/g,' '))); }
  out.push('erreurs '+JSON.stringify(err));
  fs.writeFileSync('carte-comparaison.txt',out.join('\n')+'\n'); console.log(out.join('\n'));
  await b.close();
})();
