// Passe C : couleur calculée d'une bordure utile (bordure basse, anneau en box-shadow) et fond calculé de l'élément, en sombre
// (préférence du système), à 1 280 et 390 px ; lecture seule, aucun réseau.
// usage : NODE_PATH=$(npm root -g) node bordures.js <fichier JSON [[page.html, sélecteur]…]>
const {chromium}=require('playwright');
const fs=require('fs');
const demandes=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch();
 for(const w of [1280,390]){
  const ctx=await b.newContext({viewport:{width:w,height:900},colorScheme:'dark'});
  await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort());
  for(const [f,sel] of demandes){const p=await ctx.newPage();await p.goto('file://'+f);
   const out=await p.evaluate(sel=>[...document.querySelectorAll(sel)].filter(e=>!e.closest('aside.annotation')).map(e=>{const c=getComputedStyle(e);
     let par=e.parentElement,fond='rgba(0, 0, 0, 0)';while(par){const bg=getComputedStyle(par).backgroundColor;if(bg!=='rgba(0, 0, 0, 0)'){fond=bg;break;}par=par.parentElement;}
     return {bordure_basse:c.borderBottomColor,largeur_basse:c.borderBottomWidth,anneau:c.boxShadow,fond:c.backgroundColor,fond_autour:fond,texte:(e.textContent||'').trim().slice(0,30)};}),sel);
   console.log(JSON.stringify({page:f,sel,largeur:w,el:out}));await p.close();}
  await ctx.close();}
 await b.close();})();
