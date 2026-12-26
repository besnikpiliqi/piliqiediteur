const { chromium } = require('/opt/node-tools/node_modules/playwright'); const path=require('path');
(async()=>{
  for (const [nom,opts] of [['defaut',{}],['capjs',{channel:'chromium',args:['--lang=fr-FR']}]]) {
    const b=await chromium.launch(opts);
    for (const f of process.argv.slice(2)) for (const scheme of ['light','dark']) {
      const p=await (await b.newContext({viewport:{width:390,height:900},deviceScaleFactor:2,colorScheme:scheme})).newPage();
      await p.goto('file://'+path.resolve(f)); await p.evaluate(()=>document.fonts.ready);
      await p.evaluate(async()=>{const h=document.documentElement.scrollHeight;for(let y=0;y<h;y+=500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,40));}window.scrollTo(0,0);});
      await p.waitForTimeout(900);
      console.log(nom,scheme,path.basename(path.dirname(f)),JSON.stringify(await p.evaluate(()=>({h:document.documentElement.scrollHeight,bande:document.querySelector('aside.annotation').getBoundingClientRect().height,inter:document.fonts.check('16px Inter')}))));
    }
    await b.close();
  }
})();
