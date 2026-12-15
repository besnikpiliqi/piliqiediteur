// Fenêtre ouverte et bande (plan V, passe P) : pour chaque page, à 1 280 et 390 px de large (hauteur 900, comme cap.js), la
// fenêtre (élément aria-modal="true") recouvre-t-elle la bande d'annotation, ou la bande la fenêtre ? Bas de la bande (px), haut
// de la fenêtre (px), et ce qui est dessus au coin du recouvrement. Aucun réseau : toute requête hors du disque est coupée.
// usage : NODE_PATH=$(npm root -g) node fenetres.js <liste.json : [[nom, fichier.html], …]> <sortie.json>
const {chromium}=require('playwright'); const fs=require('fs');
const [liste,sortie]=process.argv.slice(2); const L=JSON.parse(fs.readFileSync(liste,'utf8'));
const M=`(() => {const a=document.querySelector('aside.annotation'); const d=document.querySelector('[aria-modal="true"]');
 if(!a||!d) return {bande:!!a, fenetre:!!d};
 const ra=a.getBoundingClientRect(), rd=d.getBoundingClientRect();
 const recouvre = rd.top < ra.bottom - 1 && rd.bottom > ra.top && rd.left < ra.right && rd.right > ra.left && rd.height>0;
 let dessus=null; if(recouvre){const x=Math.max(rd.left,ra.left)+8, y=Math.max(rd.top,ra.top)+4; const e=document.elementFromPoint(x,y); dessus=e?(e.closest('aside.annotation')?'bande':(e.closest('[aria-modal="true"]')?'fenetre':(e.className||e.tagName))):null;}
 return {bande:true,fenetre:true,bas_bande:Math.round(ra.bottom),haut_fenetre:Math.round(rd.top),recouvre,dessus};})()`;
(async()=>{const b=await chromium.launch(); const out={};
 for(const w of [1280,390]){const ctx=await b.newContext({viewport:{width:w,height:900}}); await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort()); const p=await ctx.newPage();
  for(const [nom,f] of L){ try{await p.goto('file://'+f,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready); out[nom+' '+w]=await p.evaluate(M);}catch(e){out[nom+' '+w]={erreur:String(e).slice(0,200)}} }
  await ctx.close();}
 fs.writeFileSync(sortie,JSON.stringify(out,null,0)); await b.close();})();
