// Dresse la liste des écrans de la maquette telle qu'elle est aujourd'hui : pour chaque compte de la base de la démonstration
// (Demonstration.comptes()), connecté comme « Qui regarde » le fait, les écrans que son menu ouvre (titre de la page, route),
// et les comptes à qui chaque écran s'ouvre. Écrit ECRANS.md. Les images des écrans (une capture par écran et par taille) se
// reprennent avec outils/captures/shots.js ; ce générateur n'écrit que la liste, jamais une image.
//   node outils/ecrans.js piliqi-demo.html ..          (le 2e argument est le dossier maquette-et-cahier)
const fs = require('fs'), path = require('path');
const { ouvrirLaMaquette, parcourir } = require('./parcours');
(async () => {
  const [fichier, racine] = process.argv.slice(2);
  if (!fichier || !racine) { console.error('usage : node outils/ecrans.js piliqi-demo.html <dossier maquette-et-cahier>'); process.exit(2); }
  const { navigateur, page, erreurs } = await ouvrirLaMaquette(fichier);
  const { comptes } = await parcourir(page);
  const espaceDe = (c, route) => c.type_societe === 'cabinet' ? 'cabinet' : JSON.parse(route).v === 'm' ? 'etablissement' : 'societe';
  const ecrans = new Map();
  for (const c of comptes) for (const e of c.ecrans) {
    const r = JSON.parse(e.route), cle = JSON.stringify([r.v, r.t || '', r.v === 'm' ? '' : (r.x || ''), r.d || '']);
    const fiche = ecrans.get(cle) || { route: e.route, titre: e.titre, esp: espaceDe(c, e.route), ok: [], non: [] };
    (e.refus ? fiche.non : fiche.ok).push(c.cle);
    if (!fiche.titre && e.titre) fiche.titre = e.titre;
    ecrans.set(cle, fiche);
  }
  const ESP = [['etablissement', 'Espace établissement', 'app'], ['societe', 'Espace société', 'societe'], ['cabinet', 'Espace cabinet', 'cabinet']];
  const visibles = [...ecrans.values()].filter(e => e.ok.length > 0);
  const L = ['# Les écrans de la maquette', '',
    `${visibles.length} écrans, dans l’ordre des menus, trouvés en suivant le menu de chaque compte de la base de la démonstration (liste produite par \`maquette/outils/ecrans.js\`, sans image : les captures se refont avec \`maquette/outils/captures/shots.js\`).`, '',
    'La colonne « Accès » liste les comptes à qui l’écran s’ouvre par leur menu. Aux autres, il répond par la page « Page introuvable. » ou « n’est pas ouverte ».', '',
    '## Les comptes', '', '| Clé | Nom | Rôle | Société |', '| --- | --- | --- | --- |', ...comptes.map(c => `| \`${c.cle}\` | ${c.nom} | ${c.role_societe}${c.role_etablissement ? ' · ' + c.role_etablissement : ''} | ${c.societe} (${c.type_societe}) |`), ''];
  let n = 0;
  for (const [esp, titre, panneau] of ESP) {
    const E = visibles.filter(e => e.esp === esp);
    L.push(`## ${titre} (panneau \`${panneau}\` de PILIQI) · ${E.length} écrans`, '', '| N° | Titre affiché | Route | Accès |', '| --- | --- | --- | --- |',
      ...E.map(e => `| ${String(++n).padStart(3, '0')} | ${e.titre || '(sans titre)'} | \`${e.route}\` | ${e.ok.join(', ')} |`), '');
  }
  fs.writeFileSync(path.join(racine, 'ECRANS.md'), L.join('\n'));
  console.log(visibles.length + ' écrans, ' + comptes.length + ' comptes' + (erreurs.length ? ' · erreurs : ' + erreurs.slice(0, 5).join(' | ') : ' · aucune erreur'));
  await navigateur.close();
  process.exit(erreurs.length ? 1 : 0);
})();
