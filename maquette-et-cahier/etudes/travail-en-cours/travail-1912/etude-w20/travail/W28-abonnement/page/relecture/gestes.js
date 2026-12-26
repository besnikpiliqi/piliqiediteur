const { chromium } = require('playwright');
const fs=require('fs'), path=require('path');
const URL = 'file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html';
const SITE='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/site-public/';
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
  const erreurs=[], req=[]; const out=[];
  p.on('pageerror',e=>erreurs.push(e.message)); p.on('console',m=>{ if(['error','warning'].includes(m.type())) erreurs.push(m.type()+': '+m.text()); });
  p.on('request',r=>{ if(!r.url().startsWith('file:')&&!r.url().startsWith('data:')) req.push(r.url()); });
  await p.goto(URL);
  const tot=async(id)=>p.evaluate(i=>document.querySelector('#'+i+' [data-total]').textContent,id);
  const pressed=async()=>p.evaluate(()=>[...document.querySelectorAll('[data-exemple]')].map(b=>b.dataset.exemple+'='+b.getAttribute('aria-pressed')).join(' '));
  out.push('Départ : '+await tot('cab-recap')+' ; '+await pressed());
  for(const e of ['moyen','grand','petit']){ await p.click(`[data-exemple="${e}"]`); out.push(`Exemple ${e} : ${await tot('cab-recap')} ; ${await pressed()}`); }
  await p.click('#cab-annee'); out.push('À l\'année (petit) : '+await tot('cab-recap')+' ; '+await pressed());
  await p.click('[data-exemple="moyen"]'); out.push('Exemple moyen après « à l\'année » : '+await tot('cab-recap')+' ; mois coché='+await p.isChecked('#cab-mois'));
  await p.click('#cab-annee'); out.push('Moyen à l\'année : '+await tot('cab-recap')+' / '+await p.evaluate(()=>document.querySelector('#cab-recap [data-sous]').textContent));
  await p.click('#cab-mois'); out.push('Moyen chaque mois : '+await tot('cab-recap'));
  // boutons - et + et bornes
  await p.click('[data-exemple="petit"]');
  for(let i=0;i<3;i++) await p.click('[data-cible="cab-membres"][data-pas="-1"]');
  out.push('Membres après 3 × − depuis 1 : '+await p.inputValue('#cab-membres'));
  for(let i=0;i<4;i++) await p.click('[data-cible="cab-membres"][data-pas="1"]');
  out.push('Membres après 4 × + : '+await p.inputValue('#cab-membres')+' → '+await tot('cab-recap'));
  await p.click('[data-cible="cab-bureaux"][data-pas="-1"]'); out.push('Bureaux − depuis 1 : '+await p.inputValue('#cab-bureaux'));
  await p.click('[data-cible="cab-bureaux"][data-pas="1"]'); out.push('Bureaux + : '+await p.inputValue('#cab-bureaux')+' → '+await tot('cab-recap'));
  await p.click('[data-cible="cab-factures"][data-pas="10"]'); out.push('Factures + depuis 15 : '+await p.inputValue('#cab-factures'));
  for(let i=0;i<4;i++) await p.click('[data-cible="cab-factures"][data-pas="-10"]'); out.push('Factures 4 × − : '+await p.inputValue('#cab-factures'));
  await p.click('[data-cible="cab-place"][data-pas="5"]'); out.push('Place + depuis 5 : '+await p.inputValue('#cab-place'));
  for(let i=0;i<4;i++) await p.click('[data-cible="cab-place"][data-pas="-5"]'); out.push('Place 4 × − : '+await p.inputValue('#cab-place'));
  out.push('aria-disabled du − membres à 0 : '+await p.getAttribute('[data-cible="cab-membres"][data-pas="-1"]','aria-disabled')+' ; disabled='+await p.evaluate(()=>document.querySelector('[data-cible="cab-membres"][data-pas="-1"]').disabled));
  // saisies bizarres
  for(const [id,v] of [['cab-membres',''],['cab-membres','-3'],['cab-membres','3.7'],['cab-membres','1e3'],['cab-place','-1'],['cab-place','20,5'],['cab-factures','100001'],['cab-bureaux','0']]){
    await p.fill('#'+id,v).catch(e=>out.push('fill refusé '+id+' '+v));
    await p.dispatchEvent('#'+id,'change');
    out.push(`Saisie ${id}=« ${v} » → champ ${await p.inputValue('#'+id)} ; total ${await tot('cab-recap')}`);
  }
  // simulateur client : étab et comptes bornes
  await p.click('[data-cible="cli-etab"][data-pas="-1"]'); out.push('Client étab − depuis 1 : '+await p.inputValue('#cli-etab'));
  await p.click('[data-cible="cli-comptes"][data-pas="-1"]'); out.push('Client comptes − depuis 1 : '+await p.inputValue('#cli-comptes'));
  await p.click('[data-cible="cli-factures"][data-pas="10"]'); out.push('Client factures + depuis 20 : '+await p.inputValue('#cli-factures')+' → '+await tot('cli-recap'));
  // accordéons
  const nd=await p.$$eval('details',d=>d.length); let okd=0;
  const ds=await p.$$('main details, section details, details:not(.menu-tel)');
  for(const d of ds){ const s=await d.$('summary'); if(!s) continue; const vis=await s.isVisible(); if(!vis) continue; await s.click(); const o1=await d.evaluate(x=>x.open); await s.click(); const o2=await d.evaluate(x=>x.open); if(o1&&!o2) okd++; else out.push('Accordéon KO : '+await s.innerText()); }
  out.push(`Accordéons : ${okd} s'ouvrent et se ferment (sur ${nd} details)`);
  // lien « Calculer mon prix »
  await p.click('a[href="#simulateur"]'); out.push('Ancre #simulateur : '+await p.evaluate(()=>{const s=document.getElementById('simulateur'); return s? Math.round(s.getBoundingClientRect().top):'absent'}));
  // liens : cibles présentes dans site-public
  const hrefs=await p.$$eval('a[href]',as=>as.map(a=>a.getAttribute('href')));
  const morts=[]; for(const h of new Set(hrefs)){ if(h.startsWith('#')){ continue; } const f=h.split('#')[0].split('?')[0]; const abs=path.resolve(SITE,f); if(!fs.existsSync(abs)) morts.push(h); }
  out.push('Liens morts depuis site-public : '+JSON.stringify(morts));
  // lien devis
  await p.fill('#cab-factures','600'); await p.dispatchEvent('#cab-factures','change');
  out.push('Lien devis : '+await p.getAttribute('#cab-recap a.btn','href'));
  out.push('Erreurs : '+JSON.stringify(erreurs)); out.push('Requêtes hors fichier : '+JSON.stringify(req));
  fs.writeFileSync('gestes.txt',out.join('\n')+'\n'); console.log(out.join('\n'));
  await b.close();
})();
