const { chromium } = require('playwright'); const path=require('path');
(async()=>{
  for (const [nom, opts] of [['shell',{}],['chromium',{channel:'chromium'}]]) {
    const b=await chromium.launch({...opts,args:['--lang=fr-FR'],env:{...process.env,LANG:'fr_FR.UTF-8',LANGUAGE:'fr_FR:fr'}});
    const ctx=await b.newContext({viewport:{width:700,height:80},locale:'fr-FR',timezoneId:'Europe/Paris'});
    const p=await ctx.newPage(); await p.goto('file://'+path.resolve('page.html'));
    console.log(nom, b.version(), await p.evaluate(()=>navigator.language+' '+navigator.languages.join(',')));
    await p.screenshot({path:'essai-'+nom+'.png'}); await b.close();
  }
})();
