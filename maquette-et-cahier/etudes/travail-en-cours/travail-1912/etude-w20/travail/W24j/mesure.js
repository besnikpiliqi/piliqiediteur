const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-18/';
const pages=['R18.3-juridique-comptes-approuves','R18.3-juridique-comptes-a-approuver','R18.3-juridique-associe-unique-dirigeant','R18.3-juridique-delai-passe','R18.3-juridique-fenetre-formalite','R18.3-juridique-fenetre-programmer','N18.3-apercu-document-juridique-depose-recepisse-depot','N18.3-cabinet-deposer-une-decision-et-noter-une-distribution','N18.3-cabinet-noter-le-paiement-et-la-2777'];
(async()=>{
  const b=await chromium.launch(); let bad=0;
  for(const w of [1280,390]) for(const scheme of ['light','dark']){
    const ctx=await b.newContext({viewport:{width:w,height:900},colorScheme:scheme});
    for(const p of pages){
      const pg=await ctx.newPage(); await pg.goto('file://'+EC+p+'.html'); await pg.evaluate(()=>document.fonts.ready);
      const r=await pg.evaluate(()=>{
        const out={doc:document.documentElement.scrollWidth-document.documentElement.clientWidth,tw:[],t:[]};
        document.querySelectorAll('.tabp .tw').forEach(x=>out.tw.push([x.scrollWidth,x.clientWidth]));
        document.querySelectorAll('.tabp table.t').forEach(x=>out.t.push([x.scrollWidth,x.clientWidth]));
        const m=document.querySelector('main'); out.main=[m.scrollWidth,m.clientWidth];
        out.card=[...document.querySelectorAll('.tabp .card')].map(c=>[c.scrollWidth,c.clientWidth]);
        return out;});
      const ok=r.doc<=0 && r.tw.every(a=>a[0]<=a[1]) && r.t.every(a=>a[0]<=a[1]) && r.main[0]<=r.main[1] && r.card.every(a=>a[0]<=a[1]);
      if(!ok) bad++;
      console.log(w,scheme,ok?'OK ':'BAD',p.slice(0,45),JSON.stringify(r));
      await pg.close();
    }
    await ctx.close();
  }
  await b.close(); console.log('bad',bad);
})();
