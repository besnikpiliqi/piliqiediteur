const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const D=process.argv[2],O='/dev/shm/t/v/';fs.mkdirSync(O,{recursive:true});
const T={'.html':'text/html; charset=utf-8','.json':'application/json','.webp':'image/webp'};
const s=http.createServer((q,r)=>{const f=path.join(D,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));if(!f.startsWith(D)||!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[path.extname(f)]||'text/plain'});fs.createReadStream(f).pipe(r)}).listen(0,async()=>{
const u='http://127.0.0.1:'+s.address().port+'/';const b=await chromium.launch({channel:'chromium'});const err=[];
const n=process.argv[3]||'n-45';const th=process.argv[4];
for(const [nom,w,h,schema] of [['pc',1280,900,'light'],['tel',390,844,'light'],['nuit',1280,900,'dark']]){const c=await b.newContext({viewport:{width:w,height:h},colorScheme:schema,deviceScaleFactor:1,hasTouch:w<500,isMobile:w<500});const p=await c.newPage();p.on('pageerror',e=>err.push(e.message));p.on('console',m=>m.type()==='error'&&err.push(m.text()));p.on('requestfailed',r=>err.push('échec '+r.url()));
 await p.goto(u);await p.waitForSelector('.t');await p.waitForTimeout(500);await p.screenshot({path:O+nom+'-accueil.png'});const larg=()=>p.evaluate(()=>document.documentElement.scrollWidth);const L=[await larg()];
 await p.locator('.t').nth(th?+th:3).click();await p.waitForSelector('.e');await p.waitForTimeout(900);await p.screenshot({path:O+nom+'-theme.png'});L.push(await larg());
 const q=p.locator('.e .b').first();if(await q.count()){await q.scrollIntoViewIfNeeded();await q.click();await p.waitForTimeout(900);await p.screenshot({path:O+nom+'-vues.png'});L.push(await larg())}
 await p.locator('.im').first().click();await p.waitForTimeout(900);await p.screenshot({path:O+nom+'-grand.png'});await p.keyboard.press('ArrowRight');await p.waitForTimeout(300);await p.locator('#fe').click();
 await p.fill('#cherche','45');await p.waitForTimeout(500);await p.screenshot({path:O+nom+'-cherche.png'});L.push(await larg());console.log(nom,'largeurs',L.join(' '))}
console.log('erreurs',err.length,err.slice(0,5).join(' | '));await b.close();s.close();process.exit()});
