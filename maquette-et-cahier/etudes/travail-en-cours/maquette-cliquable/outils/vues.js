const { chromium } = require('playwright');
const OUT='file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/';
(async()=>{
 const b=await chromium.launch();
 const pages=['index','E23.1-fiche-facture-paiement-en-attente','N23.8-compte-de-la-societe-branche'];
 for(const w of [1280,390]){
  const ctx=await b.newContext({viewport:{width:w,height:800},deviceScaleFactor:1});
  const p=await ctx.newPage();
  for(const n of pages){
    await p.goto(OUT+n+'.html');
    const errs=[];
    p.on('pageerror',e=>errs.push(String(e)));
    await p.screenshot({path:`vues/${n}-${w}.png`,fullPage:false});
    const info=await p.evaluate(()=>({ho:document.documentElement.scrollWidth, w:window.innerWidth, liens:document.querySelectorAll('a[data-essai=lien]').length, hors:document.querySelectorAll('[data-essai=hors]').length, manque:document.querySelectorAll('[data-essai=manque]').length}));
    console.log(w,n,JSON.stringify(info),errs.length?errs:'');
  }
  // test navigation : cliquer "Nouveau lien" sur la fiche
  await p.goto(OUT+'E23.1-fiche-facture-paiement-en-attente.html');
  await p.click('a[data-essai=lien]:has-text("Nouveau lien")');
  console.log(w,'après clic Nouveau lien :',p.url().split('/').pop());
  await p.click('a:has-text("Créer un nouveau lien")');
  console.log(w,'après clic Créer un nouveau lien :',p.url().split('/').pop());
  await p.click('.modal-fige a:has-text("Fermer") >> nth=-1');
  console.log(w,'après clic Fermer :',p.url().split('/').pop());
  await ctx.close();
 }
 // menu hamburger à 390
 const ctx=await b.newContext({viewport:{width:390,height:800}});
 const p=await ctx.newPage();
 await p.goto(OUT+'N23.8-compte-de-la-societe-branche.html');
 await p.click('.ham');
 console.log('ham ouvert :',await p.evaluate(()=>document.getElementById('side').classList.contains('open')));
 await p.screenshot({path:'vues/ham-390.png'});
 await b.close();
})();
