const { chromium } = require('playwright');
(async () => {
  const B='http://127.0.0.1:8765/';
  const man = await (await fetch(B+'manifeste.json')).json();
  const b = await chromium.launch(); const p = await (await b.newContext({viewport:{width:1280,height:900}})).newPage();
  for (const [nn,nom] of [['14','N14.2-tva-ca3-notee-vue-expert-comptable-declare'],['03','N3.9-veille-et-mises-a-jour-vue-expert-comptable-declare'],['14','E14.1-menu-du-compte-expert-comptable-declare']]) {
    const i = man.parties[nn].pages.findIndex(x=>x[0]===nom);
    await p.goto(B+'page.html#p-'+nn+'-'+i); await p.waitForTimeout(2000);
    const r = await p.evaluate(() => {
      const el=[...document.querySelectorAll('.side a, .side button')].find(e=>e.textContent.trim()==='Impôts et taxes');
      if(!el) return 'introuvable';
      el.scrollIntoView({block:'center'});
      const q=el.getBoundingClientRect(); const x=q.left+q.width/2, y=q.top+q.height/2;
      const top=document.elementFromPoint(x,y);
      return {rect:[Math.round(q.left),Math.round(q.top),Math.round(q.width),Math.round(q.height)], dessus: top? (top.tagName+'.'+top.className+' :: '+top.textContent.trim().slice(0,60)):null, meme: el.contains(top)};
    });
    console.log(nom, JSON.stringify(r));
  }
  await b.close();
})();
