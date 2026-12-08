/* Les gestes que les écrans proposent sont ceux que le serveur accepte (plan, 1.8 : aucun écran ne déduit un droit du
   nom d'un rôle ; revue du rebranchement, I1). Sur les données fictives de la démonstration, pour chaque session que
   chaque compte peut ouvrir (chaque espace de son compte, chaque établissement qu'il ouvre), et pour chaque compte et
   chaque établissement de sa société (et un d'une autre société) :
   - Autorisations.gestesSur, gestesSurLEtablissement et gestesDeLaSociete, lus sur une base neuve ;
   - chaque geste tenté par le serveur avec sa saisie type, sur une base neuve (une tentative refusée n'écrit rien : la
     même base sert à la suivante ; une tentative acceptée la fait refaire) ;
   - proposé ⇔ accepté, sans aucune erreur de structure (la saisie type est valable).

   La saisie type de chaque geste, que les écrans envoient :
   - compte.nommer_responsable, compte.suspendre, compte.reactiver, compte.retirer, compte.reintegrer,
     compte.afficher_identifiant : { compte } ;
   - compte.redonner_acces : la personne présente, un nouveau mot de passe valable, autre que son identifiant ;
   - compte.modifier : vendeur → observateur, observateur → vendeur (le seul changement de rôle des écrans du module 1 ;
     pour un autre compte, il n'est jamais proposé) ;
   - autorisations.cocher : les cases du compte, une case du référentiel cochée ou décochée, pour chaque case
     (Autorisations.casesModifiables dit lesquelles) ; une acceptée se défait aussitôt, acceptée aussi ; le geste est
     proposé quand au moins une case l'est ; la grille d'un compte de membre est celle de son établissement, celle
     d'un autre compte celle de tous les établissements ;
   - etablissement.fermer : fermeture temporaire, le mot de passe de la personne ; etablissement.rouvrir et
     etablissement.proprietaire_vend (la cocher quand elle ne l'est pas, sinon la décocher) : son mot de passe ;
     etablissement.activites : ses activités d'aujourd'hui ; etablissement.modifier : son nom d'aujourd'hui ;
     etablissement.modifier.code : son code d'aujourd'hui ;
   - compte.creer.<rôle> : un compte « N. Essai » de ce rôle, le modèle de ses cases, un jeton neuf ;
   - etablissement.creer : un SIRET de la société, libre et actif au répertoire Sirene de ce test. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { chargerLaPage, TABLES_DU_MODULE_1 } = require('./charger.js');
const { siretAvecCle, stockageEnMemoire, simple } = require('./plateau.js');

const JOUR = '2027-12-03';
const INSTANT = '2027-12-03T08:12:00.000Z';
const SECRET = 'ab'.repeat(32);
const NOUVEAU_MOT_DE_PASSE = 'Essai-de-l-ecran-7';
const NIC_DE_L_ESSAI = '0091';
const GESTES_D_UN_COMPTE = ['compte.nommer_responsable', 'compte.redonner_acces', 'compte.suspendre', 'compte.reactiver', 'compte.retirer', 'compte.reintegrer', 'compte.modifier', 'compte.afficher_identifiant', 'autorisations.cocher'];
const GESTES_D_UN_ETABLISSEMENT = ['compte.creer.vendeur', 'compte.creer.observateur', 'compte.creer.responsable', 'etablissement.fermer', 'etablissement.rouvrir', 'etablissement.proprietaire_vend', 'etablissement.activites', 'etablissement.modifier', 'etablissement.modifier.code'];
const PAIRES_DE_COMPTES = 342;
const PAIRES_D_ETABLISSEMENTS = 182;
const ACTIVITES = ['revente_articles', 'objets_occasion', 'restauration', 'hebergement', 'chantiers', 'location'];

/** Une entrée active du répertoire Sirene, libre dans PILIQI, pour chaque société des données fictives. */
function repertoireDeLEssai(lignes) {
  const societes = lignes.find(([table]) => table === 'societes')[1];
  return societes.map((societe) => ({
    valeur: siretAvecCle(`${societe.siren}${NIC_DE_L_ESSAI}`),
    societe: `Société ${societe.siren}`,
    etablissement: 'essai des écrans',
    repertoire: {
      enseigne: 'ESSAI DES ECRANS', adresse: '5 place des Terreaux', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
      code_activite: '47.25Z', nomenclature_activite: 'naf_rev2', etat: 'actif', diffusion_partielle: false,
    },
  }));
}

/**
 * La page des essais : les données fictives (que `modifier` peut changer avant tout), une base neuve à chaque demande,
 * la session écrite comme à la connexion.
 */
function ouvrirLesEssais(modifier = () => {}) {
  const brouillon = chargerLaPage();
  const lignes = JSON.parse(JSON.stringify(brouillon.FICTIF.generer(JOUR, brouillon.FICTIF.SECRET_DE_REFERENCE)));
  modifier(lignes);
  const consignes = [];
  const page = chargerLaPage({ console: { error: (...elements) => consignes.push(elements) }, repertoire: repertoireDeLEssai(lignes) });
  const stockage = stockageEnMemoire();
  page.Session.brancherStockage(stockage);
  let jetons = 0;
  const essais = {
    page,
    consignes,
    lignes,
    bases: 0,
    moteur: null,
    /** Une base neuve, chargée des données fictives, installée dans la page. */
    neuve() {
      const moteur = page.Moteur.creer(page.SCHEMA, [...TABLES_DU_MODULE_1], { maintenant: () => INSTANT, tirage: (n) => page.Empreinte.tirage(SECRET, 'moteur', n) });
      moteur.charger(lignes);
      page.__base.installer(moteur);
      essais.moteur = moteur;
      essais.bases += 1;
      return moteur;
    },
    /** Écrit la session ; rend vrai quand la page la tient pour valable. */
    connecter(session) {
      const compte = essais.moteur.un('users', session.compte);
      stockage.setItem('piliqi-session', JSON.stringify(page.__base.sessions.nouvelle(compte, {
        espace: session.espace, etablissementId: session.etablissement, deuxFacteursLe: INSTANT, connecteLe: INSTANT,
      })));
      return page.__base.session.courante().user_id === compte.id;
    },
    deconnecter() {
      stockage.removeItem('piliqi-session');
    },
    async appeler(geste, donnees, options = {}) {
      return simple(await page.serveur(geste, donnees, options));
    },
    jeton() {
      jetons += 1;
      return `00000000-0000-4000-8000-${String(jetons).padStart(12, '0')}`;
    },
  };
  essais.neuve();
  return essais;
}

/** Chaque session que chaque compte des données fictives peut ouvrir : chaque espace, et chaque établissement qu'il ouvre. */
function sessionsDesComptes(essais) {
  const { page, moteur } = essais;
  const sessions = [];
  moteur.lire('users').forEach((compte) => {
    const societe = moteur.un('societes', compte.societe_id);
    page.__base.comptes.espacesDuCompte(compte, societe).forEach((espace) => {
      const etablissements = espace === 'etablissement' ? page.__base.comptes.etablissementsOuvrables(moteur, compte) : [null];
      etablissements.forEach((etablissement) => sessions.push({ compte: compte.id, espace, etablissement, nom: `${compte.name} (${espace}${etablissement === null ? '' : ` ${moteur.un('etablissements', etablissement).code}`})` }));
    });
  });
  return sessions;
}

/** Le mot de passe d'un compte des données fictives : son identifiant quand il l'est encore, sinon celui de la démonstration. */
function motDePasseDe(essais, compte) {
  if (compte.mot_de_passe_est_l_identifiant === true) {
    return essais.moteur.lire('identifiants', { user_id: compte.id })[0].identifiant;
  }
  return essais.page.FICTIF.MOT_DE_PASSE_DE_DEMONSTRATION;
}

/** L'établissement d'un compte de membre (celui de son affectation), ou null. */
function etablissementDuMembre(moteur, compte) {
  if (compte.role_societe !== 'membre') {
    return null;
  }
  const affectation = moteur.lire('affectations', { user_id: compte.id }).find((ligne) => ['responsable', 'vendeur', 'observateur'].includes(ligne.role));
  return affectation === undefined ? null : moteur.un('etablissements', affectation.etablissement_id);
}

/** Les cases de l'affectation de la grille d'un compte : celle de son établissement, ou celle de tous les établissements. */
function casesDeLaGrille(moteur, compte) {
  const etablissement = etablissementDuMembre(moteur, compte);
  const affectation = moteur.lire('affectations', { user_id: compte.id }).find((ligne) => ligne.etablissement_id === (etablissement === null ? null : etablissement.id));
  return affectation === undefined ? [] : moteur.lire('autorisations_affectations', { affectation_id: affectation.id }).map((ligne) => ligne.autorisation);
}

/** Le compte d'une autre société que celle du lecteur, et un de ses établissements. */
function cibleEtrangere(moteur, lecteur) {
  const compte = moteur.lire('users').find((ligne) => ligne.societe_id !== lecteur.societe_id && ligne.role_societe === 'membre');
  const etablissement = moteur.lire('etablissements').find((ligne) => ligne.societe_id !== lecteur.societe_id);
  return { compte, etablissement };
}

/**
 * Une tentative : la réponse du serveur, sans erreur de structure ni d'entrée à la console ; refusée, rien n'a changé.
 * Rend vrai quand elle est acceptée.
 */
async function tenter(essais, bilan, cle, geste, donnees, options = {}) {
  const avant = essais.consignes.length;
  const reponse = await essais.appeler(geste, donnees, options);
  assert.equal(essais.consignes.length, avant, `${cle} : aucune entrée à la console (${JSON.stringify(essais.consignes.slice(avant))})`);
  if (!reponse.ok) {
    assert.notEqual(reponse.refus.cle_message, 'refus.base.structure', `${cle} : la saisie type est valable (${JSON.stringify(donnees)})`);
  }
  bilan[cle] = bilan[cle] || { acceptes: 0, refuses: 0 };
  bilan[cle][reponse.ok ? 'acceptes' : 'refuses'] += 1;
  return reponse.ok;
}

/**
 * Pour chaque session valable de `sessions` et chaque compte de sa société (et un d'une autre société) : proposé ⇔
 * accepté, pour chaque geste sur un compte et chaque case de sa grille. Rend { sessionsValables, paires, bilan }.
 */
async function essayerLesComptes(essais, sessions) {
  const { page } = essais;
  const bilan = {};
  let paires = 0;
  let sessionsValables = 0;
  for (const session of sessions) {
    essais.neuve();
    if (!essais.connecter(session)) {
      continue;
    }
    sessionsValables += 1;
    const lecteur = essais.moteur.un('users', session.compte);
    const etrangere = cibleEtrangere(essais.moteur, lecteur);
    const cibles = [...essais.moteur.lire('users', { societe_id: lecteur.societe_id }).map((ligne) => ligne.id), etrangere.compte.id];
    for (const cibleId of cibles) {
      paires += 1;
      essais.neuve();
      essais.connecter(session);
      const cible = essais.moteur.un('users', cibleId);
      const etablissement = etablissementDuMembre(essais.moteur, cible);
      const uuidDeLaGrille = etablissement === null ? undefined : etablissement.uuid;
      const proposes = simple(page.Autorisations.gestesSur(cible.uuid, uuidDeLaGrille));
      const modifiables = simple(page.Autorisations.casesModifiables(cible.uuid, uuidDeLaGrille));
      const nom = `${session.nom} → ${cible.name}`;
      if (cible.societe_id !== lecteur.societe_id) {
        assert.deepEqual([proposes, modifiables], [[], []], `${nom} : un compte d'une autre société ne donne aucun geste`);
      }
      for (const cle of GESTES_D_UN_COMPTE.filter((geste) => geste !== 'autorisations.cocher')) {
        let donnees = { compte: cible.uuid };
        if (cle === 'compte.redonner_acces') {
          donnees = { compte: cible.uuid, present: true, mot_de_passe: NOUVEAU_MOT_DE_PASSE };
        }
        if (cle === 'compte.modifier') {
          const role = etablissement === null ? null : essais.moteur.lire('affectations', { user_id: cible.id }).find((ligne) => ligne.etablissement_id === etablissement.id).role;
          if (role !== 'vendeur' && role !== 'observateur') {
            assert.ok(!proposes.includes(cle), `${nom} : compte.modifier n'est proposé que de vendeur à observateur et inversement`);
            continue;
          }
          donnees = { compte: cible.uuid, role: role === 'vendeur' ? 'observateur' : 'vendeur' };
        }
        const accepte = await tenter(essais, bilan, cle, cle, donnees);
        assert.equal(proposes.includes(cle), accepte, `${nom} : ${cle} ${accepte ? 'accepté par le serveur mais pas proposé' : 'proposé mais refusé par le serveur'}`);
        if (accepte) {
          essais.neuve();
          essais.connecter(session);
        }
      }
      const actuelles = casesDeLaGrille(essais.moteur, cible);
      let uneAcceptee = false;
      for (const { cle: caseDuReferentiel } of essais.moteur.lire('referentiel_autorisations_etablissement')) {
        const voulues = actuelles.includes(caseDuReferentiel) ? actuelles.filter((cle) => cle !== caseDuReferentiel) : [...actuelles, caseDuReferentiel];
        const donnees = { compte: cible.uuid, autorisations: voulues, ...(uuidDeLaGrille === undefined ? {} : { etablissement: uuidDeLaGrille }) };
        const accepte = await tenter(essais, bilan, 'autorisations.cocher (une case)', 'autorisations.cocher', donnees);
        assert.equal(modifiables.includes(caseDuReferentiel), accepte, `${nom} : la case ${caseDuReferentiel} ${accepte ? 'se change mais n’est pas modifiable à l’écran' : 'est modifiable à l’écran mais refusée'}`);
        if (accepte) {
          uneAcceptee = true;
          assert.equal(await tenter(essais, bilan, 'autorisations.cocher (la case défaite)', 'autorisations.cocher', { ...donnees, autorisations: actuelles }), true, `${nom} : la case ${caseDuReferentiel} se défait`);
        }
      }
      assert.equal(proposes.includes('autorisations.cocher'), uneAcceptee, `${nom} : autorisations.cocher est proposé quand une case se change`);
    }
  }
  essais.deconnecter();
  return { sessionsValables, paires, bilan };
}

/**
 * Pour chaque session valable de `sessions` : etablissement.creer dans sa société, puis, pour chaque établissement de sa
 * société (et un d'une autre société), chaque geste sur un établissement ; proposé ⇔ accepté. Rend { paires, bilan,
 * proposes } (proposes : les gestes proposés, par « session → code »).
 */
async function essayerLesEtablissements(essais, sessions) {
  const { page } = essais;
  const bilan = {};
  const proposesParPaire = {};
  let paires = 0;
  for (const session of sessions) {
    essais.neuve();
    if (!essais.connecter(session)) {
      continue;
    }
    const lecteur = essais.moteur.un('users', session.compte);
    const motDePasse = motDePasseDe(essais, lecteur);
    const societe = simple(page.Autorisations.gestesDeLaSociete());
    const societeDuLecteur = essais.moteur.un('societes', lecteur.societe_id);
    const creation = { nom: 'Établissement de l’essai', code: 'ZQ9', siret: siretAvecCle(`${societeDuLecteur.siren}${NIC_DE_L_ESSAI}`), activites: {} };
    const etrangere = cibleEtrangere(essais.moteur, lecteur);
    const cibles = [...essais.moteur.lire('etablissements', { societe_id: lecteur.societe_id }).map((ligne) => ligne.id), etrangere.etablissement.id];
    const creee = await tenter(essais, bilan, 'etablissement.creer', 'etablissement.creer', creation);
    assert.equal(societe.includes('etablissement.creer'), creee, `${session.nom} : etablissement.creer ${creee ? 'accepté mais pas proposé' : 'proposé mais refusé'}`);
    for (const cibleId of cibles) {
      paires += 1;
      essais.neuve();
      essais.connecter(session);
      const etablissement = essais.moteur.un('etablissements', cibleId);
      const proposes = simple(page.Autorisations.gestesSurLEtablissement(etablissement.uuid));
      const nom = `${session.nom} → ${etablissement.code}`;
      proposesParPaire[nom] = proposes;
      if (etablissement.societe_id !== lecteur.societe_id) {
        assert.deepEqual(proposes, [], `${nom} : un établissement d'une autre société ne donne aucun geste`);
      }
      const saisies = {
        'compte.creer.vendeur': ['compte.creer', { role: 'vendeur', etablissement: etablissement.uuid, nom: 'N. Essai' }, true],
        'compte.creer.observateur': ['compte.creer', { role: 'observateur', etablissement: etablissement.uuid, nom: 'N. Essai' }, true],
        'compte.creer.responsable': ['compte.creer', { role: 'responsable', etablissement: etablissement.uuid, nom: 'N. Essai' }, true],
        'etablissement.fermer': ['etablissement.fermer', { etablissement: etablissement.uuid, motif: 'temporaire', mot_de_passe: motDePasse }],
        'etablissement.rouvrir': ['etablissement.rouvrir', { etablissement: etablissement.uuid, mot_de_passe: motDePasse }],
        'etablissement.proprietaire_vend': ['etablissement.proprietaire_vend', { etablissement: etablissement.uuid, coche: etablissement.proprietaire_vend !== true, mot_de_passe: motDePasse }],
        'etablissement.activites': ['etablissement.activites', { etablissement: etablissement.uuid, activites: Object.fromEntries(ACTIVITES.map((activite) => [activite, etablissement[activite] === true])) }],
        'etablissement.modifier': ['etablissement.modifier', { etablissement: etablissement.uuid, nom: etablissement.nom }],
        'etablissement.modifier.code': ['etablissement.modifier', { etablissement: etablissement.uuid, code: etablissement.code }],
      };
      for (const cle of GESTES_D_UN_ETABLISSEMENT) {
        const [geste, donnees, avecJeton] = saisies[cle];
        const accepte = await tenter(essais, bilan, cle, geste, donnees, avecJeton ? { jeton: essais.jeton() } : {});
        assert.equal(proposes.includes(cle), accepte, `${nom} : ${cle} ${accepte ? 'accepté par le serveur mais pas proposé' : 'proposé mais refusé par le serveur'}`);
        if (accepte) {
          essais.neuve();
          essais.connecter(session);
        }
      }
    }
  }
  essais.deconnecter();
  return { paires, bilan, proposes: proposesParPaire };
}

test('gestes des écrans : sur les données fictives, chaque geste proposé sur un compte est accepté par le serveur, et chaque geste refusé n’est pas proposé', async (contexte) => {
  const essais = ouvrirLesEssais();
  const sessions = sessionsDesComptes(essais);
  const { sessionsValables, paires, bilan } = await essayerLesComptes(essais, sessions);
  contexte.diagnostic(`tentatives : ${JSON.stringify(bilan)}`);
  assert.equal(sessions.length, 54, 'les sessions des comptes des données fictives');
  assert.equal(sessionsValables, 52, 'chaque session tient, sauf celles du compte suspendu et du compte retiré');
  assert.equal(paires, PAIRES_DE_COMPTES, 'les paires lecteur → compte essayées');
  GESTES_D_UN_COMPTE.forEach((cle) => {
    const compte = cle === 'autorisations.cocher' ? bilan['autorisations.cocher (une case)'] : bilan[cle];
    assert.ok(compte.acceptes > 0 && compte.refuses > 0, `${cle} : des tentatives acceptées et refusées (${JSON.stringify(compte)})`);
  });
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : sur les données fictives, chaque geste proposé sur un établissement ou dans la société est accepté par le serveur, et chaque geste refusé n’est pas proposé', async (contexte) => {
  const essais = ouvrirLesEssais();
  const { paires, bilan } = await essayerLesEtablissements(essais, sessionsDesComptes(essais));
  contexte.diagnostic(`tentatives : ${JSON.stringify(bilan)}`);
  assert.deepEqual(simple(essais.page.Autorisations.gestesDeLaSociete()), [], 'sans session, aucun geste dans la société');
  assert.equal(paires, PAIRES_D_ETABLISSEMENTS, 'les paires lecteur → établissement essayées');
  [...GESTES_D_UN_ETABLISSEMENT, 'etablissement.creer'].forEach((cle) => {
    assert.ok(bilan[cle].acceptes > 0 && bilan[cle].refuses > 0, `${cle} : des tentatives acceptées et refusées (${JSON.stringify(bilan[cle])})`);
  });
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : L. Ferrand autorisée à gérer les établissements et à nommer les responsables, sans l’accès à tous : son nom, sa fermeture et ses responsables, ni son code ni ses activités, seulement à Fort-de-France', async () => {
  const essais = ouvrirLesEssais((lignes) => {
    const ferrand = lignes.find(([table]) => table === 'users')[1].find((ligne) => ligne.name === 'L. Ferrand');
    lignes.find(([table]) => table === 'autorisations_societe')[1].push(
      { societe_id: ferrand.societe_id, user_id: ferrand.id, autorisation: 'societe.etablissements.gerer' },
      { societe_id: ferrand.societe_id, user_id: ferrand.id, autorisation: 'societe.responsables.nommer' },
    );
  });
  const ferrand = essais.moteur.lire('users').find((ligne) => ligne.name === 'L. Ferrand');
  const sessions = sessionsDesComptes(essais).filter((session) => essais.moteur.un('users', session.compte).societe_id === ferrand.societe_id);
  const comptes = await essayerLesComptes(essais, sessions);
  const etablissements = await essayerLesEtablissements(essais, sessions);
  assert.equal(comptes.sessionsValables, 13);
  assert.deepEqual(etablissements.proposes['L. Ferrand (societe) → FDF'], ['compte.creer.responsable', 'etablissement.fermer', 'etablissement.modifier']);
  assert.deepEqual(etablissements.proposes['L. Ferrand (societe) → LYO'], []);
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : sans session, ni compte ni établissement ne donnent de geste', () => {
  const essais = ouvrirLesEssais();
  const { page, moteur } = essais;
  const compte = moteur.lire('users', { role_societe: 'membre' })[0];
  const etablissement = moteur.lire('etablissements')[0];
  assert.deepEqual(simple([page.Autorisations.gestesSur(compte.uuid, undefined), page.Autorisations.casesModifiables(compte.uuid, undefined), page.Autorisations.gestesSurLEtablissement(etablissement.uuid), page.Autorisations.gestesDeLaSociete()]), [[], [], [], []]);
});
