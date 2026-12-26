const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR']});
for(const f of process.argv.slice(2)){for(const w of [1280,390]){const p=await (await b.newContext({viewport:{width:w,height:900},locale:'fr-FR'})).newPage();await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>{const o=[];for(const e of document.querySelectorAll('body *')){const r=e.getBoundingClientRect();if(r.width>0&&r.right>innerWidth+1&&!e.closest('[inert],svg,.defile')){o.push([e.tagName,e.className&&e.className.baseVal===undefined?e.className:'',Math.round(r.left),Math.round(r.right),Math.round(r.width)]);if(o.length>3)break;}}
const t=document.querySelector('.tw');const i=t&&t.getBoundingClientRect();const fi=document.querySelector('.fi-ta');const cs=t&&getComputedStyle(t);const tb=t&&t.querySelector('table');
return {o,tw:i&&[i.left,i.right,cs.overflowX,t.scrollWidth,t.clientWidth],table:tb&&tb.getBoundingClientRect().width,cls:t&&t.className,modal:!!document.querySelector('#modal .ov'),ov:(()=>{const m=document.querySelector('#modal .ov');return m&&getComputedStyle(m).position})()}});
console.log(path.basename(f),w,JSON.stringify(r));}}
await b.close();})();
