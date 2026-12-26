const {chromium}=require('playwright');
const path='/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26b/sortie/';
(async()=>{
 const b=await chromium.launch(); const pg=await b.newPage({viewport:{width:1280,height:900},deviceScaleFactor:1});
 const log=[];
 async function cur(){return decodeURIComponent(pg.url().split('/').pop())}
 async function clic(sel,nom){
   const l=pg.locator(sel).first(); const n=await l.count(); if(!n){log.push('ABSENT '+nom);return}
   try{await l.click({timeout:4000});}catch(e){log.push('ECHEC '+nom+' : '+String(e.message).split('\n').slice(0,2).join(' ')); return} await pg.waitForLoadState('load'); log.push(nom+' -> '+await cur());
 }
 await pg.goto('file://'+path+'index.html'); log.push('index');
 await clic('a:has-text("Commencer")','Commencer');
 await clic('a.ni:has-text("Membres et équipes"), nav.side a:has-text("Membres et équipes")','menu Membres et équipes');
 await clic('a:has-text("Équipes des dossiers")','onglet Équipes des dossiers');
 await pg.screenshot({path:'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26b/controle/parcours-1.png'});
 await clic('a:has-text("Équipe du dossier")','Équipe du dossier (0427)');
 await clic('[role=dialog] a[aria-label="Fermer"], [role=dialog] a:has-text("Fermer")','Fermer');
 await clic('nav.side a:has-text("Accueil"), a.ni:has-text("Accueil")','menu Accueil');
 
 await clic('a:text-is("Ouvrir")','Ouvrir (DSN de novembre, 0427)');
 await clic('a:has-text("Saisir l’écriture de paie")','Saisir l’écriture de paie');
 await clic('a[aria-label="Fermer"], [role=dialog] a:has-text("Fermer")','Fermer la saisie');
 await pg.screenshot({path:'/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/26b/controle/parcours-2.png'});
 console.log(log.join('\n')); await b.close();
})();
