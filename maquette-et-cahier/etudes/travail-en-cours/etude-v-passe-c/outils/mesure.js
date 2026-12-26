// Passe C du plan V : alertes « contraste » d'une liste de pages, comme dessin-26b/outils/cap.js les mesure (même calcul, mêmes
// éléments : fonction CONTRASTE de cap.js, recopiée sans changement de son calcul), à 1 280 et 390 px, en clair et en sombre
// (préférence du système, comme cap.js ; hauteur 900, deviceScaleFactor 2), et, pour chaque alerte, ce qui la produit : couleur
// du texte et du fond composées, taille et graisse, élément et règle CSS qui donnent la couleur, élément et règle qui donnent le
// fond. Pour une page qui montre une fenêtre ouverte (aria-modal="true"), à 1 280 et 390 px en clair : bas de la bande, haut de la
// fenêtre et recouvrement (calcul de etude-v/scripts/js/fenetres.js). Aucun réseau : toute requête hors du disque est coupée.
// Lecture seule : aucune image, rien n'est écrit hors du fichier de sortie.
// Avec un quatrième élément (fichier « avant »), la page d'avant se charge aussi dans la même variante : chaque texte rendu hors de
// la bande (même ordre du document) donne sa couleur et son fond composés avant et après, et « <variante>:diff » liste ceux qui
// changent (pour vérifier qu'une couleur reste de sa famille et voir ce qui change à l'écran).
// usage : NODE_PATH=$(npm root -g) node mesure.js <liste.json : [[nom, fichier.html, [variantes]|null, avant.html|null], …]> <sortie.json>
const {chromium}=require('playwright'); const fs=require('fs');
const [liste,sortie]=process.argv.slice(2); const L=JSON.parse(fs.readFileSync(liste,'utf8'));
const MESURE=`(() => {
  const parse=c=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const p=m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
  const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
  const over=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
  // bgOf de cap.js, qui rend aussi l'élément où la chaîne des fonds s'arrête (premier fond opaque, ou le corps de la page)
  const bgOf=(el)=>{const chain=[];let stop=null;for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);
      const c=parse(cs.backgroundColor);if(c&&c.a>0){chain.push(c)}; if(c&&c.a>=1){stop=e;break;}}
    let base={r:255,g:255,b:255,a:1};const bc=parse(getComputedStyle(document.body).backgroundColor); if(bc&&bc.a>=1)base=bc;
    for(let i=chain.length-1;i>=0;i--)base=over(chain[i],base);return [base,stop,chain.length];};
  const hex=c=>'#'+[c.r,c.g,c.b].map(v=>Math.round(v).toString(16).padStart(2,'0')).join('').toUpperCase();
  const desc=e=>{if(!e)return 'body';let s=e.tagName.toLowerCase();if(e.id)s+='#'+e.id;const k=typeof e.className==='string'?e.className.trim():'';if(k)s+='.'+k.split(/\\s+/).join('.');return s;};
  // spécificité approchée d'un sélecteur simple (ids, classes / attributs / pseudo-classes, éléments) ; :where() compte 0
  const spec=s=>{s=s.replace(/:where\\((?:[^()]|\\([^()]*\\))*\\)/g,'').replace(/:(?:not|is|has)\\(/g,' (');
    const a=(s.match(/#[\\w-]+/g)||[]).length, b=(s.match(/\\.[\\w-]+|\\[[^\\]]*\\]|:(?!:)[\\w-]+/g)||[]).length,
      c=(s.replace(/\\[[^\\]]*\\]/g,'').match(/(^|[\\s>+~(])[a-zA-Z][\\w-]*/g)||[]).length+(s.match(/::[\\w-]+/g)||[]).length;return a*10000+b*100+c;};
  const parts=s=>{const out=[];let d=0,cur='';for(const ch of s){if(ch==='('||ch==='[')d++;if(ch===')'||ch===']')d--;if(ch===','&&!d){out.push(cur.trim());cur='';}else cur+=ch;}if(cur.trim())out.push(cur.trim());return out;};
  const regles=[];let ordre=0;
  const parcourt=(rules,media)=>{for(const r of rules){if(r.type===1){regles.push({sel:r.selectorText,st:r.style,media,ordre:ordre++});}
      else if(r.type===4){if(matchMedia(r.media.mediaText).matches)parcourt(r.cssRules,(media?media+' & ':'')+r.media.mediaText);}
      else if(r.type===12){parcourt(r.cssRules,media);} else if(r.cssRules){try{parcourt(r.cssRules,media)}catch(e){}}}};
  for(const sh of document.styleSheets){try{parcourt(sh.cssRules,'')}catch(e){}}
  // règle gagnante qui déclare l'une des propriétés sur l'élément e (style en ligne d'abord, puis !important, spécificité, ordre)
  const gagnante=(e,props)=>{const ins=e.getAttribute&&e.getAttribute('style');if(ins&&props.some(p=>e.style.getPropertyValue(p)))return {sel:'style="'+ins.slice(0,80)+'"',val:props.map(p=>e.style.getPropertyValue(p)).filter(Boolean).join(' ; '),media:''};
    let best=null;for(const r of regles){const v=props.map(p=>r.st.getPropertyValue(p)).filter(Boolean);if(!v.length)continue;
      let sp=-1;for(const s of parts(r.sel)){try{if(e.matches(s))sp=Math.max(sp,spec(s))}catch(x){}}if(sp<0)continue;
      const imp=props.some(p=>r.st.getPropertyPriority(p)==='important')?1:0;const k=[imp,sp,r.ordre];
      if(!best||k[0]>best.k[0]||(k[0]===best.k[0]&&(k[1]>best.k[1]||(k[1]===best.k[1]&&k[2]>best.k[2]))))best={k,sel:r.sel,val:v.join(' ; '),media:r.media};}
    return best?{sel:best.sel,val:best.val,media:best.media}:null;};
  // d'où vient la couleur du texte : premier élément, de el vers le haut, qui a une règle « color » ; même chose pour l'opacité
  const sourceCouleur=el=>{for(let e=el;e&&e!==document.documentElement;e=e.parentElement){const g=gagnante(e,['color']);if(g)return Object.assign({sur:desc(e),herite:e!==el},g);}return null;};
  const sourceOpacite=el=>{for(let e=el;e&&e!==document.documentElement;e=e.parentElement){if(parseFloat(getComputedStyle(e).opacity)<1){const g=gagnante(e,['opacity']);return Object.assign({sur:desc(e)},g||{});}}return null;};
  const out=[];const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  let n;while(n=walker.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const el=n.parentElement;if(!el)continue;
    if(el.closest('[inert],script,style,.sr,[aria-hidden="true"]'))continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none')continue;
    const r=el.getBoundingClientRect();if(r.width===0||r.height===0)continue;
    const [bg,stop,nfonds]=bgOf(el);let fg=parse(cs.color);if(!fg)continue;const fg0=fg;fg=over({...fg,a:fg.a*parseFloat(cs.opacity||1)},bg);
    const L1=lum(fg),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const size=parseFloat(cs.fontSize),bold=parseInt(cs.fontWeight)>=700;const grand=size>=24||(size>=18.66&&bold);
    const dis=el.closest('[aria-disabled="true"],:disabled');
    if(ratio<(grand?3:4.5)&&!dis){
      const fondSur=stop||document.body;
      out.push({ratio:+ratio.toFixed(2),cap:ratio.toFixed(2)+' « '+t.slice(0,40)+' » '+(el.className||el.tagName),texte:t.slice(0,60),el:desc(el),
        parent:desc(el.parentElement),bande:!!el.closest('aside.annotation'),fg:hex(fg),fg_brut:cs.color,alpha:+(fg0.a*parseFloat(cs.opacity||1)).toFixed(3),bg:hex(bg),
        taille:size,graisse:cs.fontWeight,grand,couleur:sourceCouleur(el),opacite:sourceOpacite(el),
        fond:{sur:desc(fondSur),couches:nfonds,couleur:getComputedStyle(fondSur).backgroundColor,regle:gagnante(fondSur,['background-color','background'])}});}}
  return out;})()`;
const PAIRES=`(() => {
  const parse=c=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const p=m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
  const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
  const over=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
  const bgOf=(el)=>{const chain=[];for(let e=el;e;e=e.parentElement){const c=parse(getComputedStyle(e).backgroundColor);if(c&&c.a>0){chain.push(c)}; if(c&&c.a>=1)break;}
    let base={r:255,g:255,b:255,a:1};const bc=parse(getComputedStyle(document.body).backgroundColor); if(bc&&bc.a>=1)base=bc;
    for(let i=chain.length-1;i>=0;i--)base=over(chain[i],base);return base;};
  const hex=c=>'#'+[c.r,c.g,c.b].map(v=>Math.round(v).toString(16).padStart(2,'0')).join('').toUpperCase();
  const desc=e=>{let s=e.tagName.toLowerCase();if(e.id)s+='#'+e.id;const k=typeof e.className==='string'?e.className.trim():'';if(k)s+='.'+k.split(/\\s+/).join('.');return s;};
  const out=[];const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  let n;while(n=walker.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const el=n.parentElement;if(!el)continue;
    if(el.closest('[inert],script,style,.sr,[aria-hidden="true"],aside.annotation'))continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none')continue;
    const r=el.getBoundingClientRect();if(r.width===0||r.height===0)continue;
    const bg=bgOf(el);let fg=parse(cs.color);if(!fg)continue;fg=over({...fg,a:fg.a*parseFloat(cs.opacity||1)},bg);
    const L1=lum(fg),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const size=parseFloat(cs.fontSize),bold=parseInt(cs.fontWeight)>=700;const grand=size>=24||(size>=18.66&&bold);
    out.push([desc(el)+' < '+desc(el.parentElement),t.slice(0,40),hex(fg),hex(bg),+ratio.toFixed(2),grand?1:0,!!el.closest('[aria-disabled="true"],:disabled')?1:0]);}
  return out;})()`;
// différences entre deux listes de PAIRES : même ordre si même longueur et mêmes éléments, sinon par (élément, texte) dans l'ordre
const DIFF=(a,b)=>{const d=[];const k=x=>x[0]+'\u0001'+x[1];
  if(a.length===b.length&&a.every((x,i)=>k(x)===k(b[i]))){for(let i=0;i<a.length;i++){if(a[i][2]!==b[i][2]||a[i][3]!==b[i][3])d.push({el:b[i][0],texte:b[i][1],fg_av:a[i][2],bg_av:a[i][3],r_av:a[i][4],fg_ap:b[i][2],bg_ap:b[i][3],r_ap:b[i][4],grand:b[i][5],desactive:b[i][6]});}return {meme_ordre:true,n_av:a.length,n_ap:b.length,d};}
  const m=new Map();for(const x of a){const q=m.get(k(x))||[];q.push(x);m.set(k(x),q);}
  const seul=[];for(const y of b){const q=m.get(k(y));const x=q&&q.length?q.shift():null;if(!x){seul.push(y[0]+' « '+y[1]+' »');continue;}
    if(x[2]!==y[2]||x[3]!==y[3])d.push({el:y[0],texte:y[1],fg_av:x[2],bg_av:x[3],r_av:x[4],fg_ap:y[2],bg_ap:y[3],r_ap:y[4],grand:y[5],desactive:y[6]});}
  const reste=[];for(const [kk,q] of m)for(const x of q)reste.push(x[0]+' « '+x[1]+' »');
  return {meme_ordre:false,n_av:a.length,n_ap:b.length,d,seulement_apres:seul.slice(0,20),seulement_avant:reste.slice(0,20)};};
const FEN=`(() => {const a=document.querySelector('aside.annotation'); const d=document.querySelector('[aria-modal="true"]');
 if(!a||!d) return null;
 const ra=a.getBoundingClientRect(), rd=d.getBoundingClientRect();
 const recouvre = rd.top < ra.bottom - 1 && rd.bottom > ra.top && rd.left < ra.right && rd.right > ra.left && rd.height>0;
 let dessus=null; if(recouvre){const x=Math.max(rd.left,ra.left)+8, y=Math.max(rd.top,ra.top)+4; const e=document.elementFromPoint(x,y); dessus=e?(e.closest('aside.annotation')?'bande':(e.closest('[aria-modal="true"]')?'fenetre':(e.className||e.tagName))):null;}
 return {bas_bande:Math.round(ra.bottom),haut_fenetre:Math.round(rd.top),recouvre,dessus};})()`;
const QUATRE=['clair-1280','clair-390','sombre-1280','sombre-390'];
(async()=>{const b=await chromium.launch(); const out={};
 for(const scheme of ['light','dark']) for(const w of [1280,390]){const v=(scheme==='light'?'clair':'sombre')+'-'+w;
  const ctx=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:2,colorScheme:scheme});
  await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort()); const p=await ctx.newPage();
  for(const [nom,f,vars,avant] of L){const o=(out[nom]=out[nom]||{});if(!(vars||QUATRE).includes(v))continue;
   try{let pa=null; if(avant){await p.goto('file://'+avant,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready); pa=await p.evaluate(PAIRES);}
     await p.goto('file://'+f,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready); o[v]=await p.evaluate(MESURE);
     if(pa){o[v+':diff']=DIFF(pa,await p.evaluate(PAIRES));}
     if(scheme==='light'){const fe=await p.evaluate(FEN); if(fe)(o.fenetre=o.fenetre||{})[w]=fe;}}
   catch(e){o[v]=[{erreur:String(e).slice(0,200)}]}}
  await ctx.close();}
 fs.writeFileSync(sortie,JSON.stringify(out)); await b.close();})();
