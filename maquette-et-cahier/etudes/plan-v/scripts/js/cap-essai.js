// essai de la passe P (plan V) : copie de dessin-26b/outils/cap.js, à une ligne près : toute requête hors du disque est coupée
// (rien ne part sur le réseau) ; elle reste notée « requête externe » dans le rapport.
// usage : node cap-essai.js <dossier> <png-dossier> [noms...]  (sans noms : tous les .html du dossier)
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const [dir,pngdir,...noms]=process.argv.slice(2);
const liste = noms.length?noms:fs.readdirSync(dir).filter(f=>f.endsWith('.html')&&f!=='index.html').map(f=>f.slice(0,-5));
fs.mkdirSync(pngdir,{recursive:true});
const CONTRASTE=`(() => {
  const parse=c=>{const m=c.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const p=m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
  const lum=({r,g,b})=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
  const over=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
  const bgOf=(el)=>{const chain=[];for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);if(cs.backgroundImage&&cs.backgroundImage!=='none'&&!/^url/.test(cs.backgroundImage)&&e!==document.body&&e.tagName!=='HTML'){ if(/gradient/.test(cs.backgroundImage)&&!cs.backgroundColor.includes('0, 0, 0, 0')){} }
      const c=parse(cs.backgroundColor);if(c&&c.a>0){chain.push(c)}; if(c&&c.a>=1)break;}
    let base={r:255,g:255,b:255,a:1};const bc=parse(getComputedStyle(document.body).backgroundColor); if(bc&&bc.a>=1)base=bc;
    for(let i=chain.length-1;i>=0;i--)base=over(chain[i],base);return base;};
  const out=[];const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
  let n;while(n=walker.nextNode()){const t=n.nodeValue.trim();if(!t)continue;const el=n.parentElement;if(!el)continue;
    if(el.closest('[inert],script,style,.sr,[aria-hidden="true"]'))continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none')continue;
    const r=el.getBoundingClientRect();if(r.width===0||r.height===0)continue;
    const bg=bgOf(el);let fg=parse(cs.color);if(!fg)continue;fg=over({...fg,a:fg.a*parseFloat(cs.opacity||1)},bg);
    const L1=lum(fg),L2=lum(bg);const ratio=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
    const size=parseFloat(cs.fontSize),bold=parseInt(cs.fontWeight)>=700;const grand=size>=24||(size>=18.66&&bold);
    const dis=el.closest('[aria-disabled="true"],:disabled');
    if(ratio<(grand?3:4.5)&&!dis)out.push(ratio.toFixed(2)+' « '+t.slice(0,40)+' » '+(el.className||el.tagName));}
  return out;})()`;
const VAR=(()=>{try{return JSON.parse(fs.readFileSync(process.env.VARIANTES,'utf8'))}catch(e){return {}}})();
(async()=>{
  const b=await chromium.launch(); const rapport={};
  for(const nom of liste){
    const probs=[];
    const V=VAR[nom]||['clair-1280','clair-390','sombre-1280','sombre-390'];
    for(const scheme of ['light','dark']) for(const w of [1280,390]){ if(!V.includes((scheme==='light'?'clair':'sombre')+'-'+w))continue;
      const ctx=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:2,colorScheme:scheme});
      await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort());
      const p=await ctx.newPage();
      p.on('console',m=>{if(['error','warning'].includes(m.type()))probs.push(`[${scheme} ${w}] console ${m.type()}: ${m.text()}`)});
      p.on('pageerror',e=>probs.push(`[${scheme} ${w}] pageerror: ${e.message}`));
      p.on('request',r=>{if(!r.url().startsWith('file://')&&!r.url().startsWith('data:'))probs.push(`[${scheme} ${w}] requête externe ${r.url()}`)});
      await p.goto('file://'+path.resolve(dir,nom+'.html')); await p.evaluate(()=>document.fonts.ready);
      const inter=await p.evaluate(()=>document.fonts.check('16px Inter')); if(!inter)probs.push('police Inter non chargée');
      const d=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,iw:innerWidth,h:document.documentElement.scrollHeight,
        clip:[...document.querySelectorAll('body *')].filter(e=>{const cs=getComputedStyle(e);return !e.closest('[inert],svg,.sr')&&!e.classList.contains('sr')&&(e.scrollWidth>e.clientWidth+1)&&(cs.overflowX==='hidden'||cs.textOverflow==='ellipsis')&&e.clientWidth>0}).slice(0,3).map(e=>(e.className||e.tagName)+':'+e.scrollWidth+'>'+e.clientWidth),
        wide:[...document.querySelectorAll('body *')].filter(e=>{if(e.closest('[inert],svg,.defile')||(e.closest('details:not([open])')&&!e.matches('summary,summary *')&&e.closest('details:not([open])')!==e))return false;const r=e.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1}).slice(0,3).map(e=>(e.className&&e.className.baseVal===undefined?e.className:e.tagName))}));
      if(d.sw>d.iw)probs.push(`[${scheme} ${w}] défilement de côté : scrollWidth ${d.sw} > ${d.iw}`);
      if(d.clip.length)probs.push(`[${scheme} ${w}] texte coupé ? ${d.clip.join(' | ')}`);
      if(d.wide.length)probs.push(`[${scheme} ${w}] élément hors de l'écran : ${d.wide.join(' | ')}`);
      if(d.h>8190)probs.push(`[${scheme} ${w}] page trop haute : ${d.h}`);
      const c=await p.evaluate(CONTRASTE); if(c.length)probs.push(`[${scheme} ${w}] contraste : ${c.slice(0,4).join(' ; ')}`);
      const txt=await p.evaluate(()=>document.body.innerText); if(/magasin/i.test(txt))probs.push('mot « magasin »');
      await p.screenshot({path:path.join(pngdir,`${nom}-${scheme==='light'?'clair':'sombre'}-${w===794?'a4':w}.png`),fullPage:true});
      await ctx.close();
    }
    rapport[nom]=probs; console.log(nom, probs.length?probs.length+' alerte(s)':'ok'); for(const x of probs.slice(0,8))console.log('   ',x);
  }
  fs.writeFileSync(path.join(pngdir,'rapport.json'),JSON.stringify(rapport,null,1));
  await b.close();
})();
