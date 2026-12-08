/* Contrôle du correctif 53bc2739 · LP-01 et Lire : mot_de_passe_est_l_identifiant (« vue de l'équipe »).
   Règle (comptes-et-equipe.md) : son profil le rappelle au compte lui-même ; la liste de l'équipe l'indique au
   propriétaire et, pour un vendeur ou un observateur, au responsable de son établissement. Attendu calculé ici d'après
   la règle, sur les tables brutes, sans le code de lire.js : non nul seulement pour le compte lui-même, le propriétaire
   de sa société, ou, dans le panneau d'un établissement, son responsable quand le compte y est vendeur ou observateur.
   a. Chaque type de session × chaque compte qu'il lit (Lire.ici et Lire.parUuid), état mis à vrai partout où il peut
      l'être ; LP-01 (seul le propriétaire).
   b. Un lecteur suspendu, puis retiré ; un responsable qui lit un vendeur suspendu.
   c. Le mémo d'un appel : deux appels de suite sous deux sessions différentes ; le filtre et ou ne servent pas d'oracle.
   Usage : node c07-vue-de-l-equipe.js <copie>/maquette-et-cahier/maquette */
'use strict';
const { ouvrirUnePage, montrer, verifier, bilan, simple, SESSIONS } = require('./originales/commun.js');

(async () => {
  const p = await ouvrirUnePage({ session: 'P@societe' });
  const m = () => p.moteur();
  /* Tout compte qui peut l'avoir reçoit l'identifiant pour mot de passe (pas le propriétaire, l'expert-comptable ni un membre du cabinet). */
  m().transaction((tx) => {
    tx.lire('users').filter((u) => !['proprietaire', 'expert_comptable', 'membre_cabinet'].includes(u.role_societe))
      .forEach((u) => tx.modifier('users', u.id, { mot_de_passe_est_l_identifiant: true }));
  });
  const roleDans = (userId, etablissementId) => {
    const aff = m().lire('affectations', (a) => a.user_id === userId && a.etablissement_id === etablissementId)[0];
    return aff === undefined ? null : aff.role;
  };
  const attendu = (type, cible) => {
    const [nom, espace, etab] = SESSIONS[type];
    const lecteur = m().un('users', p.ids[nom]);
    if (cible.id === lecteur.id) {
      return true;
    }
    if (lecteur.role_societe === 'proprietaire' && cible.societe_id === lecteur.societe_id) {
      return true;
    }
    if (espace === 'etablissement' && lecteur.role_societe === 'membre' && roleDans(lecteur.id, p.ids[etab]) === 'responsable'
      && cible.role_societe === 'membre' && ['vendeur', 'observateur'].includes(roleDans(cible.id, p.ids[etab]))) {
      return true;
    }
    return false;
  };
  const balayer = (etiquette) => {
    let couples = 0;
    let ecarts = [];
    Object.keys(SESSIONS).filter((t) => t !== 'public').forEach((type) => {
      p.connecter(type);
      simple(p.page.Lire.ici('users')).forEach((u) => {
        const brut = m().lire('users', (x) => x.uuid === u.uuid)[0];
        const voit = u.mot_de_passe_est_l_identifiant !== null;
        const parUuid = simple(p.page.Lire.parUuid('users', u.uuid)).mot_de_passe_est_l_identifiant;
        couples += 1;
        if (voit !== attendu(type, brut) || parUuid !== u.mot_de_passe_est_l_identifiant) {
          ecarts.push({ type, compte: brut.name, lu: u.mot_de_passe_est_l_identifiant, parUuid, attendu: attendu(type, brut) });
        }
      });
    });
    montrer(`${etiquette} · couples lus`, couples);
    verifier(`${etiquette} : Lire suit la règle pour chaque couple (lecteur, compte)`, ecarts.length === 0, ecarts);
  };
  balayer('a');

  /* LP-01 */
  const lp = {};
  Object.keys(SESSIONS).forEach((type) => {
    p.connecter(type);
    try {
      const r = simple(p.page.LP.adminEtablissementsEtMembres());
      lp[type] = [...r.membres, ...(r.administrateurs || [])].map((x) => x.mot_de_passe_est_l_identifiant).filter((v) => v !== null && v !== undefined).length;
    } catch (e) {
      lp[type] = e.constructor.name;
    }
  });
  montrer('a · LP-01 : nombre d\'états non nuls lus, ou refus', lp);
  verifier('a · LP-01 : seul le propriétaire lit l\'état', Object.entries(lp).every(([type, n]) => (type.startsWith('P@') || type.startsWith('PV@') || type.startsWith('CP@') ? true : typeof n !== 'number' || n === 0)) && typeof lp['P@societe'] === 'number' && lp['P@societe'] > 0, lp);

  /* b. Lecteurs suspendu puis retiré ; responsable qui lit un vendeur suspendu. */
  const fermer = (id, statut) => m().transaction((tx) => tx.modifier('users', id, { statut, statut_change_par: p.ids.pA, numero_des_sessions: tx.un('users', id).numero_des_sessions + 1 }));
  fermer(p.ids.vendA1, 'suspendu');
  p.connecter('R@A1');
  const vendA1ParR = simple(p.page.Lire.parUuid('users', p.uuids.vendA1));
  montrer('b · R@A1 lit vendA1 suspendu', vendA1ParR === null ? null : vendA1ParR.mot_de_passe_est_l_identifiant);
  for (const statut of ['suspendu', 'retire']) {
    if (statut === 'suspendu') {
      p.connecter('R@A1');
      fermer(p.ids.respA1, statut);
    } else {
      fermer(p.ids.respA1, statut);
    }
    const lus = simple(p.page.Lire.ici('users'));
    montrer(`b · R@A1 ${statut} : comptes lus`, lus.map((u) => [u.name, u.mot_de_passe_est_l_identifiant]));
    verifier(`b · un responsable ${statut} ne lit l'état d'aucun autre compte`, lus.every((u) => u.uuid === p.uuids.respA1 || u.mot_de_passe_est_l_identifiant === null), lus.length);
  }
  m().transaction((tx) => tx.modifier('users', p.ids.respA1, { statut: 'actif', statut_change_par: null }));
  m().transaction((tx) => tx.modifier('users', p.ids.vendA1, { statut: 'actif', statut_change_par: null }));
  /* Les sessions du plateau se réécrivent au numéro de sessions d'aujourd'hui (p.connecter relit le compte). */
  balayer('b (après remise)');

  /* c. Mémo et oracle. */
  p.connecter('P@societe');
  const parP = simple(p.page.Lire.ici('users')).filter((u) => u.mot_de_passe_est_l_identifiant === true).length;
  p.connecter('AT@societe');
  /* AT lit son propre état (son profil) : on compte les autres comptes. */
  const autres = (lignes) => simple(lignes).filter((u) => u.uuid !== p.uuids.adminTousA).length;
  const parAT = autres(p.page.Lire.ici('users').filter((u) => u.mot_de_passe_est_l_identifiant === true));
  const filtre = autres(p.page.Lire.ici('users', { mot_de_passe_est_l_identifiant: true }));
  const ou = autres(p.page.Lire.ou('users', (u) => u.mot_de_passe_est_l_identifiant === true));
  const compte = p.page.Lire.compter('users', { mot_de_passe_est_l_identifiant: true }) - 1;
  montrer('c · vrais lus : P, puis AT ; AT par filtre, ou, compter', [parP, parAT, filtre, ou, compte]);
  verifier('c · le contexte d\'un appel ne passe pas à l\'appel suivant, et aucun filtre ne sert d\'oracle', parP > 0 && parAT === 0 && filtre === 0 && ou === 0 && compte === 0);
  bilan();
})();
