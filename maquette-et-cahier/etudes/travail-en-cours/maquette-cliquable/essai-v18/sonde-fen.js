const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const [w, hh] = process.argv[2].split('x').map(Number);
  const pg = await (await b.newContext({ viewport: { width: w, height: hh } })).newPage();
  for (const h of process.argv.slice(3)) {
    await pg.goto('http://127.0.0.1:8765/essai.html' + h);
    await pg.waitForFunction(x => location.hash === x && !document.querySelector('.parties') && !!document.getElementById('qr-bande') && !document.getElementById('charge'), h);
    await pg.waitForTimeout(300);
    const r = await pg.evaluate(() => {
      const nm = el => el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\s+/).join('.') : '') + (el.id ? '#' + el.id : '');
      const tous = [...document.querySelectorAll('.voile,.ov,.pile-m__voile')].filter(v => !v.matches('.modal-m>.ov'));
      const vs = tous.filter(v => !tous.some(w => w !== v && v.contains(w)));
      const v = vs[0]; const d = v.querySelector('[role="dialog"],[role="alertdialog"],.fenetre,.mod');
      const scr = [v, ...d.querySelectorAll('*')].filter(x => { const c = getComputedStyle(x); return /auto|scroll/.test(c.overflowY); }).map(x => ({ el: nm(x), sh: x.scrollHeight, ch: x.clientHeight, ob: getComputedStyle(x).overscrollBehaviorY }));
      const q = v.getBoundingClientRect(); const t = Math.max(q.top, 36), bt = Math.min(q.bottom, innerHeight);
      const pt = document.elementFromPoint(q.left + q.width / 2, (t + bt) / 2);
      const chain = []; for (let x = pt; x && x !== document.body; x = x.parentElement) { const c = getComputedStyle(x); chain.push(nm(x).slice(0, 50) + ' oy=' + c.overflowY + ' pe=' + c.pointerEvents + ' ta=' + c.touchAction); if (chain.length > 8) break; }
      return { voile: nm(v), dialog: nm(d), scr, chain };
    });
    console.log(h, JSON.stringify(r, null, 1));
  }
  await b.close();
})();
