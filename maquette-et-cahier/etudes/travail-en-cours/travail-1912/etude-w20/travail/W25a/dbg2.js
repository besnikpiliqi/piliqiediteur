const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file://'+process.argv[2]);
const r=await p.evaluate(()=>{const e=document.querySelector('.fi-file input');const cs=getComputedStyle(e);
 const out=[];for(const ss of document.styleSheets){for(const r of ss.cssRules){if(r.selectorText&&e.matches(r.selectorText)&&/overflow/.test(r.cssText))out.push(r.cssText.slice(0,200))}}
 return [cs.overflowX,cs.textOverflow,e.scrollWidth,e.clientWidth,e.parentElement.className,out]});
console.log(JSON.stringify(r,null,1));await b.close()})();
