const { chromium } = require('playwright');
const OUT='file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/';
(async()=>{
 const b=await chromium.launch();
 for(const [n,w] of [['E23.1-fiche-facture-paiement-en-attente',1280],['N23.3-page-publique-a-payer',390],['N23.8-compte-de-la-societe-branche',390]]){
  const ctx=await b.newContext({viewport:{width:w,height:700},deviceScaleFactor:1});
  const p=await ctx.newPage();
  await p.goto(OUT+n+'.html');
  const r=await p.evaluate(()=>{const e=document.getElementById('essai-pied');const r=e.getBoundingClientRect();return {y:r.top+scrollY,h:r.height,x:r.left,w:r.width,sw:document.documentElement.scrollWidth,fixed:getComputedStyle(document.querySelector('.essai-retour')).position}});
  console.log(n,w,JSON.stringify(r));
  await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));
  await p.screenshot({path:`vues/pied-${n}-${w}.png`});
  await ctx.close();
 }
 await b.close();
})();
