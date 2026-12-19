// Passe C du plan V : contraste de chaque texte visé par les règles de la passe, dans tous ses états (repos, survol, focus, appui),
// en clair et en sombre (préférence du système, comme cap.js), à 1 280 px, sur la page d'avant et sur la page d'après.
// États : chaque règle CSS de la page qui porte « :hover », « :focus », « :focus-visible », « :focus-within » ou « :active » est
// recopiée juste après elle, la pseudo-classe remplacée par une classe (« .__eh », « .__ef », « .__efw », « .__ea » : même
// spécificité) ; un état se pose en mettant la classe sur l'élément et ses parents (survol, focus-within, appui) ou sur l'élément
// seul (focus), comme le navigateur. Les éléments cachés à l'image (fenêtre fermée, menu replié) se mesurent aussi, par leurs
// styles calculés (« cache » : 1).
// Texte compté pour un élément : chaque nœud de texte dont l'élément visé le plus proche (parmi tous les sélecteurs de la demande)
// est cet élément ; couleur du texte avec son opacité, composée sur la chaîne des fonds (calcul de cap.js et de mesure.js).
// Lecture seule ; aucun réseau : toute requête hors du disque est coupée.
// usage : NODE_PATH=$(npm root -g) node etats.js <liste.json : [[nom, apres.html, avant.html|null, [sélecteurs]], …]> <sortie.json>
// sortie : {nom: {clair|sombre: {apres|avant: {sélecteur: [{t, cache, desactive, n: [[taille, graisse]…], e: {repos|survol|
//          focus|appui: [[fg, fond, rapport]…]}}…]}}}}
const {chromium}=require('playwright'); const fs=require('fs');
const [liste,sortie]=process.argv.slice(2); const L=JSON.parse(fs.readFileSync(liste,'utf8'));
const ETATS=(sels)=>{
  const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
  const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
  const over=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
  const bgOf=(el)=>{const chain=[];for(let e=el;e;e=e.parentElement){const c=parse(getComputedStyle(e).backgroundColor);if(c&&c.a>0){chain.push(c)}; if(c&&c.a>=1)break;}
    let base={r:255,g:255,b:255,a:1};const bc=parse(getComputedStyle(document.body).backgroundColor); if(bc&&bc.a>=1)base=bc;
    for(let i=chain.length-1;i>=0;i--)base=over(chain[i],base);return base;};
  const hex=c=>'#'+[c.r,c.g,c.b].map(v=>Math.round(v).toString(16).padStart(2,'0')).join('').toUpperCase();
  // 1. règles d'état recopiées sous une classe
  const remplace=s=>s.replace(/:focus-visible/g,'.__ef').replace(/:focus-within/g,'.__efw').replace(/:focus(?![\w-])/g,'.__ef')
    .replace(/:hover/g,'.__eh').replace(/:active/g,'.__ea');
  const recopie=(liste)=>{let n=0;for(let i=liste.cssRules.length-1;i>=0;i--){const r=liste.cssRules[i];
      if(r.type===1){if(/:(hover|focus|active)/.test(r.selectorText)){try{liste.insertRule(remplace(r.selectorText)+'{'+r.style.cssText+'}',i+1);n++}catch(e){}}}
      else if(r.cssRules){try{n+=recopie(r)}catch(e){}}}return n;};
  let recopiees=0;for(const sh of document.styleSheets){try{recopiees+=recopie(sh)}catch(e){}}
  // 2. éléments visés
  const tous=sels.join(',');
  const parents=e=>{const a=[];for(let x=e;x;x=x.parentElement)a.push(x);return a;};
  const ETAT={repos:[],survol:[['__eh',1]],focus:[['__ef',0],['__efw',1]],appui:[['__eh',1],['__ea',1]]};
  const noeuds=E=>{const out=[];const w=document.createTreeWalker(E,NodeFilter.SHOW_TEXT);let n;
    while(n=w.nextNode()){if(!n.nodeValue.trim())continue;const el=n.parentElement;if(!el)continue;
      if(el.closest('script,style,.sr,[aria-hidden="true"]'))continue;let proche=null;try{proche=el.closest(tous)}catch(x){}
      if(proche!==E)continue;out.push([n,el]);}return out;};
  // un texte de taille nulle dans un état (remplacé par un « ::after », par exemple) ne se lit pas : pas de mesure (null)
  const mesure=ns=>ns.map(([n,el])=>{const cs=getComputedStyle(el);if(!(parseFloat(cs.fontSize)>0))return null;const bg=bgOf(el);let fg=parse(cs.color);if(!fg)return null;
      fg=over({...fg,a:fg.a*parseFloat(cs.opacity||1)},bg);const L1=lum(fg),L2=lum(bg);
      return [hex(fg),hex(bg),+((Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05)).toFixed(2)];});
  const res={};
  for(const s of sels){const l=[];let els=[];try{els=[...document.querySelectorAll(s)]}catch(x){}
    for(const E of els){if(E.closest('aside.annotation'))continue;const ns=noeuds(E);if(!ns.length)continue;if(l.length>=80)break;
      const cs=getComputedStyle(E);const cache=(E.getClientRects().length===0||cs.visibility==='hidden')?1:0;
      const x={t:ns.map(([n])=>n.nodeValue.trim()).join(' ').slice(0,40),cache,desactive:E.closest('[aria-disabled="true"],:disabled')?1:0,
        n:ns.map(([n,el])=>{const c=getComputedStyle(el);return [parseFloat(c.fontSize),parseInt(c.fontWeight)];}),e:{}};
      const anc=parents(E);
      for(const [nom,cls] of Object.entries(ETAT)){
        for(const [k,tous_] of cls)for(const a of (tous_?anc:[E]))a.classList.add(k);
        x.e[nom]=mesure(ns);
        for(const [k,tous_] of cls)for(const a of (tous_?anc:[E]))a.classList.remove(k);}
      l.push(x);}
    if(l.length)res[s]=l;}
  return {recopiees,res};};
(async()=>{const b=await chromium.launch(); const out={};
 for(const scheme of ['light','dark']){const mode=scheme==='light'?'clair':'sombre';
  const ctx=await b.newContext({viewport:{width:1280,height:900},colorScheme:scheme});
  await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort()); const p=await ctx.newPage();
  for(const [nom,apres,avant,sels] of L){const o=((out[nom]=out[nom]||{})[mode]={});
   for(const [quand,f] of [['avant',avant],['apres',apres]]){if(!f)continue;
    try{await p.goto('file://'+f,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready);
      const r=await p.evaluate(ETATS,sels); o[quand]=r.res; o[quand+'_recopiees']=r.recopiees;}
    catch(e){o[quand]={erreur:String(e).slice(0,200)}}}}
  await ctx.close();}
 fs.writeFileSync(sortie,JSON.stringify(out)); await b.close();})();
