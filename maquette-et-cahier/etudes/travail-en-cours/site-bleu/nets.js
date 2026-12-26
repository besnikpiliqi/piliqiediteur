// Captures nettes des écrans de l'accueil. node nets.js EN-COURS SORTIE
const {chromium}=require('playwright');(async()=>{const [ec,o]=process.argv.slice(2);const b=await chromium.launch({args:['--lang=fr-FR'],env:{...process.env,LANGUAGE:'fr_FR',LANG:'fr_FR.UTF-8'}});
const L=[['tableau','images-module-11/E11.1-tableau-de-bord-d-un-etablissement.html',1440,900,0],['telephone','images-module-11/E11.1-tableau-de-bord-d-un-etablissement.html',390,844,0],
['factures','images-module-06/E6.2-factures-puces-transforme-et-cheque-impaye.html',1240,790,0],['caisse','images-module-06/E6.1-caisse-titres-restaurant.html',1240,790,'Produits et services'],
['recue','images-module-09/N9.4-facture-recue-importee.html',1240,790,0],['documents','images-module-11/E11.3-telecharger-les-documents-montreuil.html',1240,790,0],['produits','images-module-12/F12.9-liste-des-produits.html',1240,790,0]];
await Promise.all(['light','dark'].map(async m=>{const c=await b.newContext({deviceScaleFactor:2,locale:'fr-FR',colorScheme:m});for(const [n,f,w,h,t] of L){const p=await c.newPage();await p.setViewportSize({width:w,height:h});await p.goto('file://'+ec+'/'+f);await p.waitForTimeout(400);
if(m=='dark')await p.evaluate(()=>document.documentElement.classList.add('dark'));
if(t)await p.evaluate(t=>{const e=[...document.querySelectorAll('h2,h3,header,div')].filter(x=>x.textContent.trim()==t).pop();if(e)window.scrollTo(0,e.getBoundingClientRect().top+scrollY-96)},t);
await p.waitForTimeout(200);await p.screenshot({path:`${o}/${n}-${m=='light'?'clair':'sombre'}.png`});await p.close()}await c.close()}));await b.close()})()
