// Charges : les totaux de l'année en haut de la page (société, établissement, cabinet dans le dossier)
const { chromium } = require('playwright');
(async () => {
  const [file] = process.argv.slice(2);
  const b = await chromium.launch(), page = await b.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message));
  await page.goto('file://' + file); await page.waitForTimeout(300);
  const voir = (per, r) => page.evaluate(async ([per, r]) => {
    localStorage.clear(); S = initState(); S.tourOpen = false; await Pont.regarder(per); S.route[per] = r; render();
    const T = document.querySelector('main [data-totaux-de-l-annee]');
    if (!T) return null;
    const v = k => { const x = T.querySelector(`[data-total="${k}"] .v`); return x ? x.textContent.replace(/\s/g, ' ').trim() : null; };
    const premier = document.querySelector('main .fi-stack, main').querySelector('[data-totaux-de-l-annee], .pc-filt');
    return { an: T.dataset.totauxDeLAnnee, validees: v('validees'), tva: v('tva'), av: v('a_valider'), renv: v('renvoyees'), libelles: [...T.querySelectorAll('dt')].map(x => x.textContent), avantLesFiltres: !!premier && premier.matches('[data-totaux-de-l-annee]') };
  }, [per, r]);
  const t = (c, m) => (c ? ok : errs).push((c ? '' : 'ÉCHEC : ') + m);
  const cas = [
    ['jmorel', { v: 'fin', t: 'charges' }, 'société'],
    ['hperrin', { v: 'm', g: 'MTR', t: 'charges' }, 'établissement de Montreuil'],
    ['claire', { v: 'dos', d: '0641', t: 'charges' }, 'cabinet, dossier 0641'],
  ];
  for (const [per, r, nom] of cas) {
    const x = await voir(per, r);
    t(!!x, nom + ' : tuiles des totaux présentes');
    if (!x) continue;
    t(x.an === '2027' && /Charges validées en 2027/.test(x.libelles[0]), nom + ' : année 2027 (' + x.libelles.join(' / ') + ')');
    t(x.avantLesFiltres, nom + ' : les totaux sont en haut, avant les filtres');
    t(/€/.test(x.validees) && /€/.test(x.tva) && /^\d+$/.test(x.av) && /^\d+$/.test(x.renv), nom + ' : ' + [x.validees, x.tva, x.av, x.renv].join(' · '));
    if (per === 'hperrin') t(x.validees === '34 700,00 €' && x.tva === '6 940,00 €', 'Montreuil : 34 700,00 € validés, 6 940,00 € de TVA récupérée (' + x.validees + ', ' + x.tva + ')');
    if (per === 'claire') t(x.libelles[2] === 'À valider' && x.libelles[3] === 'Renvoyées à la société', 'cabinet : libellés du cabinet');
    if (per === 'jmorel') t(x.libelles[2] === 'À valider par le cabinet', 'société : libellés de la société');
  }
  console.log(ok.length + ' vérifications réussies');
  console.log(errs.length ? errs.join('\n') : 'aucune erreur');
  await b.close();
  process.exit(errs.length ? 1 : 0);
})();
