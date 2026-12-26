// Images des écrans, sans les marques de la maquette : node saisir.js <liste.json> <dossier> (6 pages à la fois)
const {chromium}=require('playwright'),fs=require('fs');
const E='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const L=JSON.parse(fs.readFileSync(process.argv[2])),O=process.argv[3]; fs.mkdirSync(O,{recursive:true});
const CSS=`aside.annotation,[data-etiquette="Retiré"],.p21-tag,.etiq-aj{display:none!important}
:root body :is(.ajout,.ajout-col,.correction,tr.ajout-ligne,.p01-aj,.p21-col,.p24-ligne-aj,tr.p23-aj,.p23-ajl,.p01-aj-select,.fi-ta.corrige),:root body :is([style*="outline:2px dashed"],[style*="outline: 2px dashed"],[style*="outline:2px dotted"],[style*="outline: 2px dotted"]){outline:none!important}
:root body tr.p23-aj>td:first-child::before,:root body :is(.ajout,.ajout-col,.p01-aj)::before,:root body th.ajout-col::before,:root body table tr.ajout-ligne>td:first-child::before,:root body :is(.correction,li.ajout)::after{content:none!important;display:none!important}
:root body table tr.ajout-ligne>td{border-top-style:none!important}
:root body .ajout[style*="margin:20px 0 8px"]{margin:0!important}:root body .ajout[style*="margin:30px 6px 12px"]{margin:0 6px!important}:root body .ajout[style="margin-top:34px"]{margin-top:0!important}`;
(async()=>{const b=await chromium.launch({channel:'chromium',args:['--lang=fr-FR'],env:{...process.env,LANG:'fr_FR.UTF-8',LANGUAGE:'fr_FR:fr'}});
let i=0;const faits=[],rates=[];
async function un(){const pages={};
 while(i<L.length){const x=L[i++],w=x.largeur||1280;try{
  if(!pages[w]){const c=await b.newContext({viewport:{width:w,height:w===1280?860:800},deviceScaleFactor:w===390?2:1,colorScheme:'light',locale:'fr-FR',timezoneId:'Europe/Paris',reducedMotion:'reduce'});pages[w]=await c.newPage();pages[w].cdp=await c.newCDPSession(pages[w])}
  const p=pages[w];await p.goto('file://'+E+x.chemin,{waitUntil:'load'});await p.addStyleTag({content:CSS});await p.evaluate(()=>document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))));
  const m=await p.evaluate(()=>{const H=document.documentElement.scrollHeight,v=[...document.querySelectorAll('[role=dialog],[role=alertdialog],[aria-modal=true]')].filter(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return r.width>40&&r.height>40&&c.visibility!=='hidden'&&c.display!=='none'&&!e.closest('[hidden]')});
   const bas=v.length?Math.max(...v.map(e=>e.getBoundingClientRect().bottom)):0;return {H,bas,f:v.length}});
  const h=Math.min((+process.env.HMAX_SAISIE||7900),m.f?Math.min(m.H,Math.max(860,Math.ceil(m.bas)+40)):m.H);
  const s=await p.cdp.send('Page.captureScreenshot',{format:'png',optimizeForSpeed:true,captureBeyondViewport:true,clip:{x:0,y:0,width:w,height:h,scale:1}});
  fs.writeFileSync(O+'/'+x.id+'.png',Buffer.from(s.data,'base64'));faits.push({id:x.id,h,H:m.H,f:m.f})}catch(e){rates.push(x.chemin+' '+String(e.message).slice(0,120));}}}
await Promise.all(Array.from({length:6},un));await b.close();fs.writeFileSync(O+'/faits.json',JSON.stringify(faits));console.log('faits',faits.length,'ratés',rates.length,rates.slice(0,5).join('\n'),'coupés à (+process.env.HMAX_SAISIE||7900)',faits.filter(f=>f.H>(+process.env.HMAX_SAISIE||7900)&&!f.f).length)})()
