const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'fr-FR' });
  const p = await ctx.newPage();
  const man = await (await fetch('http://127.0.0.1:8765/manifeste.json')).json();
  const nn='14', nom='R14.1-fenetre-encaissements-carte-troc-nantes';
  const i = man.parties[nn].pages.findIndex(x => x[0] === nom);
  await p.goto(`http://127.0.0.1:8765/page.html#p-${nn}-${i}`);
  await p.waitForTimeout(2500);
  const info = await p.evaluate(() => {
    const q = s => [...document.querySelectorAll(s)].map(e => (e.tagName + '.' + e.className + ' ' + (e.getAttribute('href')||'') + ' :: ' + e.textContent.trim().replace(/\s+/g,' ').slice(0,60)));
    return { a: q('a').slice(0, 25), dlg: q('[role=dialog]').slice(0,3), who: q('.who-t'), on: q('.side .on'), body: document.body.innerHTML.length };
  });
  console.log(JSON.stringify(info, null, 1));
  await b.close();
})();
