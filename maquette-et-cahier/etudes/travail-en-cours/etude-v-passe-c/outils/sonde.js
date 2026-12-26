// Passe C : règles CSS qui touchent un élément (couleur, fond, variables données), dans une variante ; lecture seule.
// usage : NODE_PATH=$(npm root -g) node sonde.js <page.html> <sélecteur> <light|dark> [largeur] [props séparées par des virgules]
const {chromium}=require('playwright');
const [f,sel,scheme,w,props]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:+(w||1280),height:900},colorScheme:scheme});
 await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort());const p=await ctx.newPage();await p.goto('file://'+f);
 const out=await p.evaluate(([sel,props])=>{const e=document.querySelector(sel);if(!e)return 'absent';const P=(props||'color,background-color,background,--ac,--on-ac,border-color').split(',');
  const res=[];let o=0;const walk=(rules,media)=>{for(const r of rules){if(r.type===1){let m=false;try{m=e.matches(r.selectorText)}catch(x){}
    if(m){const v=P.map(q=>[q,r.style.getPropertyValue(q)]).filter(x=>x[1]);if(v.length)res.push([o,media,r.selectorText.slice(0,120),v.map(x=>x.join(':')).join(' ; ')]);}o++;}
   else if(r.type===4){if(matchMedia(r.media.mediaText).matches)walk(r.cssRules,r.media.mediaText);}else if(r.cssRules)walk(r.cssRules,media);}};
  for(const s of document.styleSheets){try{walk(s.cssRules,'')}catch(x){}}
  const cs=getComputedStyle(e);return {calcule:{color:cs.color,bg:cs.backgroundColor,ac:cs.getPropertyValue('--ac'),onac:cs.getPropertyValue('--on-ac')},regles:res};},[sel,props]);
 console.log(JSON.stringify(out,null,1));await b.close();})();
