// Contraste d'une page (fonction CONTRASTE recopiée de dessin-26b/outils/cap.js, sans changement), lecture seule, aucun réseau.
// usage : NODE_PATH=$(npm root -g) node contraste.js <page.html> <largeur> <light|dark>  ; CSS="…" : règles essayées dans le navigateur seulement
const {chromium}=require('playwright');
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
(async()=>{const [page,w,scheme]=process.argv.slice(2);const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:+w,height:900},colorScheme:scheme});
const p=await ctx.newPage();await p.route(u=>!u.toString().startsWith('file:'),r=>r.abort());await p.goto('file://'+page);if(process.env.CSS)await p.addStyleTag({content:process.env.CSS});
await p.evaluate(()=>document.fonts.ready);const r=await p.evaluate(CONTRASTE);console.log(JSON.stringify(r));await b.close()})();
