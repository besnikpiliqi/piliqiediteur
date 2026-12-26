const {chromium}=require('playwright');
const B='/tmp/claude-0/s/776445562285/scratchpad/';
const pages=['N23.1-compte-branche','E23.1-fiche-facture-paiement-en-attente','N23.3-page-publique-a-payer'];
(async()=>{const br=await chromium.launch();
for(const w of [390,1280]){const ctx=await br.newContext({viewport:{width:w,height:900},deviceScaleFactor:1});const pg=await ctx.newPage();
 for(const n of pages){
  const orig=B+'maquette-f6f8/maquette-et-cahier/en-cours/images-module-23/'+n+'.html';
  const e1=[];pg.on('pageerror',e=>e1.push(String(e)));
  await pg.goto('file://'+orig);await pg.screenshot({path:B+'maquette-cliquable/partie-23-moyen-outils/o-'+n+'-'+w+'.png',fullPage:true});
  const h1=await pg.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight]);
  await pg.goto('file://'+B+'maquette-cliquable/partie-23-moyen/'+n+'.html');await pg.screenshot({path:B+'maquette-cliquable/partie-23-moyen-outils/c-'+n+'-'+w+'.png',fullPage:true});
  const h2=await pg.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight,document.querySelectorAll('a.cl').length,document.querySelectorAll('.cl-hors').length,document.querySelectorAll('.cl-manque').length]);
  console.log(w,n,JSON.stringify(h1),JSON.stringify(h2),e1.join('|'));
 }}
// clic réel
const ctx=await br.newContext({viewport:{width:1280,height:900}});const pg=await ctx.newPage();
await pg.goto('file://'+B+'maquette-cliquable/partie-23-moyen/N23.3-page-publique-a-payer.html');
await pg.getByRole('button',{name:'Refuser',exact:true}).click();console.log('après Refuser :',pg.url().split('/').pop());
await pg.getByRole('link',{name:'Payer 177,06'}).first().click();console.log('après Payer :',pg.url().split('/').pop());
await pg.getByRole('link',{name:'Payer 177,06'}).first().click();console.log('après Payer 2 :',pg.url().split('/').pop());
await pg.goto('file://'+B+'maquette-cliquable/partie-23-moyen/E23.1-fiche-facture-paiement-en-attente.html');
await pg.getByRole('button',{name:'Nouveau lien'}).click();console.log('après Nouveau lien :',pg.url().split('/').pop());
await br.close();})();
