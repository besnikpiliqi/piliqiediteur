// Poids, requêtes, polices, LCP et CLS de chaque page. Usage : node mesure-poids.js <racine à servir> <préfixe URL> <sortie.json> [pages...]
'use strict';
const fs = require('fs'), http = require('http'), path = require('path'), zlib = require('zlib');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const [racine, prefixe, sortie, ...pages] = process.argv.slice(2);
const TYPES = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.webp': 'image/webp', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.png': 'image/png' };
const srv = http.createServer((q, r) => {
  const p = path.join(racine, decodeURIComponent(q.url.split('?')[0]));
  if (!p.startsWith(racine) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'content-type': TYPES[path.extname(p)] || 'application/octet-stream' }); r.end(fs.readFileSync(p));
});
const OBS = `(()=>{const m={lcp:0,s:[]};window.__m=m;new PerformanceObserver(l=>{for(const e of l.getEntries())m.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)m.s.push(e.value)}).observe({type:'layout-shift',buffered:true});})()`;
(async () => {
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const port = srv.address().port;
  const b = await chromium.launch();
  const res = {};
  const liste = pages.length ? pages : fs.readdirSync(path.join(racine, prefixe)).filter(f => /^SP\d+.*\.html$/.test(f)).map(f => f.slice(0, -5));
  for (const nom of liste) {
    res[nom] = {};
    for (const [prof, w, mobile, thr] of [['ordinateur', 1280, false, false], ['telephone', 390, true, true]]) {
      const ctx = await b.newContext({ viewport: { width: w, height: mobile ? 844 : 800 }, isMobile: mobile, hasTouch: mobile, deviceScaleFactor: 1 });
      await ctx.addInitScript(OBS);
      const p = await ctx.newPage(); const cdp = await ctx.newCDPSession(p);
      await cdp.send('Network.enable');
      if (thr) { await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: Math.round(1638.4 * 1024 / 8), uploadThroughput: Math.round(750 * 1024 / 8) }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); }
      const reqs = new Map();
      cdp.on('Network.requestWillBeSent', e => { reqs.set(e.requestId, { url: e.request.url, type: e.type, oct: 0 }); });
      cdp.on('Network.loadingFinished', e => { const r = reqs.get(e.requestId); if (r) r.oct = e.encodedDataLength; });
      await p.goto(`http://127.0.0.1:${port}/${prefixe}/${nom}.html`, { waitUntil: 'load' });
      await p.waitForTimeout(1500);
      const m = await p.evaluate(() => ({ lcp: Math.round(window.__m.lcp), cls: Math.round(window.__m.s.reduce((a, c) => a + c, 0) * 1000) / 1000, polices: [...document.fonts].filter(f => f.status === 'loaded').length, hauteur: document.documentElement.scrollHeight }));
      const L = [...reqs.values()].filter(r => !r.url.startsWith('data:'));
      const html = fs.readFileSync(path.join(racine, prefixe, nom + '.html'));
      res[nom][prof] = { requetes: L.length, octets: L.reduce((a, r) => a + r.oct, 0), autresSites: L.filter(r => !r.url.startsWith(`http://127.0.0.1:${port}`)).length, htmlGzip: zlib.gzipSync(html, { level: 9 }).length, ...m };
      await ctx.close();
    }
    console.log(nom, JSON.stringify(res[nom]));
  }
  fs.writeFileSync(sortie, JSON.stringify(res, null, 1));
  await b.close(); srv.close();
})();
