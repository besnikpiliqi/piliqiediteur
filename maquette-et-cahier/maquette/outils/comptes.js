// Une page par compte de la maquette, telle que la base de la démonstration la donne aujourd'hui : son rôle, ses gestes
// (Autorisations.gestesDeLaSociete et gestesSurLEtablissement, ceux que le serveur accepte), son menu exact dans l'ordre,
// chaque écran que ce menu ouvre et les écrans de ses pairs qui lui sont refusés. Écrit COMPTES.md et modeles/comptes/<clé>.md
// (sans image : les captures se refont avec outils/captures/shots.js). Le texte de COMPTES.md écrit à la main reste ; seul son tableau est refait.
//   node outils/comptes.js piliqi-demo.html ..          (le 2e argument est le dossier maquette-et-cahier)
const fs = require('fs'), path = require('path');
const { ouvrirLaMaquette, parcourir } = require('./parcours');
(async () => {
  const [fichier, racine] = process.argv.slice(2);
  if (!fichier || !racine) { console.error('usage : node outils/comptes.js piliqi-demo.html <dossier maquette-et-cahier>'); process.exit(2); }
  const { navigateur, page, erreurs } = await ouvrirLaMaquette(fichier);
  const { comptes } = await parcourir(page);
  const dossier = path.join(racine, 'modeles', 'comptes');
  fs.mkdirSync(dossier, { recursive: true });
  for (const f of fs.readdirSync(dossier)) if (f.endsWith('.md')) fs.unlinkSync(path.join(dossier, f));
  const ESP = { cabinet: 'cabinet', entreprise: 'société et établissements' };
  for (const c of comptes) {
    const role = c.role_societe + (c.role_etablissement ? ' · ' + c.role_etablissement : '');
    const L = [`# ${c.nom} · ${role}`, '', `Compte \`${c.cle}\` de la maquette · espace ${ESP[c.type_societe] || c.type_societe} · société ${c.societe}. Dans la maquette : « Qui regarde » → ${c.nom}.`, '',
      '## Ses gestes', '', `- **Rôle dans la société** : ${c.role_societe}${c.role_etablissement ? ' · rôle d’établissement : ' + c.role_etablissement : ''}`,
      `- **Gestes de la société que le serveur lui accepte** : ${c.droits.societe.length ? c.droits.societe.join(', ') : 'aucun'}`];
    for (const e of c.droits.etablissements) L.push(`- **Gestes dans l’établissement ${e.code} (${e.nom})** : ${e.gestes.length ? e.gestes.join(', ') : 'aucun'}`);
    L.push('', '## Son menu, dans l’ordre', '');
    for (const m of c.menus) { L.push(`**${m.ou}**`, ''); let g = null; for (const x of m.items) { if (x.groupe !== g) { g = x.groupe; if (g) L.push(`- *${g}*`); } L.push(`${g ? '  ' : ''}- ${x.libelle}`); } L.push(''); }
    L.push('## Ses écrans, tels qu’il les voit', '');
    for (const e of c.ecrans) L.push(`### ${e.libelle}${e.titre && e.titre !== e.libelle ? ' — ' + e.titre : ''}`, '', `${e.ou}${e.groupe ? ' › ' + e.groupe : ''} · route \`${e.route}\`${e.refus ? ' · **refusé : ' + e.refus + '**' : ''}`, '');
    L.push('## Ce qui lui est refusé', '', c.refus.length ? 'Ces écrans de ses pairs répondent par une page de refus pour ce compte, et n’apparaissent pas dans son menu : ' + c.refus.map(r => `${r.titre} (${r.dit})`).join(' · ') + '.' : 'Rien, dans son espace.');
    fs.writeFileSync(path.join(dossier, c.cle + '.md'), L.join('\n') + '\n');
  }
  const T = ['| Compte | Nom | Rôle | Espace | Menu (entrées) | Écrans | Refusés | Page |', '| --- | --- | --- | --- | --- | --- | --- | --- |',
    ...comptes.map(c => `| \`${c.cle}\` | ${c.nom} | ${c.role_societe}${c.role_etablissement ? ' · ' + c.role_etablissement : ''} | ${ESP[c.type_societe] || c.type_societe} | ${c.menus.reduce((s, m) => s + m.items.length, 0)} | ${c.ecrans.length} | ${c.refus.length} | [ouvrir](modeles/comptes/${c.cle}.md) |`)];
  fs.writeFileSync(path.join(dossier, '_tableau.md'), T.join('\n') + '\n');
  // COMPTES.md : le texte écrit à la main reste ; seul le tableau « Les N comptes de la maquette » est refait d'après la base.
  const existant = path.join(racine, 'COMPTES.md');
  const ancien = fs.existsSync(existant) ? fs.readFileSync(existant, 'utf-8') : '# Les comptes : qui voit quoi, et pourquoi\n\n';
  const coupe = ancien.search(/^## Les \d+ comptes de la maquette/m);
  const tete = (coupe === -1 ? ancien.trimEnd() : ancien.slice(0, coupe).trimEnd()) + '\n\n';
  fs.writeFileSync(existant, tete + `## Les ${comptes.length} comptes de la maquette\n\nProduit par \`maquette/outils/comptes.js\` d'après la base de la démonstration (Demonstration.comptes()), sans image. « Écrans » : les écrans que le menu du compte ouvre. « Refusés » : les écrans de ses pairs qui lui répondent par une page de refus.\n\n` + T.join('\n') + '\n');
  console.log(comptes.length + ' comptes' + (erreurs.length ? ' · erreurs : ' + erreurs.slice(0, 5).join(' | ') : ' · aucune erreur'));
  await navigateur.close();
  process.exit(erreurs.length ? 1 : 0);
})();
