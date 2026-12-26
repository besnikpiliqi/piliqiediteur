const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch(); const ctx=await b.newContext({viewport:{width:1280,height:900}}); const p=await ctx.newPage();
 await p.goto('file://'+process.argv[2]);
 const r=await p.evaluate(()=>{const pm=document.querySelector('.page-m1'); const o=[]; o.push(['page-m1',pm.getBoundingClientRect().width, getComputedStyle(pm).gridTemplateColumns, getComputedStyle(pm).justifyContent]);
  for(const c of pm.children){o.push([c.tagName+'.'+c.className, Math.round(c.getBoundingClientRect().width), getComputedStyle(c).justifySelf])} return o});
 console.log(JSON.stringify(r,null,0)); await b.close();})();
