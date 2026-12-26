// Passe C : règle qui donne sa couleur (propriété « color ») à chaque élément visé d'une page, en sombre (préférence du système),
// à une largeur donnée ; lecture seule, aucun réseau.
// usage : NODE_PATH=$(npm root -g) node regle_gagnante.js <fichier JSON [[page.html, sélecteur, couleur rgb attendue|"", largeur]…]>
// sortie : une ligne JSON par élément : page, sélecteur, texte, couleur calculée, règle gagnante (sélecteur, valeur, media).
const {chromium}=require('playwright');
const fs=require('fs');
const demandes=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
(async()=>{const b=await chromium.launch();
 for(const [f,sel,attendue,w] of demandes){
  const ctx=await b.newContext({viewport:{width:+(w||1280),height:900},colorScheme:'dark'});
  await ctx.route(u=>!/^(file|data):/.test(String(u)),r=>r.abort());const p=await ctx.newPage();await p.goto('file://'+f);
  const out=await p.evaluate(([sel,attendue])=>{
   const spec=s=>{let a=0,b=0,c=0;s=s.replace(/::?[\w-]+\(/g,m=>m);
    const inner=(t,i)=>{let d=1,j=i;while(j<t.length&&d){if(t[j]==='(')d++;else if(t[j]===')')d--;j++;}return [t.slice(i,j-1),j];};
    let i=0;while(i<s.length){const ch=s[i];
     if(ch==='#'){a++;i++;while(i<s.length&&/[\w-]/.test(s[i]))i++;}
     else if(ch==='.'){b++;i++;while(i<s.length&&/[\w-]/.test(s[i]))i++;}
     else if(ch==='['){b++;while(i<s.length&&s[i]!==']')i++;i++;}
     else if(ch===':'){if(s[i+1]===':'){c++;i+=2;while(i<s.length&&/[\w-]/.test(s[i]))i++;continue;}
      i++;let n='';while(i<s.length&&/[\w-]/.test(s[i]))n+=s[i++];
      if(s[i]==='('){const [t,j]=inner(s,i+1);i=j;
       if(n==='where'){}else if(n==='not'||n==='is'||n==='has'){const parts=t.split(',').map(spec);const m=parts.reduce((x,y)=>(x[0]>y[0]||(x[0]===y[0]&&(x[1]>y[1]||(x[1]===y[1]&&x[2]>=y[2]))))?x:y);a+=m[0];b+=m[1];c+=m[2];}
       else b++;}else b++;}
     else if(/[a-zA-Z*]/.test(ch)){let n='';while(i<s.length&&/[\w-]/.test(s[i])||(i<s.length&&s[i]==='*'))n+=s[i++];if(n!=='*')c++;}
     else i++;}
    return [a,b,c];};
   const cmp=(x,y)=>x[0]-y[0]||x[1]-y[1]||x[2]-y[2];
   const res=[];
   for(const e of document.querySelectorAll(sel)){
    if(e.closest('aside.annotation'))continue;
    const col=getComputedStyle(e).color;if(attendue&&col!==attendue)continue;
    let best=null,o=0;
    const walk=(rules,media)=>{for(const r of rules){
      if(r.type===1){const v=r.style.getPropertyValue('color');
       if(v){for(const part of r.selectorText.split(/,(?![^()]*\))/)){let m=false;try{m=e.matches(part)}catch(x){}
         if(m){const k=[r.style.getPropertyPriority('color')==='important'?1:0,spec(part.trim()),o];
          if(!best||k[0]>best.k[0]||(k[0]===best.k[0]&&(cmp(k[1],best.k[1])>0||(cmp(k[1],best.k[1])===0&&k[2]>best.k[2]))))best={k,sel:part.trim(),val:v,media};}}}
       o++;}
      else if(r.type===4){if(matchMedia(r.media.mediaText).matches)walk(r.cssRules,r.media.mediaText);}
      else if(r.cssRules)walk(r.cssRules,media);}};
    for(const s of document.styleSheets){try{walk(s.cssRules,'')}catch(x){}}
    const inl=e.getAttribute('style')||'';
    res.push({texte:(e.textContent||'').trim().slice(0,40),couleur:col,regle:best?best.sel:null,valeur:best?best.val:null,media:best?best.media:null,specificite:best?best.k[1]:null,style:inl.includes('color')?inl:''});}
   return res;},[sel,attendue]);
  for(const x of out)console.log(JSON.stringify(Object.assign({page:f.split('/en-cours/')[1]||f,sel,largeur:+(w||1280)},x)));
  await ctx.close();}
 await b.close();})();
