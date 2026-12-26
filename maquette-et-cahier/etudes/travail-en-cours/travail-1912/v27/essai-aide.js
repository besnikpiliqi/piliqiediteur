// Aide du logiciel dans la maquette cliquable : menu du compte -> aide -> carte -> réponse -> « Ouvrir » ; recherche ; « En savoir plus » d'E6.11 ; le cabinet garde l'aide du site.
const {chromium}=require('playwright');const M=require('/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/publie-tout/manifeste.json');
const ad=(nn,p)=>{const i=M.parties[nn].pages.findIndex(x=>x[0]===p);if(i<0)throw Error('page absente '+nn+' '+p);return '#p-'+nn+'-'+i};
const ou=g=>{const m=(g.url().split('#')[1]||'').match(/^p-(.+)-(\d+)$/);return m?m[1]+':'+M.parties[m[1]].pages[+m[2]][0]:g.url()};
(async()=>{const b=await chromium.launch();const essai=async(nom,nn,p,fait)=>{const g=await b.newPage({viewport:{width:1280,height:900}}),er=[];g.on('pageerror',e=>er.push(e.message));const dit=[];
 try{await g.goto('http://127.0.0.1:8765/essai.html'+ad(nn,p));await g.waitForTimeout(3000);const f=g.frames().find(x=>x!==g.mainFrame())||g.mainFrame();await fait(g,f,x=>dit.push(x))}catch(z){dit.push('ÉCHEC '+z.message.split('\n')[0])}
 await g.screenshot({path:'/dev/shm/v27-'+nom+'.png'});console.log(nom,'|',dit.join(' | '),'|',er.length?'ERREURS '+er.join(';'):'0 erreur');await g.close()};
const aide=async(g,f,d)=>{await f.locator('a,button',{hasText:'Aide et contact'}).filter({visible:true}).first().click();await g.waitForTimeout(1500);d(ou(g));
 const c=f.locator('[data-rub]').filter({visible:true}).nth(4);const t=(await c.innerText()).split('\n')[0];await c.click();await g.waitForTimeout(300);
 const q=f.locator('#ai-rl summary').filter({visible:true});d('carte « '+t+' » : '+await q.count()+' questions');await q.first().click();await g.waitForTimeout(200);d('réponse '+(await f.locator('#ai-rl details[open]').count()));
 await f.locator('#ai-champ, input[type=search]').filter({visible:true}).first().fill('chèque impayé');await g.waitForTimeout(400);d('recherche : '+await f.locator('#ai-tl summary').filter({visible:true}).count());
 await f.locator('[data-ouvre]').filter({visible:true}).first().click({timeout:4000});await g.waitForTimeout(1500);d('ouvrir → '+ou(g))};
await Promise.all([essai('etablissement','26','E26.1-menu-du-compte-etablissement-ouvert',aide),essai('societe','26','E26.2-menu-du-compte-societe-ouvert',aide),
 essai('vendeur','26','N26.8-menu-compte-ouvert-vu-t-girard-vendeur-vincennes',async(g,f,d)=>{await f.locator('a,button',{hasText:'Aide et contact'}).filter({visible:true}).first().click();await g.waitForTimeout(1500);d(ou(g));d('cartes '+await f.locator('[data-rub]').filter({visible:true}).count())}),
 essai('bulle','06','E6.11-paiement-titres-restaurant-et-bulle',async(g,f,d)=>{const l=f.locator('a,button',{hasText:'En savoir plus'}).filter({visible:true}).first();await l.click({timeout:4000});await g.waitForTimeout(1500);d(ou(g));d('réponse ouverte '+(await f.locator('#ai-rl details[open] summary').innerText({timeout:4000})))})]);await b.close()})()
