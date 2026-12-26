const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  for (const [cle, d, m] of [['claire','0633','cab'],['claire','0641','cab'],['shaddad','0641','soc']]) {
    try {
    await t.aller(cle, m === 'cab' ? { v: 'dos', d, t: 'charges' } : { v: 'fin', t: 'charges' });
    const r = await page.evaluate(([d, m]) => {
      const A_ = accesCh(d, m), f = filtresCh(d);
      const L = chargesVues(d, A_, f, true);
      const g = {};
      L.forEach(x => { const k = x.ty + '|' + x.ym; (g[k] = g[k] || []).push(x.st); });
      return Object.entries(g).filter(([k, v]) => v.length > 1).map(([k, v]) => k + ' ' + v.join(','));
    }, [d, m]);
    console.log(cle, d, r.length, r.slice(0, 60).join('\n'));
    } catch (e) { console.log(cle, d, 'ERR', e.message.slice(0,200)); }
  }
  await t.fermer();
})();
