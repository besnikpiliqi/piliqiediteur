const { chromium } = require('playwright');
const fs=require('fs');
const URL = 'file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html';
const PRIX={tva:800,charges:800,graph:500,treso:500,stock:500,signature:800,compta:1500,comptable:1500,stripe:2000};
function att(fs_,etab,comptes,n){ // d'après le JS de la carte v9
  const s=new Set(fs_); s.add('comptable'); if(s.has('tva')||s.has('compta')) s.add('charges');
  let somme=1300; for(const f of s) somme+=PRIX[f]; const base=Math.min(somme,7900);
  if(n>500) return {devis:true};
  const au=Math.max(0,n-20); let fact=0; if(au){const o=Math.min(480,Math.max(30,Math.ceil(au/10)*10)); fact=Math.min(o*20,au*30);} 
  const extras=(etab-1)*2000+(comptes-1)*500+fact; return {total:base+extras, offert:extras, somme};
}
function eurNum(t){ const m=(t||'').replace(/\u202f/g,'').match(/(\d+),(\d\d)/); return m? parseInt(m[1])*100+parseInt(m[2]) : null; }
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
  const erreurs=[], req=[];
  p.on('pageerror',e=>erreurs.push(e.message)); p.on('console',m=>{ if(['error','warning'].includes(m.type())) erreurs.push(m.text()); });
  p.on('request',r=>{ if(!r.url().startsWith('file:')&&!r.url().startsWith('data:')) req.push(r.url()); });
  await p.goto(URL);
  const toutes=['tva','charges','graph','treso','stock','signature','compta','comptable','stripe'];
  async function regler(fs_,etab,comptes,n){
    for(const f of toutes){ if(f==='comptable') continue; const el=await p.$('#f-'+f); const c=await el.isChecked(); if(c && f!=='charges') await el.click({force:true}); }
    // charges : décocher si voulue
    if(await p.isChecked('#f-charges')) await p.click('#f-charges',{force:true});
    for(const f of fs_){ if(f==='comptable') continue; if(!(await p.isChecked('#f-'+f))) await p.click('#f-'+f,{force:true}); }
    for(const [id,v] of [['cli-etab',etab],['cli-comptes',comptes],['cli-factures',n]]){ await p.fill('#'+id,String(v)); await p.dispatchEvent('#'+id,'change'); }
    return await p.evaluate(()=>{const r=document.getElementById('cli-recap'); return {total:r.querySelector('[data-total]').textContent, sous:(r.querySelector('[data-sous]')||{}).textContent||'', offert:(r.querySelector('[data-offert]')||{}).textContent, lignes:[...r.querySelectorAll('[data-ligne]')].map(d=>d.innerText.replace(/\s+/g,' ')), charges:document.getElementById('f-charges').checked, chargesDis:document.getElementById('f-charges').getAttribute('aria-disabled'), comptable:document.getElementById('f-comptable').checked}});
  }
  const cas=[
    [[],1,1,20],[['graph'],1,1,20],[['tva'],1,1,20],[['compta'],1,1,20],[['tva','compta'],1,1,20],
    [['stripe','compta','tva'],1,1,20],[['stripe','compta','tva','graph'],1,1,20],[toutes,1,1,20],
    [toutes,2,3,50],[[],2,1,20],[[],1,2,20],[[],1,1,21],[[],1,1,500],[[],1,1,501],[toutes,1,1,51],[['signature','stock','treso','graph','stripe'],1,1,20]
  ];
  const out=[]; let ok=0,ko=0;
  for(const c of cas){
    const r=await regler(...c); const a=att(...c);
    let v;
    if(a.devis) v=r.total.includes('Sur devis')?'OK':'KO';
    else { const lu=eurNum(r.total); const lo=r.offert.includes('Rien')?0:eurNum(r.offert); v=(lu===a.total&&lo===a.offert)?'OK':'KO'; }
    v==='OK'?ok++:ko++;
    out.push(`${v} fonctions=[${c[0].join(',')}] etab=${c[1]} comptes=${c[2]} factures=${c[3]} → total « ${r.total} » 3 mois « ${r.offert} » ${r.sous} ; attendu ${a.devis?'devis':(a.total/100).toFixed(2)+' / '+(a.offert/100).toFixed(2)} (somme ${a.somme/100}) ; charges=${r.charges} dis=${r.chargesDis} comptable=${r.comptable}\n     ${r.lignes.join(' | ')}`);
  }
  // Charges : cochée à la main, puis TVA, puis TVA retirée : Charges reste
  await regler([],1,1,20); await p.click('#f-charges',{force:true}); await p.click('#f-tva',{force:true}); await p.click('#f-tva',{force:true});
  const g1=await p.evaluate(()=>[document.getElementById('f-charges').checked, document.getElementById('cli-recap').querySelector('[data-total]').textContent]);
  out.push('Charges à la main, puis TVA cochée et décochée : charges='+g1[0]+' total='+g1[1]+' (attendu true, 36,00)');
  // Charges imposée : un clic ne la décoche pas
  await regler(['tva'],1,1,20); await p.click('#f-charges',{force:true});
  const g2=await p.evaluate(()=>[document.getElementById('f-charges').checked, document.getElementById('cli-recap').querySelector('[data-total]').textContent]);
  out.push('Charges imposée par TVA, clic sur Charges : charges='+g2[0]+' total='+g2[1]+' (attendu true, 44,00)');
  // Votre comptable : un clic ne la décoche pas
  await regler([],1,1,20); await p.click('#f-comptable',{force:true});
  const g3=await p.evaluate(()=>[document.getElementById('f-comptable').checked, document.getElementById('cli-recap').querySelector('[data-total]').textContent]);
  out.push('Clic sur Votre comptable : comptable='+g3[0]+' total='+g3[1]+' (attendu true, 28,00)');
  fs.writeFileSync('simu-client.txt', out.join('\n')+`\nOK ${ok} KO ${ko}\nErreurs ${JSON.stringify(erreurs)} Requêtes ${JSON.stringify(req)}\n`);
  console.log(out.join('\n')); console.log('OK',ok,'KO',ko,erreurs,req);
  await b.close();
})();
