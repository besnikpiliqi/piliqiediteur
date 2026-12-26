const { chromium } = require('playwright');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const injecte = process.argv[2]==='essai';
(async()=>{
  const b=await chromium.launch({args:['--lang=fr-FR']});
  for(const [w,scheme] of [[1280,'light'],[390,'dark'],[1280,'dark'],[390,'light']]){
    const p=await b.newPage({viewport:{width:w,height:w===390?844:800},locale:'fr-FR',colorScheme:scheme});
    for(const d of ['images-remises-p1-p2/','images-module-1d/images-remises-p1-p2-']){
      for(const n of ['PR4-retirer-ce-navigateur','PR4-retirer-deja-retire','PR4-retirer']){
        await p.goto('file://'+EC+d+n+'.html'); await p.waitForTimeout(300);
        if(injecte && d==='images-remises-p1-p2/') await p.addStyleTag({content:'.annotation{position:relative;z-index:80}'});
        const r=await p.evaluate(()=>{
          const a=document.querySelector('.annotation').getBoundingClientRect();
          const m=document.querySelector('#modal .mod').getBoundingClientRect();
          let sous=0,tot=0; const vus={};
          for(let i=1;i<10;i++)for(let j=1;j<6;j++){
            const x=a.left+a.width*i/10, y=a.top+a.height*j/6;
            if(y>=window.innerHeight) continue;
            const e=document.elementFromPoint(x,y); tot++;
            const dans=e&&e.closest('.annotation'); if(dans) sous++; else vus[e&&(e.className.baseVal??e.className)]=1;
          }
          return {bandeDevant:sous+'/'+tot,autres:Object.keys(vus),basBande:Math.round(a.bottom),hautFenetre:Math.round(m.top)};
        });
        console.log(w,scheme,d.includes('1d')?'1d':'remises',n,JSON.stringify(r));
      }
    }
    await p.close();
  }
  await b.close();
})();
