/* Nouvelle fuite possible · outils.ecritsParLaDemande (rejeu d'un administrateur) : deux administrateurs envoient la
   même demande (même empreinte) avec deux jetons ; chacun ne retrouve que le compte de sa demande ; un autre compte
   qui rejoue le jeton d'un autre reçoit refus.jeton.autre_demande, sans rien de la demande. Et la forme brute des
   références json du journal d'audit (etablissement, portee), pour juger leur projection. */
'use strict';
const { ouvrirUnePage, jetonNeuf, montrer, verifier, bilan, simple, INSTANT_DU_MONDE } = require('./commun.js');
const CLE = 'piliqi-session';
(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  await p.appeler('autorisations.cocher', { compte: p.uuids.adminTousA, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
  const r2 = await p.appeler('autorisations.cocher', { compte: p.uuids.adminDeuxA, etablissement: p.uuids.A1, autorisations: ['client.view'], autorisations_societe: ['societe.responsables.nommer'] });
  montrer('P coche « nommer » à adminDeuxA', r2.ok ? 'ok' : r2.refus);
  const sessionDe = (nom, espace) => {
    const compte = p.page.__base.moteur().un('users', p.ids[nom]);
    return JSON.stringify(p.page.__base.sessions.nouvelle(compte, { espace, etablissementId: null, deuxFacteursLe: INSTANT_DU_MONDE, connecteLe: INSTANT_DU_MONDE }));
  };
  const sAT = sessionDe('adminTousA', 'societe');
  const sAD = sessionDe('adminDeuxA', 'societe');
  const d = { role: 'responsable', etablissement: p.uuids.A1, nom: 'Même Nom' };
  const J1 = jetonNeuf();
  const J2 = jetonNeuf();
  p.stockage.setItem(CLE, sAT);
  const c1 = await p.appeler('compte.creer', d, { jeton: J1 });
  p.stockage.setItem(CLE, sAD);
  const c2 = await p.appeler('compte.creer', d, { jeton: J2 });
  montrer('créations', [c1.ok ? c1.resultat.identifiant : c1.refus, c2.ok ? c2.resultat.identifiant : c2.refus]);
  const photo = p.photo();
  p.stockage.setItem(CLE, sAT);
  const r1 = await p.appeler('compte.creer', d, { jeton: J1 });
  p.stockage.setItem(CLE, sAD);
  const rr2 = await p.appeler('compte.creer', d, { jeton: J2 });
  p.stockage.setItem(CLE, sAD);
  const croise = await p.appeler('compte.creer', d, { jeton: J1 });
  verifier('AT retrouve son compte et son identifiant', r1.ok && r1.resultat.uuid === c1.resultat.uuid && r1.resultat.identifiant === c1.resultat.identifiant);
  verifier('adminDeuxA retrouve son compte et son identifiant', rr2.ok && rr2.resultat.uuid === c2.resultat.uuid && rr2.resultat.identifiant === c2.resultat.identifiant);
  verifier('adminDeuxA rejoue le jeton d\'AT : refus.jeton.autre_demande, sans rien de la demande d\'AT', !croise.ok && croise.refus.cle_message === 'refus.jeton.autre_demande' && !JSON.stringify(croise).includes(c1.resultat.identifiant), croise);
  verifier('rien d\'écrit par les rejeux', p.photo() === photo);
  /* Le jeton d'AT rejoué par le propriétaire de la société B (même jeton, même contenu impossible : autre établissement) */
  p.connecter('PV@societe');
  const autreSociete = await p.appeler('compte.creer', d, { jeton: J1 });
  verifier('PV (société B) avec le jeton d\'AT : A1 introuvable, rien de la demande d\'AT', !autreSociete.ok && autreSociete.refus.cle_message === 'page.introuvable', autreSociete);
  /* La forme brute des références json du journal d'audit */
  p.connecter('P@societe');
  await p.appeler('administrateur.portee', { compte: p.uuids.adminSelA, tous: false, etablissements: [p.uuids.A1, p.uuids.A2] });
  const brut = simple(p.moteur().lignes('journal_audit')).filter((l) => l.nouvelles_valeurs && (l.nouvelles_valeurs.portee !== undefined || l.nouvelles_valeurs.etablissement !== undefined)).slice(-2);
  montrer('journal_audit brut (portee, etablissement)', brut.map((l) => ({ action: l.action, anciennes: l.anciennes_valeurs, nouvelles: l.nouvelles_valeurs })));
  const lu = simple(p.page.Lire.ici('journal_audit')).filter((l) => l.nouvelles_valeurs && l.nouvelles_valeurs.portee !== undefined).slice(-1);
  montrer('journal_audit lu par P (Lire)', lu.map((l) => ({ anciennes: l.anciennes_valeurs, nouvelles: l.nouvelles_valeurs })));
  bilan();
})();
