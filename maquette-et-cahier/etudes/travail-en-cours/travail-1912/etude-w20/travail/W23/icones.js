const { ouvrir } = require('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette/tests/m1-outils');
const fs=require('fs');
(async()=>{ const t=await ouvrir('/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette/piliqi-demo.html'); const {page}=t;
 const r=await page.evaluate(()=>{const o={}; for(const n of ['receipt','truck','refund','banknotes','calc','mail','check','warn','checkc','alert','paper','inbox']) o[n]=hi(n,20); return o;});
 fs.writeFileSync(__dirname+'/icones.json',JSON.stringify(r,null,1)); await t.fermer();})();
