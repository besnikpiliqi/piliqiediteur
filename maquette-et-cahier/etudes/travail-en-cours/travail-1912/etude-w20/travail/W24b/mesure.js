const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const pages=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch();
  let bad=0;
  for(const w of [1280]) for(const scheme of ['light','dark']) {
    const ctx=await b.newContext({viewport:{width:w,height:900},colorScheme:scheme});
    for(const p of pages){
      const pg=await ctx.newPage();
      await pg.goto('file://'+EC+p+'.html'); await pg.evaluate(()=>document.fonts.ready);
      const r=await pg.evaluate(()=>{const t=document.querySelector('.cpt-card table.cpt-t');if(!t)return {tsw:0,tcw:0,twsw:0,twcw:0,cardR:1,lastR:0,cols:[]};const tw=t.closest('.cpt-tw');const card=t.closest('.cpt-card');
        const c=card.getBoundingClientRect();
        const last=[...t.querySelectorAll('thead th')].pop().getBoundingClientRect();
        return {tsw:t.scrollWidth,tcw:t.clientWidth,twsw:tw.scrollWidth,twcw:tw.clientWidth,cardR:Math.round(c.right),lastR:Math.round(last.right),cols:[...t.querySelectorAll('thead th')].map(x=>Math.round(x.getBoundingClientRect().width))};});
      const ok=r.twsw<=r.twcw && r.tsw<=r.tcw && r.lastR<=r.cardR;
      if(!ok) bad++;
      console.log(scheme,ok?'OK ':'BAD',p.split('/')[1].slice(0,40),JSON.stringify(r));
      await pg.close();
    }
    await ctx.close();
  }
  await b.close(); console.log('bad',bad);
})();
