// Photographie la page d'accueil de sites publics. Usage : node capture.js DOSSIER nom=url …
const {chromium}=require('playwright'); const path=require('path');
const [d,...L]=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch(process.env.HTTPS_PROXY?{proxy:{server:process.env.HTTPS_PROXY}}:{});
  const un=async x=>{ const [n,u]=[x.slice(0,x.indexOf('=')),x.slice(x.indexOf('=')+1)];
    const c=await b.newContext({viewport:{width:1440,height:900},locale:'fr-FR',colorScheme:'light'}); const p=await c.newPage();
    try{
      const r=await p.goto(u,{waitUntil:'domcontentloaded',timeout:25000}); await p.waitForTimeout(3500);
      for(const t of [/^(tout refuser|refuser tout|refuser|continuer sans accepter|je refuse|non merci|reject all|decline|deny|only necessary|uniquement les cookies nécessaires|nécessaires uniquement).{0,12}$/i]){
        for(const f of p.frames()){ const e=f.getByRole('button',{name:t}).first(); if(await e.isVisible().catch(()=>0)){await e.click({timeout:2000}).catch(()=>{});break;} const l=f.getByText(t).first(); if(await l.isVisible().catch(()=>0)){await l.click({timeout:2000}).catch(()=>{});break;} } }
      await p.waitForTimeout(900);
      const h=await p.evaluate(()=>document.documentElement.scrollHeight);
      for(let y=0;y<Math.min(h,6500);y+=700){await p.mouse.wheel(0,700);await p.waitForTimeout(220);} await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(700);
      await p.screenshot({path:path.join(d,n+'-1.png')}); 
      await p.screenshot({path:path.join(d,n+'-tout.png'),fullPage:true,clip:{x:0,y:0,width:1440,height:Math.min(h,5400)}});
      console.log(n,r&&r.status(),await p.title(),h);
    }catch(e){console.log(n,'ÉCHEC',String(e.message).split('\n')[0].slice(0,140));}
    await c.close(); };
  const q=[...L]; await Promise.all([0,1,2,3].map(async()=>{while(q.length)await un(q.shift());})); await b.close();
})();
