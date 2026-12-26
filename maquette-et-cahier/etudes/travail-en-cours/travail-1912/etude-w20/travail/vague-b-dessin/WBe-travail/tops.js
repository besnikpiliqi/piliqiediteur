const {chromium}=require('playwright');
const fs=require('fs');
const EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/';
const d=JSON.parse(fs.readFileSync('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/lots/WBe.json'));
(async()=>{const b=await chromium.launch();const out={};
for(const w of [1280,390]){const p=await b.newPage({viewport:{width:w,height:900}});
 for(const e of d.pages_a_corriger){if(e.sorte==='index')continue;await p.goto('file://'+EC+e.chemin);
  const h=await p.evaluate(()=>{const a=document.querySelector('aside.annotation');return a?a.getBoundingClientRect().bottom+window.scrollY:0});
  (out[e.chemin]=out[e.chemin]||{})[w]=h;}
 await p.close();}
await b.close();fs.writeFileSync('tops.json',JSON.stringify(out));})();
