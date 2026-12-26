const { chromium } = require('playwright'); const fs=require('fs');
const W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'; const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const lot=JSON.parse(fs.readFileSync(W+'lots/W29c.json')).pages_a_corriger;
(async()=>{
  const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
  for(const w of [1280,390]) for(const e of lot){
    if(e.sorte==='index')continue;
    const mesure=async(f,cles)=>{const ctx=await b.newContext({viewport:{width:w,height:900},locale:'fr-FR'});const p=await ctx.newPage();
      await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
      const r=await p.evaluate((cles)=>{
        const txt=el=>el.textContent.replace(/\s+/g,' ').trim().slice(0,50);
        const vis=el=>{const r=el.getBoundingClientRect();return r.height>0&&r.width>0&&!['absolute','fixed'].includes(getComputedStyle(el).position)};
        let els;
        if(!cles) els=[...document.querySelectorAll('.ajout[data-etiquette],.correction[data-etiquette]')].filter(x=>!x.closest('aside'));
        else els=cles.map(c=>[...document.querySelectorAll(c.tag+'.'+c.cls)].filter(x=>txt(x)===c.t)[0]||null);
        return els.map(el=>{if(!el)return null;const r=el.getBoundingClientRect();
          // voisin visible précédent et suivant, en remontant si besoin
          const voisin=(dir)=>{let n=el;while(n&&n!==document.body){let s=n[dir];while(s){if(vis(s))return s;s=s[dir];}n=n.parentElement;}return null;};
          const a=voisin('previousElementSibling'),s=voisin('nextElementSibling');
          return {tag:el.tagName.toLowerCase(),cls:el.classList[0]==='ajout'?(el.classList[1]||''):el.classList[0],t:txt(el),
                  haut:a?Math.round(r.top-a.getBoundingClientRect().bottom):null,bas:s?Math.round(s.getBoundingClientRect().top-r.bottom):null};});
      },cles);await ctx.close();return r;};
    const vieux=await mesure(W+'travail/W29-proprietaire-vend/avant/W29c/'+e.chemin.replace(/\//g,'__'),null);
    if(!vieux.length)continue;
    // la page neuve : mêmes éléments, retrouvés par leur texte
    const ctx=await b.newContext({viewport:{width:w,height:900},locale:'fr-FR'});const p=await ctx.newPage();
    await p.goto('file://'+EC+e.chemin);await p.evaluate(()=>document.fonts.ready);
    const neuf=await p.evaluate((cles)=>{
      const txt=el=>el.textContent.replace(/\s+/g,' ').trim().slice(0,50);
      const vis=el=>{const r=el.getBoundingClientRect();return r.height>0&&r.width>0&&!['absolute','fixed'].includes(getComputedStyle(el).position)};
      return cles.map(c=>{const el=[...document.querySelectorAll(c.tag)].filter(x=>txt(x)===c.t&&!x.closest('aside')).pop();if(!el)return null;
        const r=el.getBoundingClientRect();
        const voisin=(dir)=>{let n=el;while(n&&n!==document.body){let s=n[dir];while(s){if(vis(s))return s;s=s[dir];}n=n.parentElement;}return null;};
        const a=voisin('previousElementSibling'),s=voisin('nextElementSibling');
        return {cls:el.className,style:el.getAttribute('style'),haut:a?Math.round(r.top-a.getBoundingClientRect().bottom):null,bas:s?Math.round(s.getBoundingClientRect().top-r.bottom):null};});
    },vieux);await ctx.close();
    vieux.forEach((v,i)=>console.log(w,e.id.split('-')[1],v.tag,JSON.stringify(v.t.slice(0,30)),'avant',v.haut,v.bas,'après',neuf[i]?neuf[i].haut:'absent',neuf[i]?neuf[i].bas:'',neuf[i]?neuf[i].cls:''));
  }
  await b.close();
})();
