const {chromium}=require('playwright');const fs=require('fs');
const S='/tmp/claude-0/s/776445562285/scratchpad',EC=S+'/maquette/maquette-et-cahier/en-cours';
const F=[...fs.readdirSync(S+'/is-societe/orig-18').map(f=>EC+'/images-module-18/'+f),...fs.readdirSync(EC+'/images-module-1d').filter(f=>f.startsWith('images-module-10-N10.12-')&&f.endsWith('.html')).map(f=>EC+'/images-module-1d/'+f)];
(async()=>{const b=await chromium.launch();for(const f of F)for(const w of [1280,390]){const pg=await b.newPage({viewport:{width:w,height:900}});const bad=[];pg.on('requestfailed',r=>bad.push(r.url().slice(0,80)));pg.on('pageerror',e=>bad.push(e.message));await pg.goto('file://'+f);await pg.waitForTimeout(400);
const n=f.split('/').pop().replace('.html','');
await pg.screenshot({path:'/dev/shm/is-cpt/'+n+'-'+w+'.png',fullPage:true});
const r=await pg.evaluate(()=>{const d=document.documentElement;const i=[...document.querySelectorAll('.fgrid input')];const m=document.querySelector('.main');return{page:[d.scrollWidth,d.clientWidth],main:m?[m.scrollWidth,m.clientWidth]:null,coupes:i.filter(e=>e.scrollWidth>e.clientWidth).map(e=>e.id),champs:i.map(e=>{const b=e.getBoundingClientRect();return e.id+':'+Math.round(b.x)+','+Math.round(b.y+scrollY)+','+Math.round(b.width)+(e.readOnly?'r':'')})}});
console.log(n.slice(0,60),w,JSON.stringify(r),bad.join(' '));
const c=await pg.$('.fgrid');if(c){const card=await c.evaluateHandle(e=>e.closest('.card'));await card.asElement().screenshot({path:'/dev/shm/is-cpt/card-'+n+'-'+w+'.png'})}
await pg.close()}await b.close()})();
