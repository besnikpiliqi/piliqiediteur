// Alertes de contraste du navigateur (fonction CONTRASTE de dessin-26b/outils/cap.js, recopiée par etude-v/scripts/js/contraste.js)
// pour une liste de pages, à 1 280 px, en clair et en sombre ; aucun réseau. usage : node contraste-lot.js liste.json sortie.json
const {chromium}=require('playwright'); const fs=require('fs');
const src=fs.readFileSync(__dirname+'/../scripts/js/contraste.js','utf8');
const CONTRASTE=eval(src.slice(src.indexOf('const CONTRASTE=')+'const CONTRASTE='.length, src.indexOf('})()`;')+'})()`'.length));
const [liste,sortie]=process.argv.slice(2); const L=JSON.parse(fs.readFileSync(liste,'utf8')); const out={};
(async()=>{const b=await chromium.launch();
 for(const scheme of ['light','dark']){const ctx=await b.newContext({viewport:{width:1280,height:900},colorScheme:scheme});
  await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort()); const p=await ctx.newPage();
  for(const [nom,f] of L){try{await p.goto('file://'+f,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready);
    (out[nom]=out[nom]||{})[scheme]=await p.evaluate(CONTRASTE);}catch(e){(out[nom]=out[nom]||{})[scheme]=['erreur '+String(e).slice(0,100)]}}
  await ctx.close();}
 fs.writeFileSync(sortie,JSON.stringify(out)); await b.close();})();
