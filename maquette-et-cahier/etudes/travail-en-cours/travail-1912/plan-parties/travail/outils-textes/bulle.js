const {chromium}=require('playwright');
const E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const L=[['mois','images-module-05/N5.9-carte-achats-a-verifier.html'],['trim','images-module-1d/images-module-03-E3.5-menu-de-la-societe-version-des-regles.html'],['micro','images-module-11/N11.11-page-tableau-bord-societe-micro-entrepreneur-sar.html'],['credit','images-module-11/F11.5-valeur-negative-des-graphiques.html']];
(async()=>{const b=await chromium.launch({env:{...process.env,LANGUAGE:'fr_FR',LANG:'fr_FR.UTF-8'}});
await Promise.all([[1280,'light'],[1280,'dark'],[1024,'light'],[390,'light'],[390,'dark']].map(async([w,th])=>{
 const c=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:w<500?2:1.5,colorScheme:th,locale:'fr-FR'});
 for(const [n,p] of L){const g=await c.newPage();await g.goto('file://'+E+p);await g.evaluate(t=>{document.documentElement.dataset.theme=t},th);
  const k=g.locator('[data-chiffre="tva"]').first();await k.scrollIntoViewIfNeeded();
  await k.locator('summary').click();const x=await k.locator('.bulle-i__texte').boundingBox(),s=await k.boundingBox();
  const d=await g.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  console.log(n,w,th,'bulle',Math.round(x.x),Math.round(x.x+x.width),'haut',Math.round(x.height),'carte',Math.round(s.x),Math.round(s.x+s.width),Math.round(s.height),'débord',d);
  await k.evaluate(e=>scrollBy(0,e.getBoundingClientRect().top-200));const y=100;await g.screenshot({path:`/dev/shm/ed/vue/${n}-${w}-${th}.png`,clip:{x:0,y,width:w,height:w<500?600:480}});await g.close();}
 await c.close();}));await b.close();})();
