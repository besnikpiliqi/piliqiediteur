const { chromium } = require('playwright');
const fs = require('fs');
const URL = 'file:///tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html';
// Attendu indépendant, d'après abonnements-formules.md l. 33, 48 et la proposition (cabinet)
function vraiMinFactures(n){ // centimes, mois
  if (n>500) return null; const au=Math.max(0,n-20); if(!au) return 0;
  let best=au*30; for(let o=30;o<=480;o+=10){ const c=o*20+Math.max(0,au-o)*30; if(c<best) best=c; } return best; }
function attenduCab(m,b,n,g,annee){
  if(n>500) return {devis:true};
  const membres=Math.max(0,m-3)*500, bureaux=(b-1)*2000, place=Math.ceil(Math.max(0,g-20)/100)*500;
  // factures : option ou sans, choix du moins cher par option arrondie (comme la page) puis vrai minimum (avec mélange)
  const au=Math.max(0,n-20);
  let opt=0, sans=0;
  if(au){ const o=Math.min(480,Math.max(30,Math.ceil(au/10)*10)); const avec=o*20; const s=au*30;
    const av= annee? Math.round(avec*0.85): avec; if(av<=s){opt=avec;} else {sans=s;} }
  const rem=membres+bureaux+place+opt; const paye=(annee?Math.round(rem*0.85):rem)+sans;
  // vrai minimum, à l'année : option remisée + dépassement sans remise
  let vm=null; if(au){ vm=au*30; for(let o=30;o<=480;o+=10){ const c=(annee?Math.round(o*20*0.85):o*20)+Math.max(0,au-o)*30; if(c<vm) vm=c; } } else vm=0;
  const vraiTotal=(annee?Math.round((membres+bureaux+place)*0.85):(membres+bureaux+place))+vm;
  return {paye, vraiTotal};
}
function eurNum(t){ if(!t) return null; const m=t.replace(/\u202f/g,'').match(/(\d+),(\d\d)/); return m? parseInt(m[1])*100+parseInt(m[2]) : null; }
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:900}});
  const erreurs=[], req=[];
  p.on('pageerror',e=>erreurs.push('pageerror '+e.message)); p.on('console',m=>{ if(m.type()==='error'||m.type()==='warning') erreurs.push('console '+m.type()+' '+m.text()); });
  p.on('request',r=>{ if(!r.url().startsWith('file:')&&!r.url().startsWith('data:')) req.push(r.url()); });
  await p.goto(URL);
  async function setv(id,v){ await p.fill('#'+id, String(v)); await p.dispatchEvent('#'+id,'change'); }
  async function cab(m,bu,n,g,annee){
    await setv('cab-membres',m); await setv('cab-bureaux',bu); await setv('cab-factures',n); await setv('cab-place',g);
    await p.check(annee?'#cab-annee':'#cab-mois');
    return await p.evaluate(()=>{ const r=document.getElementById('cab-recap'); return {total:r.querySelector('[data-total]').textContent, sous:(r.querySelector('[data-sous]')||{}).textContent||'', lignes:[...r.querySelectorAll('[data-ligne]')].map(d=>d.getAttribute('data-ligne')+': '+d.innerText.replace(/\s+/g,' ')), devis: !!r.querySelector('a.btn')} });
  }
  const out=[]; let ok=0, ko=0;
  const cas=[
    [3,1,0,0,false],[4,1,0,0,false],[1,1,15,5,false],[1,2,15,5,false],[1,1,20,5,false],[1,1,21,5,false],[1,1,29,5,false],[1,1,30,5,false],
    [1,1,40,5,false],[1,1,45,5,false],[1,1,49,5,false],[1,1,50,5,false],[1,1,51,5,false],[1,1,55,5,false],[1,1,56,5,false],[1,1,57,5,false],[1,1,499,5,false],[1,1,500,5,false],[1,1,501,5,false],
    [1,1,15,20,false],[1,1,15,20.1,false],[1,1,15,120,false],[1,1,15,120.1,false],
    [4,1,50,30,true],[1,1,25,5,true],[1,1,40,5,true],[1,1,51,5,true],[12,2,210,150,true],[1,1,15,5,true],[3,1,20,20,true],[4,1,20,20,true],
    [12,2,210,150,false],[1,1,15,25,false],[4,1,50,150,false],[12,2,210,750,false],[1,1,501,5,true]
  ];
  for(const c of cas){
    const r=await cab(...c); const att=attenduCab(...c);
    let lu = r.total.includes('Rien')?0:eurNum(r.total);
    let verdict;
    if(att.devis){ verdict = r.total.includes('Sur devis') && r.devis ? 'OK':'KO'; }
    else verdict = (lu===att.paye)?'OK':'KO';
    if(verdict==='OK') ok++; else ko++;
    const ecart = (!att.devis && att.vraiTotal!==att.paye)? ` | ÉCART au vrai minimum : ${(att.vraiTotal/100).toFixed(2)} €` : '';
    out.push(`${verdict} membres=${c[0]} bureaux=${c[1]} factures=${c[2]} Go=${c[3]} ${c[4]?'année':'mois'} → page « ${r.total} » ${r.sous?'('+r.sous+')':''} ; attendu ${att.devis?'devis':(att.paye/100).toFixed(2)+' €'}${ecart}\n     ${r.lignes.join(' | ')}`);
  }
  fs.writeFileSync('simu-cabinet.txt', out.join('\n')+`\n\nOK ${ok} KO ${ko}\nErreurs: ${JSON.stringify(erreurs)}\nRequêtes: ${JSON.stringify(req)}\n`);
  console.log(out.join('\n')); console.log('OK',ok,'KO',ko,'erreurs',erreurs,'req',req);
  await b.close();
})();
