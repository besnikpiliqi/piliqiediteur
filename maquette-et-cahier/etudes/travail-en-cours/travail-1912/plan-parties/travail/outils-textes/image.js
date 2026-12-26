const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({env:{...process.env,LANGUAGE:'fr_FR',LANG:'fr_FR.UTF-8'}});
const c=await b.newContext({viewport:{width:1280,height:900},deviceScaleFactor:2,colorScheme:'light',locale:'fr-FR'});const g=await c.newPage();
await g.goto('file:///tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/images-module-05/N5.9-carte-achats-a-verifier.html');
const k=g.locator('[data-chiffre="tva"]').first();await k.evaluate(e=>scrollBy(0,e.getBoundingClientRect().top-200));
console.log(await g.evaluate(()=>[...document.querySelectorAll('.pg-ch .v')].map(e=>Math.round(e.getBoundingClientRect().top*10)/10)));
await g.screenshot({path:'/dev/shm/ed/vue/f.png',clip:{x:300,y:185,width:960,height:150}});
await k.locator('summary').click();await g.screenshot({path:'/dev/shm/ed/vue/o.png',clip:{x:300,y:185,width:960,height:270}});await b.close();})();
