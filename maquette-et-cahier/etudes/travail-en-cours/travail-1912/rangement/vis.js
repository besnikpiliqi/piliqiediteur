const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await p.goto('file://' + process.argv[2]);
  const r = await p.evaluate(() => {
    const out = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n; while ((n = w.nextNode())) { if (/[a-z-]+\.md/.test(n.textContent)) { let e = n.parentElement; const cs = getComputedStyle(e); let anc=[]; let x=e; while(x && x!==document.body){anc.push(x.tagName+(x.className?'.'+String(x.className).replace(/\s+/g,'.'):''));x=x.parentElement;} out.push({vis: e.offsetParent!==null && cs.visibility!=='hidden', y: e.getBoundingClientRect().top, anc: anc.slice(0,6).join(' < ')}); } }
    return { h: document.documentElement.scrollHeight, out };
  });
  console.log(JSON.stringify(r, null, 1)); await b.close();
})();
