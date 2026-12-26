const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:900}});
await p.goto('file:///tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/1/sortie/A-etablissements.html');
const t=await p.locator('a[href="A-creation-etape-1.html"]').evaluateAll(es=>es.map(e=>[e.innerText,e.offsetParent!==null]));console.log(JSON.stringify(t));await b.close()})();
