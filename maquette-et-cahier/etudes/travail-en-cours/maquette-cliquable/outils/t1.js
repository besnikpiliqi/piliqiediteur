const { chromium } = require('playwright');
const fs=require('fs');
const src = JSON.parse(fs.readFileSync(__dirname + '/sources.json'));
const n='N23.8-compte-de-la-societe-non-branche';
(async()=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1280,height:900},deviceScaleFactor:1,colorScheme:'light'});
 const p=await ctx.newPage();
 async function shot(url,mod,f){await p.goto(url);await p.addStyleTag({content:'aside.annotation,#essai-notes,.essai-retour{display:none!important}'});if(mod)await p.evaluate(mod);await p.screenshot({path:f,clip:{x:980,y:0,width:300,height:70}});}
 await shot('file://'+src[n],null,'t_o.png');
 await shot('file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/'+n+'.html',()=>{document.getElementById('essai-marques').remove()},'t_n.png');
 await shot('file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/'+n+'.html',()=>{document.getElementById('essai-marques').remove();document.querySelectorAll('[title]').forEach(e=>e.removeAttribute('title'))},'t_n2.png');
 await shot('file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/partie-23/'+n+'.html',()=>{document.getElementById('essai-marques').remove();document.querySelectorAll('.essai-hors').forEach(e=>e.classList.remove('essai-hors'))},'t_n3.png');
 await b.close();
})();
