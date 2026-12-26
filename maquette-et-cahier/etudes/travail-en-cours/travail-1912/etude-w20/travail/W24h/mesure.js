const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const pages=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch(); let bad=0;
  for(const [w,sch] of [[1280,'light'],[1280,'dark'],[390,'light']]){
    const ctx=await b.newContext({viewport:{width:w,height:900},colorScheme:sch});
    for(const p of pages){
      const pg=await ctx.newPage();
      await pg.goto('file://'+EC+p+'.html'); await pg.evaluate(()=>document.fonts.ready);
      const r=await pg.evaluate((w)=>{
        const out={page:document.documentElement.scrollWidth,vw:innerWidth,tw:[],over:[]};
        document.querySelectorAll('.tabp .tw').forEach(tw=>{const t=tw.querySelector('table');out.tw.push([tw.scrollWidth,tw.clientWidth,t.scrollWidth,t.clientWidth])});
        if(w<=400){document.querySelectorAll('.tabp *').forEach(e=>{const r=e.getBoundingClientRect();if(r.right>innerWidth+1&&!e.closest('.tw')&&!e.closest('.steps'))out.over.push((e.className||e.tagName)+':'+Math.round(r.right))});out.over=out.over.slice(0,8)}
        return out;},w);
      const badtw=w>=1280&&r.tw.some(a=>a[0]>a[1]||a[2]>a[3]);
      const badpage=r.page>r.vw;
      if(badtw||badpage)bad++;
      console.log(w,sch,badtw||badpage?'BAD':'ok ',p.split('/')[1].slice(0,42),JSON.stringify(r));
      await pg.close();
    }
    await ctx.close();
  }
  await b.close();console.log('bad',bad);
})();
