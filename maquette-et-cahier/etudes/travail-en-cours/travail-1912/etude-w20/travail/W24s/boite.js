const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  await p.goto('file://' + path.resolve(process.argv[2]));
  const r = await p.evaluate(() => { const s = [...document.querySelectorAll('small')].find(e => e.textContent.trim() === 'Collaboratrice comptable' && e.previousElementSibling && e.previousElementSibling.textContent.includes('Inès')); const q = (s.closest('ul') || s).getBoundingClientRect(); return [q.left, q.top + scrollY, q.width, q.height]; });
  console.log(JSON.stringify(r)); await b.close(); })();
