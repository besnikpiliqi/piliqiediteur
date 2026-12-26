const { chromium } = require('playwright'); const path=require('path');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
(async()=>{const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
for(const n of process.argv.slice(2)){const c=await b.newContext({viewport:{width:1280,height:900},deviceScaleFactor:1,locale:'fr-FR'});const p=await c.newPage();await p.goto('file://'+EC+n);await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:path.join(__dirname,'vues',path.basename(n,'.html')+'.png'),fullPage:true});await c.close()}
await b.close()})()
