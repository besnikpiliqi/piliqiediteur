// Captures des pages rangées : clair et sombre, 1280 et 390, une image par page, en morceaux au-delà de 16 000 px. NODE_PATH=… node captures.js SORTIE
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';const O=process.argv[2];
const L=[...fs.readdirSync(E+'site-public').filter(f=>/^SP.*\.html$/.test(f)&&!f.startsWith('SP12')).map(f=>'site-public/'+f),...fs.readdirSync(E+'images-module-2b').filter(f=>/^N(9|1[0-2])-.*\.html$/.test(f)).map(f=>'images-module-2b/'+f)];
(async()=>{const b=await chromium.launch();const T=[];for(const f of L)for(const s of ['light','dark'])for(const w of [1280,390])T.push([f,s,w]);
const un=async()=>{let t;while(t=T.shift()){const [f,s,w]=t;const c=await b.newContext({viewport:{width:w,height:w>400?900:844},colorScheme:s,reducedMotion:'reduce'});const p=await c.newPage();await p.goto('file://'+E+f);await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager')});await p.waitForTimeout(700);
const h=await p.evaluate(()=>document.documentElement.scrollHeight);await p.screenshot({path:`${O}/${f.replace('/','@').replace('.html','')}-${s=='light'?'clair':'sombre'}-${w}.png`,fullPage:true});if(h>16000)console.log(f,w,h);await c.close()}};
await Promise.all([un(),un(),un(),un()]);await b.close()})()
