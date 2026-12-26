const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const OUT = __dirname + '/';
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 1100 });
  await t.aller('claire', { v: 'dos', d: '0633', t: 'vach' });
  await t.clic('[data-a="cptm"][data-v="A"]');
  const snap = async nom => { await page.waitForTimeout(250); await page.screenshot({ path: OUT + 'modele-' + nom + '.png' }); console.log(nom, await page.evaluate(()=>{const m=document.querySelector('.modal, [role=dialog]'); return m? m.innerText.replace(/\s+/g,' ').slice(0,900):'(aucune)'})); };
  const fermer = async () => { await page.evaluate(() => closeModal()); await page.waitForTimeout(100); };
  const onglet = async v => { await t.clic('[data-a="cptf"][data-v="' + v + '"]'); };
  const ouvrirN = async (v, idx, nom) => {
    await onglet(v);
    const els = await page.$$('[data-a="cptvoir"]');
    console.log(nom, 'nb', els.length, await page.evaluate(()=>[...document.querySelectorAll('[data-a="cptvoir"]')].slice(0,12).map(e=>e.textContent).join(',')));
    await els[idx].click(); await t.attendre(); await snap(nom);
  };
  await ouvrirN('ventes', 0, 'tickets');
  const vc = await page.$('.modal [data-a="cptvoir"], [role=dialog] [data-a="cptvoir"]');
  if (vc) { await vc.click(); await t.attendre(); await snap('cloture'); }
  await fermer();
  await ouvrirN('ventes', 1, 'facture'); await fermer();
  await ouvrirN('avoirs', 0, 'avoir'); await fermer();
  await ouvrirN('achats', 0, 'achat'); await fermer();
  await ouvrirN('enc', 0, 'enc'); await fermer();
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
