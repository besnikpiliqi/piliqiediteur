// Gestes de l'espace de la société : chaque geste clique dans la page, puis on contrôle l'état et les erreurs.
const { chromium } = require('playwright');
(async () => {
  const file = process.argv[2];
  const b = await chromium.launch(); const page = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [], ok = [];
  page.on('pageerror', e => errs.push('pageerror: ' + e.message)); page.on('console', m => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
  await page.goto('file://' + file); await page.waitForTimeout(400);
  const go = async (per, r) => { await page.evaluate(([per, r]) => { localStorage.clear(); S.per = per; S.route[per] = r; S.tourOpen = false; closeModal(); render(); }, [per, r]); await page.waitForTimeout(120); };
  const click = async sel => { await page.click(sel); await page.waitForTimeout(150); };
  const fill = async (sel, v) => { await page.fill(sel, v); };
  const check = async (lab, fn) => { const v = await page.evaluate(fn); (v ? ok : errs).push(lab + (v ? '' : ' : ÉCHEC')); };
  const toast = () => page.evaluate(() => [...document.querySelectorAll('#toasts .toast')].map(t => t.innerText).join(' | '));

  // 1. créer un établissement
  await go('shaddad', { v: 'soc', t: 'etabs', x: 'new' });
  await click('input[value="00045"]');
  await check('nom proposé', () => document.querySelector('[name=nom]').value === 'Boutique Nation');
  await click('form[data-f=etabnew] button[type=submit]');
  await check('établissement créé', () => (S.etabx['0641'] || []).some(m => m.nic === '00045') && S.route.shaddad.x && ETABS['0641'].some(m => m[0] === S.route.shaddad.x));
  // 2. fermer puis rouvrir cet établissement
  await click('[data-a=etabferme]'); await click('#modal input[value=temporaire]'); await fill('#modal [name=mdp]', 'x'); await click('#modal button[type=submit]');
  await check('établissement fermé', () => etabFiche('0641', S.route.shaddad.x).ferme === 'temporaire');
  await click('[data-a=etabrouvre]'); await fill('#modal [name=mdp]', 'x'); await click('#modal button[type=submit]');
  await check('établissement rouvert', () => !etabFiche('0641', S.route.shaddad.x).ferme);
  // 3. créer un membre, la personne choisit son mot de passe
  await go('shaddad', { v: 'soc', t: 'roles' });
  await click('[data-a=memcree]'); await page.selectOption('#modal [name=mg]', 'VIN'); await fill('#modal [name=n]', 'P. Nouvel'); await click('#modal button[type=submit]');
  await check('compte créé', () => membres('0641').some(m => m.n === 'P. Nouvel' && m.mg === 'VIN'));
  await click('#modal input[value=present]'); await fill('#modal [name=mdp1]', 'Lumiere-2027'); await fill('#modal [name=mdp2]', 'Lumiere-2027'); await click('#modal button[type=submit]');
  await check('mot de passe choisi', () => membres('0641').find(m => m.n === 'P. Nouvel').mdpId === false);
  // 4. garder la nomination de K. Benali
  await go('shaddad', { v: 'soc', t: 'roles', x: 'm41e' });
  await click('[data-a=nomgarde]'); await click('#modal button[type=submit]');
  await check('nomination gardée', () => membres('0641').find(m => m.id === 'm41e').nomGardee === true);
  // 5. l'administrateur affiche un identifiant (audité) et ne voit pas les autres
  await go('lfontaine', { v: 'soc', t: 'roles', x: 'm41f' });
  await check('identifiant caché', () => !document.querySelector('main').innerText.includes('31872064'));
  await click('[data-a=memident]'); await click('#modal button[type=submit]');
  ok.push('toast : ' + await toast());
  await check('audit de l’affichage', () => (S.aud['0641'] || []).some(a => a.action === 'Identifiant affiché'));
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
  await check('lferrand ne crée pas d’établissement', () => !/Créer un établissement/.test(document.querySelector('header.fi-hd').innerText));
  await go('lfontaine', { v: 'soc', t: 'audit' });
  await check('journal réservé au propriétaire', () => /Accès refusé/.test(document.querySelector('main').innerText));
  console.log(ok.join('\n')); console.log(errs.length ? 'ERREURS\n' + errs.join('\n') : 'aucune erreur');
  await b.close();
})();
