// Captures en clair, 1280×900 et 390×844, page entière, quatre pages à la fois. node capture.js [filtre…]
const path = require('path'), fs = require('fs'), {execFile} = require('child_process');
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const ici = __dirname, pages = path.join(ici, 'pages'), images = path.join(ici, 'images'), tmp = '/dev/shm/essai-gratuit';
const py = (png, webp) => new Promise((ok, ko) => execFile('python3', ['-I', '-c',
  'import sys;from PIL import Image;Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2],"WEBP",quality=75)', png, webp],
  e => e ? ko(e) : ok()));
(async () => {
  fs.mkdirSync(images, {recursive: true}); fs.mkdirSync(tmp, {recursive: true});
  const filtres = process.argv.slice(2);
  const liste = fs.readdirSync(pages).filter(f => f.endsWith('.html') && (!filtres.length || filtres.some(x => f.includes(x))));
  const nav = await chromium.launch({args: ['--lang=fr-FR']});
  async function une(f) {
    for (const [w, h] of [[1280, 900], [390, 844]]) {
      const ctx = await nav.newContext({viewport: {width: w, height: h}, deviceScaleFactor: 2, colorScheme: 'light', locale: 'fr-FR'});
      const p = await ctx.newPage();
      const erreurs = [];
      p.on('pageerror', e => erreurs.push(e.message));
      await p.goto('file://' + path.join(pages, f));
      await p.evaluate(() => document.fonts.ready);
      const etat = await p.evaluate(() => {
        const dehors = [], fen = document.querySelector('.fenetre');
        let manque = 0;
        if (fen) {
          const r = fen.getBoundingClientRect();
          if (r.left < 0 || r.right > innerWidth + 1) dehors.push('fenêtre hors écran');
          for (const b of fen.querySelectorAll('.bouton,input,.liste-donnees b')) {
            const q = b.getBoundingClientRect();
            if (q.right > r.right + 1 || q.left < r.left - 1) dehors.push('dépasse : ' + (b.textContent || b.id).slice(0, 40));
          }
          manque = Math.max(0, r.height + 40 - innerHeight);
        }
        return {large: document.documentElement.scrollWidth - document.documentElement.clientWidth, manque, dehors};
      });
      if (etat.manque) await p.setViewportSize({width: w, height: h + Math.ceil(etat.manque)});
      const nom = f.replace(/\.html$/, '') + '-clair-' + w, png = path.join(tmp, nom + '.png');
      await p.screenshot({path: png, fullPage: true});
      await py(png, path.join(images, nom + '.webp'));
      fs.unlinkSync(png);
      console.log(nom, 'côté=' + etat.large, etat.dehors.join(' | '), erreurs.join(' | '));
      await ctx.close();
    }
  }
  let i = 0;
  await Promise.all([0, 1, 2, 3].map(async () => { while (i < liste.length) await une(liste[i++]); }));
  await nav.close();
})();
