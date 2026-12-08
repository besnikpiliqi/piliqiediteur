// Gestes de l'espace de la société : chaque geste clique dans la page, puis on contrôle l'état et les erreurs.
const { chromium } = require('playwright');
(async () => {
  const file = process.argv[2];
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  const go = async (per, r) => { await page.evaluate(async ([per, r]) => { localStorage.clear(); await Pont.regarder(per); S.route[per] = r; S.tourOpen = false; closeModal(); render(); }, [per, r]); await page.waitForTimeout(120); };
  const click = async sel => { await page.click(sel); await page.waitForTimeout(150); };
  const fill = async (sel, v) => { await page.fill(sel, v); };
  const check = async (lab, fn) => { const v = await page.evaluate(fn); (v ? ok : errs).push(lab + (v ? '' : ' : ÉCHEC')); };
  const toast = () => page.evaluate(() => [...document.querySelectorAll('#toasts .toast')].map(t => t.innerText).join(' | '));

  // 1. créer un établissement : les quatre étapes, puis le geste du serveur
  await go('shaddad', { v: 'soc', t: 'etabs' });
  await click('[data-a=m1nouveau]');
  await click('label.tuile-sirene:has(input[value="00045"])');
  await check('nom proposé', () => document.querySelector('[name=nom]').value === 'Boutique Nation');
  for (const vers of [2, 3, 4]) await click('[data-a=m1etape][data-vers="' + vers + '"]');
  await click('[data-a=m1creer]'); await page.waitForFunction(() => !document.body.hasAttribute('data-occupe'));
  await check('établissement créé', () => Lire.ici('etablissements').some(e => e.siret.endsWith('00045') && S.route.shaddad.x === e.uuid) && ETABS['0641'].some(m => m[0] === Lire.parUuid('etablissements', S.route.shaddad.x).code));
  // 2. fermer puis rouvrir cet établissement : le mot de passe se redonne dans la fenêtre
  await click('.menu-gestes__bouton'); await click('[data-a=m1fermer]'); await click('#modal label:has(input[value=temporaire])'); await fill('#modal [name=mdp]', 'PILIQI-demo-2027'); await click('#modal button[type=submit]'); await page.waitForFunction(() => !document.body.hasAttribute('data-occupe'));
  await check('établissement fermé', () => Lire.parUuid('etablissements', S.route.shaddad.x).statut !== 'actif');
  await click('.menu-gestes__bouton'); await click('[data-a=m1rouvrir]'); await fill('#modal [name=mdp]', 'PILIQI-demo-2027'); await click('#modal button[type=submit]'); await page.waitForFunction(() => !document.body.hasAttribute('data-occupe'));
  await check('établissement rouvert', () => Lire.parUuid('etablissements', S.route.shaddad.x).statut === 'actif');
  // 3. créer un compte dans un établissement, puis lui redonner l'accès : la personne choisit son mot de passe
  await go('shaddad', { v: 'm', g: 'VIN', t: 'equipe' });
  await click('[data-a=m1comptenew]'); await fill('#modal [name=nom]', 'P. Nouvel'); await click('#modal button[type=submit]'); await page.waitForFunction(() => !document.body.hasAttribute('data-occupe'));
  await check('compte créé', () => Lire.ici('users').some(u => u.name === 'P. Nouvel' && u.mot_de_passe_est_l_identifiant === true));
  await click('.carte-membre[aria-label="P. Nouvel"] .menu-gestes__bouton'); await click('.carte-membre[aria-label="P. Nouvel"] [data-a=m1acces]');
  await click('#modal input[name=present][value="1"]'); await fill('#modal [name=nouveau_mdp]', 'Lumiere-2027'); await click('#modal button[type=submit]'); await page.waitForFunction(() => !document.body.hasAttribute('data-occupe'));
  await check('mot de passe choisi', () => Lire.ici('users').find(u => u.name === 'P. Nouvel').mot_de_passe_est_l_identifiant === false);
  // 4. l'administrateur ne voit aucun identifiant de connexion, dans la liste des comptes comme dans une fiche
  await go('lfontaine', { v: 'soc', t: 'roles' });
  await check('identifiants cachés (Comptes)', () => !/\b\d{8}\b/.test(document.querySelector('main').innerText));
  await go('lfontaine', { v: 'm', g: 'VIN', t: 'equipe' });
  await check('identifiants cachés (Équipe)', () => !/\b\d{8}\b/.test(document.querySelector('main').innerText));
  // 6. télécharger les documents
  await go('shaddad', { v: 's', t: 'dl' });
  await click('[data-a=dltout]'); await click('[data-a=dlgo]');
  await check('téléchargement prêt', () => (S.dlh['0641'] || []).length === 1);
  await click('[data-a=dlracc][data-k=ce_mois]');
  await check('raccourci', () => etatDL('0641').du === '2027-12-01');
  // 7. cabinet : enregistrer une sélection d’établissements, puis mettre fin au lien
  await go('shaddad', { v: 's', t: 'cab' });
  await click('input[name=portee][value=selection]');
  await click('input[name=etabs][value=PAR]'); await click('form[data-f=cabauth] ~ * button[type=submit], button[form=f-cabauth]');
  await check('autorisations du cabinet', () => S.Lauth['0641'].portee === 'selection' && S.Lauth['0641'].etabs.join() === 'PAR');
  await click('[data-a=cabfin]'); await click('#modal button[type=submit]');
  await check('lien terminé', () => S.L['0641'].st === 'autonome');
  await fill('[data-c=cabq]', 'atlan'); await page.dispatchEvent('[data-c=cabq]', 'change'); await page.waitForTimeout(150);
  await click('[data-a=cabdem]'); await click('#modal button[type=submit]');
  await check('demande envoyée', () => demandesEnvoyees('0641').length === 1);
  // 8. journal d'audit : les gestes y sont, la fiche s'ouvre
  await go('shaddad', { v: 'soc', t: 'audit' });
  await check('journal rempli', () => document.querySelectorAll('#journal-audit tbody tr').length > 8);
  await click('#journal-audit tbody tr:first-child [data-a=go]');
  await check('fiche de l’entrée', () => /Chaîne et conservation/.test(document.querySelector('main').innerText));
  // 9. droits : l'administrateur d'un seul établissement
  await go('lferrand', { v: 'soc', t: 'id' });
  await check('lferrand sans identité', () => /Accès refusé/.test(document.querySelector('main').innerText));
  await go('lferrand', { v: 'soc', t: 'etabs' });
  await check('lferrand ne crée pas d’établissement', () => !document.querySelector('[data-a=m1nouveau]') && /Établissements/.test(document.querySelector('main').innerText));
  await go('lfontaine', { v: 'soc', t: 'audit' });
  await check('journal réservé au propriétaire', () => /Accès refusé/.test(document.querySelector('main').innerText));
  console.log(ok.join('\n')); console.log(errs.length ? 'ERREURS\n' + errs.join('\n') : 'aucune erreur');
  await b.close();
})();
