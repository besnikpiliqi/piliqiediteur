const { chromium } = require('playwright');
const OUT = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26/relecture-finale/verif/essais/reagir/captures/';
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  const err = []; p.on('pageerror', e => err.push(String(e)));
  const res = [];
  // pages : partie 04 clients (r8), partie 03 société (r1), partie 15 cabinet
  const cas = [['04', 'E4.1-clients-exporter-importer-et-statut'], ['24', 'E24.4-menu-societe-abonnement'], ['15', 'R15.1-echanges-du-dossier'],['11','E11.1-tableau-de-bord-du-proprietaire'],['26','N26.20-clients-panneau-etablissement-vue-fontaine-admin'],['26','N26.20-clients-panneau-etablissement-vue-s-haddad-propr']];
  const man = await (await fetch('http://127.0.0.1:8765/manifeste.json')).json();
  for (const [nn, nom] of cas) {
    const i = man.parties[nn].pages.findIndex(x => x[0] === nom); if (i < 0) { res.push([nn, nom, 'absente']); continue; }
    await p.goto('http://127.0.0.1:8765/essai.html#p-' + nn + '-' + i); await p.waitForTimeout(1500);
    for (const da of ['umenu', 'notifs', 'palette']) {
      const bt = p.locator('[data-a="' + da + '"]').first();
      if (!(await bt.count())) { res.push([nn, nom, da, 'pas de bouton']); continue; }
      const essai = await bt.getAttribute('data-essai');
      await bt.click().catch(e => res.push([nn, nom, da, 'clic: ' + String(e).slice(0, 80)])); await p.waitForTimeout(900);
      const o = await p.evaluate(() => { const x = document.querySelector('.qr-entete'); if (!x) return null; const r = x.getBoundingClientRect(); return { cls: x.className, t: (x.innerText || '').slice(0, 120).replace(/\s+/g, ' '), top: Math.round(r.top), h: Math.round(r.height), vis: r.width > 0 && r.height > 0 }; });
      const bulle = await p.evaluate(() => { const c = document.getElementById('charge'); return c ? c.textContent : ''; });
      res.push([nn, nom, da, essai, o, bulle]);
      await p.screenshot({ path: OUT + nn + '-' + da + '.png' });
      await p.keyboard.press('Escape'); await p.waitForTimeout(200);
      const reste = await p.evaluate(() => !!document.querySelector('.qr-entete'));
      if (reste) res.push([nn, nom, da, 'Échap ne ferme pas']);
    }
  }
  console.log(JSON.stringify(res)); console.log('erreurs JS', err.length, err.slice(0, 3));
  await b.close();
})();
