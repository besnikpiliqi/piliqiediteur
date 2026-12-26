const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const err=[];
for(const w of[1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});p.on('pageerror',e=>err.push(e.message));let req=0;await p.goto('file://'+__dirname+'/index.html');await p.waitForTimeout(400);p.on('request',()=>req++);
 await p.click('#barres button:nth-child(12)');const t1=await p.textContent('#titre');await p.click('#retour');await p.selectOption('#par','3');await p.click('#barres button:nth-child(4)');const t2=await p.textContent('#titre');await p.click('#barres button:nth-child(3)');await p.click('#retour');await p.click('#retour');await p.selectOption('#par','1');await p.check('#comp');
 const av=await p.getAttribute('#barres button:nth-child(12)','aria-label');await p.click('#vente button');await p.click('#rouvrir');const ap=await p.getAttribute('#barres button:nth-child(12)','aria-label');
 console.log(w,t1,'|',t2,'|',av,'->',ap,'| requêtes',req,'| clics',await p.textContent('#clics'),'| débord',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth));
 await p.screenshot({path:'/dev/shm/tot'+w+'.png',fullPage:true});}
console.log('erreurs',err);await b.close()})()
