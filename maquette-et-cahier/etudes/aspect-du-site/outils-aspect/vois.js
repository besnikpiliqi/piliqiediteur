// capture rapide d'une page du site : node vois.js <fichier.html> <largeur> <sortie.png> [clair|sombre] [haut max]
const {chromium}=require('/opt/node-tools/node_modules/playwright');
(async()=>{
 const [f,w,out,th,plage]=process.argv.slice(2); const [y0,y1]=(plage||'0:0').split(':').map(Number);
 const b=await chromium.launch(); const c=await b.newContext({viewport:{width:+w,height:900},colorScheme:th==='sombre'?'dark':'light',deviceScaleFactor:1});
 const p=await c.newPage(); await p.route(/^(?!file:)/,r=>r.abort());
 await p.goto('file://'+f); await p.waitForTimeout(300);
 const h=await p.evaluate(()=>document.documentElement.scrollHeight); console.log('hauteur',h,'largeur doc',await p.evaluate(()=>document.documentElement.scrollWidth));
 // fait défiler pour charger les images paresseuses
 await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=600){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}window.scrollTo(0,0)});
 await p.waitForTimeout(500);
 await p.screenshot({path:out,fullPage:true,clip:y1?{x:0,y:y0,width:+w,height:Math.min(y1,h)-y0}:undefined});
 await b.close();
})();
