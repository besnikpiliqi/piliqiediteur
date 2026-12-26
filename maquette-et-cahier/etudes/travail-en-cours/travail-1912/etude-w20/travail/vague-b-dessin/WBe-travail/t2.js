const {chromium}=require('playwright');
const A='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-b-dessin/avant/WBe/images-module-1d__images-module-25-E25.3-societe-revoquee.html';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:900},colorScheme:'dark'});await p.goto('file://'+A);
await p.addStyleTag({content:'aside.annotation{display:none}'});await p.screenshot({path:'vues/avant-e253.png',clip:{x:0,y:0,width:390,height:520},fullPage:true});await b.close();})();
