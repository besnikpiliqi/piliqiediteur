// mesure : chaque boîte de tableau et chaque tableau tiennent-ils dans leur carte ?
const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const pages=process.argv.slice(3);
const largeur=+process.argv[2];
(async()=>{
  const b=await chromium.launch(); let bad=0;
  for(const scheme of ['light','dark']){
    const ctx=await b.newContext({viewport:{width:largeur,height:900},colorScheme:scheme});
    for(const p of pages){
      const pg=await ctx.newPage();
      await pg.goto('file://'+EC+p+'.html'); await pg.evaluate(()=>document.fonts.ready);
      const r=await pg.evaluate(()=>{
        const out=[];
        for(const t of document.querySelectorAll('main table')){
          const box=t.closest('.tw13')||t.parentElement; const card=t.closest('section');
          const c=card.getBoundingClientRect(), bx=box.getBoundingClientRect();
          out.push({tsw:t.scrollWidth,tcw:t.clientWidth,boxsw:box.scrollWidth,boxcw:box.clientWidth,cardL:Math.round(c.left),cardR:Math.round(c.right),boxL:Math.round(bx.left),boxR:Math.round(bx.right),tableR:Math.round(t.getBoundingClientRect().right),cols:[...t.querySelectorAll('thead th')].map(x=>Math.round(x.getBoundingClientRect().width))});
        }
        return {docSW:document.documentElement.scrollWidth,docCW:document.documentElement.clientWidth,h:document.documentElement.scrollHeight,tables:out};
      });
      let ok=r.docSW<=r.docCW;
      for(const t of r.tables){ if(largeur>=1280){ if(!(t.boxsw<=t.boxcw && t.tsw<=t.tcw && t.tableR<=t.cardR)) ok=false; } }
      if(!ok) bad++;
      console.log(scheme,ok?'OK ':'BAD',p.split('/')[1].slice(0,45),JSON.stringify(r));
      await pg.close();
    }
    await ctx.close();
  }
  await b.close(); console.log('bad',bad);
})();
