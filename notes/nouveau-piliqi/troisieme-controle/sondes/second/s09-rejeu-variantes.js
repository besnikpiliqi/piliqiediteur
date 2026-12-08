/* F1 · Variantes du rejeu : auteur retiré, responsable devenu administrateur, administrateur privé de sa case, autre
   compte qui rejoue le jeton d'un autre, rejeu depuis un autre espace. Chaque fois : la réponse d'une demande neuve,
   rien d'écrit, jamais l'identifiant hors de la vue de l'auteur. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan } = require('./commun.js');
const CLE = 'piliqi-session';
async function comparer(p, nom, geste, donnees, jeton, sessionBrute, identifiant) {
  const photo = p.photo();
  p.stockage.setItem(CLE, sessionBrute);
  const neuve = await p.appeler(geste, donnees, { jeton: jetonNeuf() });
  p.stockage.setItem(CLE, sessionBrute);
  const rejeu = await p.appeler(geste, donnees, { jeton });
  montrer(`${nom} · neuve`, neuve.ok ? { ok: true } : neuve.refus);
  montrer(`${nom} · rejeu`, rejeu.ok ? { ok: true, rejoue: rejeu.rejoue } : rejeu.refus);
  if (neuve.ok) {
    verifier(`${nom} : demande neuve permise, le rejeu rend le résultat enregistré`, rejeu.ok && rejeu.rejoue);
  } else {
    verifier(`${nom} : le rejeu rend exactement la réponse de la demande neuve, rien d'écrit`, JSON.stringify(rejeu) === JSON.stringify(neuve) && p.photo() === photo);
    verifier(`${nom} : l'identifiant ne sort pas`, !JSON.stringify(rejeu).includes(identifiant));
  }
}
(async () => {
  /* 1. Le responsable retiré de la société (sa session est fermée) */
  {
    const p = await ouvrirUnePage({ session: 'R@A1' });
    const d = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'V un' };
    const J = jetonNeuf();
    const c = await p.appeler('compte.creer', d, { jeton: J });
    const s = p.stockage.getItem(CLE);
    p.connecter('P@societe');
    await p.appeler('compte.retirer', { compte: p.uuids.respA1 });
    await comparer(p, '1 auteur retiré', 'compte.creer', d, J, s, c.resultat.identifiant);
  }
  /* 2. Le responsable devenu administrateur de A1 (sa session du panneau de A1 tient encore) */
  {
    const p = await ouvrirUnePage({ session: 'R@A1' });
    const d = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'V deux' };
    const J = jetonNeuf();
    const c = await p.appeler('compte.creer', d, { jeton: J });
    const s = p.stockage.getItem(CLE);
    p.connecter('P@societe');
    const m = await p.appeler('compte.modifier', { compte: p.uuids.respA1, role: 'administrateur', tous: false, etablissements: [p.uuids.A1] });
    montrer('2 · respA1 devient administrateur de A1', m.ok);
    await comparer(p, '2 responsable devenu administrateur', 'compte.creer', d, J, s, c.resultat.identifiant);
  }
  /* 3. AT privé de « nommer les responsables » */
  {
    const p = await ouvrirUnePage({ session: 'P@societe' });
    await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
    p.connecter('AT@societe');
    const d = { role: 'responsable', etablissement: p.uuids.A2, nom: 'R trois' };
    const J = jetonNeuf();
    const c = await p.appeler('compte.creer', d, { jeton: J });
    const s = p.stockage.getItem(CLE);
    p.connecter('P@societe');
    await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: [] });
    await comparer(p, '3 administrateur privé de sa case', 'compte.creer', d, J, s, c.resultat.identifiant);
  }
  /* 4. Le vendeur de A1 (puis le responsable de A1) rejoue le jeton du propriétaire */
  {
    const p = await ouvrirUnePage({ session: 'P@societe' });
    const d = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'V quatre' };
    const J = jetonNeuf();
    const c = await p.appeler('compte.creer', d, { jeton: J });
    p.connecter('V@A1');
    await comparer(p, '4a le vendeur rejoue le jeton du propriétaire', 'compte.creer', d, J, p.stockage.getItem(CLE), c.resultat.identifiant);
    p.connecter('R@A1');
    const s = p.stockage.getItem(CLE);
    const r = await p.appeler('compte.creer', d, { jeton: J });
    montrer('4b le responsable rejoue le jeton du propriétaire', r.ok ? r : r.refus);
    verifier('4b : refus.jeton.autre_demande, sans l\'identifiant', !r.ok && r.refus.cle_message === 'refus.jeton.autre_demande' && !JSON.stringify(r).includes(c.resultat.identifiant));
    p.stockage.setItem(CLE, s);
  }
  /* 5. Le propriétaire rejoue, dans le panneau de A2 puis de A1, un jeton de l'espace de la société pour A1 */
  {
    const p = await ouvrirUnePage({ session: 'P@societe' });
    const d = { role: 'vendeur', etablissement: p.uuids.A1, nom: 'V cinq' };
    const J = jetonNeuf();
    const c = await p.appeler('compte.creer', d, { jeton: J });
    p.connecter('P@A2');
    await comparer(p, '5a propriétaire, panneau de A2', 'compte.creer', d, J, p.stockage.getItem(CLE), c.resultat.identifiant);
    p.connecter('P@A1');
    await comparer(p, '5b propriétaire, panneau de A1', 'compte.creer', d, J, p.stockage.getItem(CLE), c.resultat.identifiant);
  }
  /* 6. administrateur.creer rejoué par le propriétaire après que l'administrateur créé est devenu vendeur de A2 */
  {
    const p = await ouvrirUnePage({ session: 'P@societe' });
    const d = { nom: 'Ad six', tous: true };
    const J = jetonNeuf();
    const c = await p.appeler('administrateur.creer', d, { jeton: J });
    const m = await p.appeler('compte.modifier', { compte: c.resultat.uuid, role: 'vendeur', etablissement: p.uuids.A2 });
    montrer('6 · l\'administrateur créé devient vendeur de A2', m.ok ? m.ok : m.refus);
    const r = await p.appeler('administrateur.creer', d, { jeton: J });
    montrer('6 · rejeu par le propriétaire', r.ok ? { ok: true, rejoue: r.rejoue, resultat: r.resultat } : r.refus);
  }
  bilan();
})();
