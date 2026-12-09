/* Les gestes que les écrans proposent sont ceux que le serveur accepte (plan, 1.8 : aucun écran ne déduit un droit du
   nom d'un rôle ; revue du rebranchement, I1). Sur les données fictives de la démonstration, pour chaque session que
   chaque compte peut ouvrir (chaque espace de son compte, chaque établissement qu'il ouvre), et pour chaque compte et
   chaque établissement de sa société (et un d'une autre société) :
   - Autorisations.gestesSur, gestesSurLaNomination, gestesSurLEtablissement et gestesDeLaSociete, lus sur une base neuve ;
   - chaque geste tenté par le serveur avec sa saisie type, sur une base neuve (une tentative refusée n'écrit rien : la
     même base sert à la suivante ; une tentative acceptée la fait refaire) ;
   - proposé ⇔ accepté, sans aucune erreur de structure (la saisie type est valable).

   La saisie type de chaque geste, que les écrans envoient :
   - compte.nommer_responsable, compte.suspendre, compte.reactiver, compte.retirer, compte.reintegrer,
     compte.afficher_identifiant : { compte } ;
   - compte.annuler_nomination et compte.garder_nomination (la carte de la nomination dans l'« À faire » de la
     société) : { compte }, et la nomination que la carte a lue (nomination_lue), relue dans la base neuve quand le
     compte a une nomination en attente ; de même, l'établissement de la nomination fermé par le propriétaire ;
   - compte.redonner_acces : la personne présente, un nouveau mot de passe valable, autre que son identifiant ;
   - compte.modifier : vendeur → observateur, observateur → vendeur (le seul changement de rôle des écrans du module 1 ;
     pour un autre compte, il n'est jamais proposé) ;
   - autorisations.cocher : les cases du compte, une case du référentiel cochée ou décochée, pour chaque case
     (Autorisations.casesModifiables dit lesquelles) ; une acceptée se défait aussitôt, acceptée aussi ; le geste est
     proposé quand au moins une case l'est ; la grille d'un compte de membre est celle de son établissement, celle
     d'un autre compte celle de tous les établissements ;
   - etablissement.fermer : fermeture temporaire, le mot de passe de la personne ; etablissement.rouvrir,
     changement_de_siret.verifier et etablissement.proprietaire_vend (la cocher quand elle ne l'est pas, sinon la
     décocher) : son mot de passe ; cession.verifier : le nom de l'établissement retapé et son mot de passe ;
     etablissement.activites : ses activités d'aujourd'hui ; etablissement.modifier : son nom d'aujourd'hui ;
     etablissement.modifier.code : son code d'aujourd'hui ; etablissement.modifier.adresse : sa voie, son complément et
     son code postal d'aujourd'hui (le code postal seulement s'il en a un), comme les envoie la fiche d'un établissement
     en diffusion partielle (un établissement des données fictives y est mis pour ces essais) ;
   - compte.creer.<rôle> : un compte « N. Essai » de ce rôle, le modèle de ses cases, un jeton neuf ;
   - administrateur.creer : un administrateur « N. Essai » avec l'accès à tous les établissements, un jeton neuf ;
   - etablissement.creer : un SIRET de la société, libre et actif au répertoire Sirene de ce test (de la catégorie
     juridique de la société, comme les autres SIRET de son SIREN). */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { chargerLaPage, NOMS_DES_MINUTERIES, DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');
const { siretAvecCle, stockageEnMemoire, simple } = require('./plateau.js');

const JOUR = '2027-12-03';
const INSTANT = '2027-12-03T08:12:00.000Z';
const SECRET = 'ab'.repeat(32);
const NOUVEAU_MOT_DE_PASSE = 'Essai-de-l-ecran-7';
const NIC_DE_L_ESSAI = '0091';
const GESTES_D_UN_COMPTE = ['compte.nommer_responsable', 'compte.redonner_acces', 'compte.suspendre', 'compte.reactiver', 'compte.retirer', 'compte.reintegrer', 'compte.modifier', 'compte.afficher_identifiant', 'autorisations.cocher'];
const GESTES_D_UN_ETABLISSEMENT = ['compte.creer.vendeur', 'compte.creer.observateur', 'compte.creer.responsable', 'etablissement.fermer', 'etablissement.rouvrir', 'cession.verifier', 'changement_de_siret.verifier', 'etablissement.proprietaire_vend', 'etablissement.activites', 'etablissement.modifier', 'etablissement.modifier.code', 'etablissement.modifier.adresse'];
const GESTES_DE_LA_SOCIETE = ['etablissement.creer', 'administrateur.creer'];
const GESTES_D_UNE_NOMINATION = ['compte.annuler_nomination', 'compte.garder_nomination'];
/** L'établissement des données fictives mis en diffusion partielle pour les essais (Maison Ferrand, Lyon · Les Halles). */
const SIRET_EN_DIFFUSION_PARTIELLE = '00778899500012';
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
      categorie_juridique: societe.categorie_juridique_insee, enseigne: 'ESSAI DES ECRANS', nom_commercial: null, adresse: '5 place des Terreaux', complement_adresse: null, code_postal: '69001', code_commune: '69381', ville: 'Lyon',
      code_activite: '47.25Z', nomenclature_activite: 'naf_rev2', etat: 'actif', diffusion_partielle: false,
    },
  }));
}

/**
 * La page des essais : les données fictives (que `modifier` peut changer avant tout), une base neuve à chaque demande
 * avec les tables en service de la page (tables-en-service.json, comme demonstration.js), la session écrite comme à la
 * connexion ; avec `minuteries` (minuteriesTenues), les minuteries d'un navigateur, tenues par le test.
 */
function ouvrirLesEssais(modifier = () => {}, { minuteries = null } = {}) {
  const brouillon = chargerLaPage();
  const lignes = JSON.parse(JSON.stringify(brouillon.FICTIF.generer(JOUR, brouillon.FICTIF.SECRET_DE_REFERENCE)));
  modifier(lignes);
  const consignes = [];
  const page = chargerLaPage({ console: { error: (...elements) => consignes.push(elements) }, repertoire: repertoireDeLEssai(lignes), minuteries: minuteries === null ? null : minuteries.globales });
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
      const moteur = page.Moteur.creer(page.SCHEMA, [...page.TABLES_EN_SERVICE], { maintenant: () => INSTANT, tirage: (n) => page.Empreinte.tirage(SECRET, 'moteur', n) });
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
    const administrateur = await tenter(essais, bilan, 'administrateur.creer', 'administrateur.creer', { nom: 'N. Essai', tous: true }, { jeton: essais.jeton() });
    assert.equal(societe.includes('administrateur.creer'), administrateur, `${session.nom} : administrateur.creer ${administrateur ? 'accepté mais pas proposé' : 'proposé mais refusé'}`);
    if (administrateur) {
      essais.neuve();
      essais.connecter(session);
    }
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
        'cession.verifier': ['cession.verifier', { etablissement: etablissement.uuid, nom: etablissement.nom, mot_de_passe: motDePasse }],
        'changement_de_siret.verifier': ['changement_de_siret.verifier', { etablissement: etablissement.uuid, mot_de_passe: motDePasse }],
        'etablissement.proprietaire_vend': ['etablissement.proprietaire_vend', { etablissement: etablissement.uuid, coche: etablissement.proprietaire_vend !== true, mot_de_passe: motDePasse }],
        'etablissement.activites': ['etablissement.activites', { etablissement: etablissement.uuid, activites: Object.fromEntries(ACTIVITES.map((activite) => [activite, etablissement[activite] === true])) }],
        'etablissement.modifier': ['etablissement.modifier', { etablissement: etablissement.uuid, nom: etablissement.nom }],
        'etablissement.modifier.code': ['etablissement.modifier', { etablissement: etablissement.uuid, code: etablissement.code }],
        'etablissement.modifier.adresse': ['etablissement.modifier', {
          etablissement: etablissement.uuid, adresse: etablissement.adresse, complement_adresse: etablissement.complement_adresse,
          ...(etablissement.code_postal === null ? {} : { code_postal: etablissement.code_postal }),
        }],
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

/** Met un établissement des données fictives en diffusion partielle, pour que sa fiche propose sa voie, son complément et son code postal. */
function enDiffusionPartielle(lignes) {
  const etablissement = lignes.find(([table]) => table === 'etablissements')[1].find((ligne) => ligne.siret === SIRET_EN_DIFFUSION_PARTIELLE);
  etablissement.diffusion_partielle = true;
}

test('gestes des écrans : sur les données fictives, chaque geste proposé sur un établissement ou dans la société est accepté par le serveur, et chaque geste refusé n’est pas proposé', async (contexte) => {
  const essais = ouvrirLesEssais(enDiffusionPartielle);
  const { paires, bilan } = await essayerLesEtablissements(essais, sessionsDesComptes(essais));
  contexte.diagnostic(`tentatives : ${JSON.stringify(bilan)}`);
  assert.deepEqual(simple(essais.page.Autorisations.gestesDeLaSociete()), [], 'sans session, aucun geste dans la société');
  assert.equal(paires, PAIRES_D_ETABLISSEMENTS, 'les paires lecteur → établissement essayées');
  [...GESTES_D_UN_ETABLISSEMENT, ...GESTES_DE_LA_SOCIETE].forEach((cle) => {
    assert.ok(bilan[cle].acceptes > 0 && bilan[cle].refuses > 0, `${cle} : des tentatives acceptées et refusées (${JSON.stringify(bilan[cle])})`);
  });
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : L. Ferrand autorisée à gérer les établissements et à nommer les responsables, sans l’accès à tous : son nom, sa fermeture et ses responsables, ni son code ni ses activités, seulement à Fort-de-France', async () => {
  const essais = ouvrirLesEssais((lignes) => {
    const ferrand = lignes.find(([table]) => table === 'users')[1].find((ligne) => ligne.name === 'L. Ferrand');
    lignes.find(([table]) => table === 'autorisations_societe')[1].push({ societe_id: ferrand.societe_id, user_id: ferrand.id, autorisation: 'societe.responsables.nommer' });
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

/** Le début et la fin, dans demo/app-m1.js, des gardes de la fiche d'un compte pour « Modifier sa portée… » et « Changer de rôle ». */
const DEBUT_DES_GARDES_D_ADMINISTRATEUR = 'const administreLesAdministrateursM1 = ';
const DERNIERE_GARDE_D_ADMINISTRATEUR = 'function peutChangerDeRoleM1(c) {';

/**
 * Les gardes mêmes de l'écran (revue, m2) : le texte de demo/app-m1.js, de administreLesAdministrateursM1 à la fin de
 * peutChangerDeRoleM1, lu tel quel et évalué dans la page des essais (ses Autorisations, son Lire, sa session), avec
 * qui() réduit à ce que ces gardes en lisent (l'uuid du compte connecté). Un des deux repères absent, ou en double, fait
 * échouer : le test ne peut pas garder une copie quand l'écran change.
 */
function gardesDeLEcran(page) {
  const source = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'app-m1.js'), 'utf8');
  const debut = source.indexOf(DEBUT_DES_GARDES_D_ADMINISTRATEUR);
  const derniere = source.indexOf(DERNIERE_GARDE_D_ADMINISTRATEUR);
  assert.ok(debut >= 0 && source.indexOf(DEBUT_DES_GARDES_D_ADMINISTRATEUR, debut + 1) === -1, `app-m1.js : « ${DEBUT_DES_GARDES_D_ADMINISTRATEUR} » une seule fois`);
  assert.ok(derniere > debut && source.indexOf(DERNIERE_GARDE_D_ADMINISTRATEUR, derniere + 1) === -1, `app-m1.js : « ${DERNIERE_GARDE_D_ADMINISTRATEUR} » une seule fois, après la première garde`);
  let profondeur = 0;
  let fin = -1;
  for (let rang = derniere + DERNIERE_GARDE_D_ADMINISTRATEUR.length - 1; rang < source.length && fin === -1; rang += 1) {
    if (source[rang] === '{') {
      profondeur += 1;
    } else if (source[rang] === '}') {
      profondeur -= 1;
      if (profondeur === 0) {
        fin = rang + 1;
      }
    }
  }
  assert.ok(fin > derniere, 'app-m1.js : la fin de peutChangerDeRoleM1');
  const fabrique = new page.globalThis.Function('qui', `'use strict';\n${source.slice(debut, fin)}\nreturn { peutChangerLaPorteeM1, peutChangerDeRoleM1, etablissementsPourDevenirMembreM1 };`);
  return fabrique(() => Object.freeze({ uuid: page.Session.courante().compte }));
}

/**
 * Les gestes d'un administrateur, que la fiche d'un compte montre sous les gardes de l'écran (peutChangerLaPorteeM1,
 * peutChangerDeRoleM1, appelées telles quelles : gardesDeLEcran) : « Modifier sa portée et ses autorisations de
 * société » (administrateur.portee) et « Changer de rôle » (compte.modifier), avec l'établissement que la fenêtre propose
 * (etablissementsPourDevenirMembreM1 ; aucun proposé : un établissement ouvert, pour essayer le refus). Pour chaque
 * session de l'espace de la société et chaque compte de sa société, sur une base neuve, le geste est accepté par le
 * serveur exactement quand l'écran le montre ; un compte que la session ne lit pas n'a pas de fiche, donc aucun bouton.
 */
async function essayerLesGestesDAdministrateur(essais, sessions) {
  const bilan = { 'administrateur.portee': { acceptes: 0, refuses: 0 }, 'compte.modifier (rôle)': { acceptes: 0, refuses: 0 } };
  const montres = { 'administrateur.portee': { oui: 0, non: 0 }, 'compte.modifier (rôle)': { oui: 0, non: 0 } };
  const montresA = new Set();
  let paires = 0;
  for (const session of sessions.filter((ligne) => ligne.espace === 'societe')) {
    essais.neuve();
    if (!essais.connecter(session)) {
      continue;
    }
    const lecteur = essais.moteur.un('users', session.compte);
    for (const cibleId of essais.moteur.lire('users', { societe_id: lecteur.societe_id }).map((ligne) => ligne.id)) {
      paires += 1;
      essais.neuve();
      essais.connecter(session);
      const cible = essais.moteur.un('users', cibleId);
      const nom = `${session.nom} → ${cible.name}`;
      const ecran = gardesDeLEcran(essais.page);
      const fiche = essais.page.Lire.parUuid('users', cible.uuid);
      const montrePortee = fiche !== null && ecran.peutChangerLaPorteeM1(fiche) === true;
      const montreLeRole = fiche !== null && ecran.peutChangerDeRoleM1(fiche) === true;
      const proposes = fiche === null ? [] : ecran.etablissementsPourDevenirMembreM1(fiche).map((ligne) => ligne.uuid);
      const ouverts = essais.moteur.lire('etablissements', { societe_id: lecteur.societe_id }).filter((ligne) => ligne.statut === 'actif');
      [['administrateur.portee', montrePortee], ['compte.modifier (rôle)', montreLeRole]].forEach(([cle, montre]) => {
        montres[cle][montre ? 'oui' : 'non'] += 1;
        if (montre) {
          montresA.add(lecteur.role_societe);
        }
      });
      const portee = await tenter(essais, bilan, 'administrateur.portee', 'administrateur.portee', { compte: cible.uuid, tous: true, etablissements: [] });
      assert.equal(portee, montrePortee, `${nom} : administrateur.portee ${portee ? 'accepté mais pas montré' : 'montré mais refusé'}`);
      if (portee) {
        essais.neuve();
        essais.connecter(session);
      }
      const donnees = cible.role_societe === 'administrateur'
        ? { compte: cible.uuid, role: 'vendeur', etablissement: proposes.length === 0 ? ouverts[0].uuid : proposes[0] }
        : { compte: cible.uuid, role: 'administrateur', tous: true, etablissements: [] };
      const role = await tenter(essais, bilan, 'compte.modifier (rôle)', 'compte.modifier', donnees);
      assert.equal(role, montreLeRole, `${nom} : compte.modifier (changer de rôle) ${role ? 'accepté mais pas montré' : 'montré mais refusé'}`);
    }
  }
  essais.deconnecter();
  return { paires, bilan, montres, montresA: [...montresA].sort() };
}

test('gestes des écrans : « Modifier la portée » et « Changer de rôle » sont montrés au propriétaire d’une entreprise sur les comptes que le serveur accepte, et à personne d’autre', async (contexte) => {
  const essais = ouvrirLesEssais();
  const { paires, bilan, montres, montresA } = await essayerLesGestesDAdministrateur(essais, sessionsDesComptes(essais));
  contexte.diagnostic(`tentatives : ${JSON.stringify(bilan)} ; montrés : ${JSON.stringify(montres)}`);
  assert.equal(paires, 42, 'les paires lecteur → compte essayées (sessions de l’espace de la société)');
  ['administrateur.portee', 'compte.modifier (rôle)'].forEach((cle) => {
    assert.ok(bilan[cle].acceptes > 0 && bilan[cle].refuses > 0, `${cle} : des tentatives acceptées et refusées (${JSON.stringify(bilan[cle])})`);
    assert.ok(montres[cle].oui > 0 && montres[cle].non > 0, `${cle} : des fiches où l’écran le montre et d’autres où il ne le montre pas (${JSON.stringify(montres[cle])})`);
  });
  assert.deepEqual(montresA, ['proprietaire'], 'l’écran ne les montre qu’au propriétaire de la société');
  assert.deepEqual(essais.consignes, []);
});

/** La nomination en attente d'un compte telle que la carte de l'« À faire » la lit (nomination_lue), ou rien. */
function nominationLue(moteur, compte) {
  const affectation = moteur.lire('affectations', { user_id: compte.id }).find((ligne) => ligne.role === 'responsable' && ligne.avant_la_nomination !== null);
  if (affectation === undefined) {
    return {};
  }
  const avant = affectation.avant_la_nomination;
  return { nomination_lue: { nomme_par: moteur.un('users', affectation.nomme_par).uuid, role_avant: avant.role, autorisations_avant: [...avant.autorisations] } };
}

test('gestes des écrans : sur les données fictives, chaque geste proposé sur une nomination en attente (la carte de l’« À faire » de la société) est accepté par le serveur, et chaque geste refusé n’est pas proposé (point 8)', async (contexte) => {
  const essais = ouvrirLesEssais();
  const { page } = essais;
  const sessions = sessionsDesComptes(essais);
  const bilan = {};
  const acceptes = [];
  let paires = 0;
  for (const session of sessions) {
    essais.neuve();
    if (!essais.connecter(session)) {
      continue;
    }
    const lecteur = essais.moteur.un('users', session.compte);
    const etrangere = cibleEtrangere(essais.moteur, lecteur);
    const cibles = [...essais.moteur.lire('users', { societe_id: lecteur.societe_id }).map((ligne) => ligne.id), etrangere.compte.id];
    for (const cibleId of cibles) {
      paires += 1;
      essais.neuve();
      essais.connecter(session);
      const cible = essais.moteur.un('users', cibleId);
      const proposes = simple(page.Autorisations.gestesSurLaNomination(cible.uuid));
      const nom = `${session.nom} → ${cible.name}`;
      if (cible.societe_id !== lecteur.societe_id) {
        assert.deepEqual(proposes, [], `${nom} : un compte d'une autre société ne donne aucun geste`);
      }
      for (const cle of GESTES_D_UNE_NOMINATION) {
        const accepte = await tenter(essais, bilan, cle, cle, { compte: cible.uuid, ...nominationLue(essais.moteur, cible) });
        assert.equal(proposes.includes(cle), accepte, `${nom} : ${cle} ${accepte ? 'accepté par le serveur mais pas proposé' : 'proposé mais refusé par le serveur'}`);
        if (accepte) {
          acceptes.push(`${nom} : ${cle}`);
          essais.neuve();
          essais.connecter(session);
        }
      }
    }
  }
  /* L'établissement de la nomination fermé par le propriétaire : son équipe ne change plus. Pour chaque session de la
     société de K. Benali, proposé ⇔ accepté de même : « Garder » reste au propriétaire, « Annuler la nomination » n'est
     proposé à personne, et le serveur le refuse. */
  const benali = essais.moteur.lire('users').find((ligne) => ligne.name === 'K. Benali');
  const haddad = sessions.find((session) => session.nom === 'S. Haddad (societe)');
  const fermerLEtablissementDeLaNomination = async () => {
    essais.neuve();
    assert.ok(essais.connecter(haddad), 'S. Haddad se connecte à l’espace de la société');
    const affectation = essais.moteur.lire('affectations', { user_id: benali.id }).find((ligne) => ligne.avant_la_nomination !== null);
    const fermeture = await essais.appeler('etablissement.fermer', { etablissement: essais.moteur.un('etablissements', affectation.etablissement_id).uuid, motif: 'temporaire', mot_de_passe: motDePasseDe(essais, essais.moteur.un('users', haddad.compte)) });
    assert.ok(fermeture.ok, `S. Haddad ferme l’établissement de la nomination (${JSON.stringify(fermeture)})`);
  };
  const acceptesFerme = [];
  let sessionsFerme = 0;
  for (const session of sessions.filter((ligne) => essais.moteur.un('users', ligne.compte).societe_id === benali.societe_id)) {
    await fermerLEtablissementDeLaNomination();
    if (!essais.connecter(session)) {
      continue;
    }
    sessionsFerme += 1;
    const proposes = simple(page.Autorisations.gestesSurLaNomination(benali.uuid));
    for (const cle of GESTES_D_UNE_NOMINATION) {
      const accepte = await tenter(essais, bilan, cle, cle, { compte: benali.uuid, ...nominationLue(essais.moteur, benali) });
      assert.equal(proposes.includes(cle), accepte, `établissement fermé, ${session.nom} → K. Benali : ${cle} ${accepte ? 'accepté par le serveur mais pas proposé' : 'proposé mais refusé par le serveur'}`);
      if (accepte) {
        acceptesFerme.push(`${session.nom} : ${cle}`);
        await fermerLEtablissementDeLaNomination();
        essais.connecter(session);
      }
    }
  }
  essais.deconnecter();
  contexte.diagnostic(`tentatives : ${JSON.stringify(bilan)} ; acceptées : ${JSON.stringify(acceptes)} ; établissement fermé, sur ${sessionsFerme} sessions, acceptées : ${JSON.stringify(acceptesFerme)}`);
  assert.ok(sessionsFerme > 1, `établissement fermé : des sessions de la société essayées (${sessionsFerme})`);
  assert.ok(acceptesFerme.includes('S. Haddad (societe) : compte.garder_nomination'), `établissement fermé : « Garder » reste au propriétaire (${JSON.stringify(acceptesFerme)})`);
  assert.ok(acceptesFerme.every((ligne) => ligne.endsWith('compte.garder_nomination')), `établissement fermé : « Annuler la nomination » n’est accepté pour personne (${JSON.stringify(acceptesFerme)})`);
  assert.equal(paires, PAIRES_DE_COMPTES, 'les paires lecteur → compte essayées');
  GESTES_D_UNE_NOMINATION.forEach((cle) => assert.ok(bilan[cle].acceptes > 0 && bilan[cle].refuses > 0, `${cle} : des tentatives acceptées et refusées (${JSON.stringify(bilan[cle])})`));
  /* K. Benali, nommé par L. Fontaine : le propriétaire le garde ou l'annule, dans l'espace de la société comme dans
     l'établissement de la nomination ; L. Fontaine annule la sienne ; personne d'autre. */
  assert.ok(acceptes.length > 0 && acceptes.every((ligne) => / → K\. Benali : /u.test(ligne)), JSON.stringify(acceptes));
  assert.ok(acceptes.includes('S. Haddad (societe) → K. Benali : compte.garder_nomination') && acceptes.includes('S. Haddad (societe) → K. Benali : compte.annuler_nomination'), JSON.stringify(acceptes));
  assert.ok(acceptes.includes('L. Fontaine (societe) → K. Benali : compte.annuler_nomination') && !acceptes.some((ligne) => ligne.startsWith('L. Fontaine') && ligne.endsWith('garder_nomination')), JSON.stringify(acceptes));
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : sans session, ni compte ni établissement ne donnent de geste', () => {
  const essais = ouvrirLesEssais();
  const { page, moteur } = essais;
  const compte = moteur.lire('users', { role_societe: 'membre' })[0];
  const etablissement = moteur.lire('etablissements')[0];
  assert.deepEqual(simple([page.Autorisations.gestesSur(compte.uuid, undefined), page.Autorisations.casesModifiables(compte.uuid, undefined), page.Autorisations.gestesSurLEtablissement(etablissement.uuid), page.Autorisations.gestesDeLaSociete(), page.Autorisations.gestesSurLaNomination(compte.uuid)]), [[], [], [], [], []]);
});

test('gestes des écrans : la façade du catalogue ne donne d’un geste que son nom et ses espaces, jamais avant (qui lit le répertoire Sirene), cible, action, rejouer ni confirmation (D2)', () => {
  const { page } = ouvrirLesEssais();
  const facade = page.GESTES_DES_ECRANS;
  assert.equal(Object.isFrozen(facade), true);
  assert.deepEqual(Object.keys(facade).sort(), ['ESPACES', 'declarer', 'definition', 'estScelle', 'noms']);
  assert.deepEqual(simple(facade.noms()), simple(page.GESTES.noms()));
  assert.deepEqual(simple(facade.ESPACES), simple(page.GESTES.ESPACES));
  assert.equal(facade.estScelle(), true);
  assert.throws(() => facade.declarer('essai.apres_le_chargement', { espace: 'public', action: () => ({}) }), (erreur) => erreur.detail.motif === 'gestes_scelles');
  const avecAvant = [];
  for (const nom of page.GESTES.noms()) {
    const complete = page.GESTES.definition(nom);
    const vue = facade.definition(nom);
    assert.deepEqual(Object.keys(vue).sort(), ['espaces', 'nom'], nom);
    assert.deepEqual([vue.nom, simple(vue.espaces)], [nom, simple(complete.espaces)], nom);
    assert.equal(Object.isFrozen(vue) && Object.isFrozen(vue.espaces), true, nom);
    assert.equal(facade.definition(nom), vue, `${nom} : la même vue à chaque appel`);
    ['avant', 'cible', 'action', 'rejouer', 'confirmation', 'autorisation', 'jeton', 'reponse', 'resultat', 'session'].forEach((champ) => assert.equal(champ in vue, false, `${nom} : ${champ}`));
    if (complete.avant !== null) {
      avecAvant.push(nom);
    }
  }
  assert.deepEqual(avecAvant.sort(), ['etablissement.creer', 'etablissement.rouvrir'], 'les gestes qui lisent le répertoire Sirene avant leur transaction');
  for (const absent of ['geste.absent', '', null, undefined, 3]) {
    assert.equal(facade.definition(absent), null, String(absent));
  }
});

/**
 * Les minuteries d'un navigateur données à la page (chargerLaPage, `minuteries`), tenues par le test : chaque rappel
 * attend que le test vide la file. vider() attend les microtâches de la page (sa file est celle de Node : un vm sans
 * microtaskMode la partage), lance chaque minuterie en attente quel que soit son délai (un intervalle, trois fois, puis
 * il s'arrête), attend de nouveau, et recommence tant qu'il en reste ; une file qui ne se vide pas en cent tours est
 * une tâche différée sans fin, et le test échoue. `lancees` compte les rappels lancés.
 */
function minuteriesTenues() {
  const enAttente = new Map();
  let numero = 0;
  const tenues = { lancees: 0 };
  const planifier = (rappel, repete, valeurs) => {
    if (typeof rappel !== 'function') {
      throw new TypeError('une minuterie reçoit une fonction');
    }
    numero += 1;
    enAttente.set(numero, { rappel, repete, valeurs, fois: 0 });
    return numero;
  };
  const annuler = (id) => {
    enAttente.delete(id);
  };
  const globales = {
    setTimeout: (rappel, delai, ...valeurs) => planifier(rappel, false, valeurs),
    clearTimeout: annuler,
    setInterval: (rappel, delai, ...valeurs) => planifier(rappel, true, valeurs),
    clearInterval: annuler,
    queueMicrotask: (rappel) => {
      planifier(rappel, false, []);
    },
    requestAnimationFrame: (rappel) => planifier(rappel, false, [0]),
    cancelAnimationFrame: annuler,
  };
  assert.deepEqual(Object.keys(globales).sort(), [...NOMS_DES_MINUTERIES].sort());
  tenues.globales = globales;
  tenues.vider = async () => {
    for (let tour = 0; tour < 100; tour += 1) {
      await new Promise(setImmediate);
      if (enAttente.size === 0) {
        return;
      }
      const pretes = [...enAttente];
      pretes.forEach(([id, minuterie]) => {
        minuterie.fois += 1;
        if (!minuterie.repete || minuterie.fois >= 3) {
          enAttente.delete(id);
        }
      });
      pretes.forEach(([, minuterie]) => {
        tenues.lancees += 1;
        minuterie.rappel(...minuterie.valeurs);
      });
    }
    assert.fail('une tâche différée de la page se replanifie sans fin');
  };
  return tenues;
}

/** Chaque table du schéma généré (cahier/2), qu'elle soit en service ou non : rien d'écrit à la main. */
function tablesDuSchema(essais) {
  return Object.keys(essais.page.SCHEMA.tables);
}

/**
 * L'empreinte de la base d'une page, sur chaque table du schéma : pour une table en service, le tableau gelé de ses
 * lignes (gardé par le moteur jusqu'au prochain changement de la table, si bien qu'une écriture validée en donne un
 * autre) ; pour une table pas encore en service, ses lignes en texte (aucune) ; avec les compteurs d'identité et de
 * tirages, qu'une écriture même annulée fait avancer.
 */
function empreinteDeLaBase(essais) {
  const enService = essais.moteur.tablesEnService;
  return {
    lignes: tablesDuSchema(essais).map((table) => (enService.includes(table) ? essais.moteur.lignes(table) : JSON.stringify(essais.moteur.lignes(table)))),
    compteurs: JSON.stringify(simple(essais.moteur.compteurs())),
  };
}

function verifierLEmpreinte(essais, avant, appel) {
  const apres = empreinteDeLaBase(essais);
  tablesDuSchema(essais).forEach((table, rang) => assert.equal(apres.lignes[rang], avant.lignes[rang], `${appel} : ${table} n'a pas changé`));
  assert.equal(apres.compteurs, avant.compteurs, `${appel} : aucun compteur n'a avancé`);
}

test('gestes des écrans : l’empreinte couvre chaque table du schéma généré, les tables en service de la page et les autres, et voit une écriture différée par une microtâche ou par une minuterie (D6)', async () => {
  const minuteries = minuteriesTenues();
  const essais = ouvrirLesEssais(() => {}, { minuteries });
  const { page } = essais;
  const tables = tablesDuSchema(essais);
  assert.ok(tables.length > page.TABLES_EN_SERVICE.length, `${tables.length} tables dans le schéma`);
  assert.deepEqual(simple([...essais.moteur.tablesEnService].sort()), simple([...page.TABLES_EN_SERVICE].sort()), 'la base des essais met en service les tables de la page');
  page.TABLES_EN_SERVICE.forEach((table) => assert.ok(tables.includes(table), `${table} est une table du schéma`));
  const etablissement = essais.moteur.lire('etablissements', { statut: 'actif' })[0];
  const ecrire = () => essais.moteur.transaction((tx) => {
    tx.modifier('etablissements', etablissement.id, { telephone: '0400000000' });
  });
  for (const [nom, differer] of [
    ['une promesse', () => page.globalThis.Promise.resolve().then(ecrire)],
    ['queueMicrotask', () => page.globalThis.queueMicrotask(ecrire)],
    ['setTimeout', () => page.globalThis.setTimeout(ecrire, 60000)],
    ['setInterval', () => {
      const id = page.globalThis.setInterval(() => {
        page.globalThis.clearInterval(id);
        ecrire();
      }, 1000);
    }],
    ['requestAnimationFrame', () => page.globalThis.requestAnimationFrame(ecrire)],
  ]) {
    essais.neuve();
    const avant = empreinteDeLaBase(essais);
    differer();
    verifierLEmpreinte(essais, avant, `${nom}, avant la fin des tâches différées`);
    await minuteries.vider();
    assert.notEqual(empreinteDeLaBase(essais).lignes[tables.indexOf('etablissements')], avant.lignes[tables.indexOf('etablissements')], `${nom} : l’écriture différée change l’empreinte`);
  }
  essais.neuve();
  const avant = empreinteDeLaBase(essais);
  const horsService = tables.find((table) => !page.TABLES_EN_SERVICE.includes(table));
  assert.throws(() => essais.moteur.transaction((tx) => tx.inserer(horsService, {})), (erreur) => erreur.detail.motif === 'hors_service', `${horsService} n’est pas en service`);
  assert.equal(empreinteDeLaBase(essais).lignes[tables.indexOf(horsService)], avant.lignes[tables.indexOf(horsService)], `${horsService} : aucune ligne`);
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : aucune fonction de Autorisations ne change la base, même plus tard, par une microtâche ou une minuterie, pour aucune session des données fictives ni aucune cible (D6)', async () => {
  const minuteries = minuteriesTenues();
  const essais = ouvrirLesEssais(enDiffusionPartielle, { minuteries });
  const { page } = essais;
  const photo = JSON.stringify(tablesDuSchema(essais).map((table) => essais.moteur.lignes(table)));
  const sessions = sessionsDesComptes(essais);
  let appels = 0;
  const appeler = async (nom, fonction) => {
    const avant = empreinteDeLaBase(essais);
    fonction();
    appels += 1;
    await minuteries.vider();
    verifierLEmpreinte(essais, avant, nom);
  };
  for (const session of [...sessions, null]) {
    if (session === null) {
      essais.deconnecter();
    } else {
      essais.connecter(session);
    }
    const nom = session === null ? 'sans session' : session.nom;
    await appeler(`${nom} : deLaSociete`, () => page.Autorisations.deLaSociete());
    await appeler(`${nom} : gestesDeLaSociete`, () => page.Autorisations.gestesDeLaSociete());
    await appeler(`${nom} : dans`, () => page.Autorisations.dans());
    await appeler(`${nom} : peut`, () => page.Autorisations.peut('client.view'));
    await appeler(`${nom} : raison`, () => page.Autorisations.raison('client.view'));
    for (const compte of essais.moteur.lire('users')) {
      const etablissement = etablissementDuMembre(essais.moteur, compte);
      const grille = etablissement === null ? undefined : etablissement.uuid;
      await appeler(`${nom} → ${compte.name} : gestesSur`, () => page.Autorisations.gestesSur(compte.uuid, grille));
      await appeler(`${nom} → ${compte.name} : casesModifiables`, () => page.Autorisations.casesModifiables(compte.uuid, grille));
      await appeler(`${nom} → ${compte.name} : gestesSurLaNomination`, () => page.Autorisations.gestesSurLaNomination(compte.uuid));
    }
    for (const etablissement of essais.moteur.lire('etablissements')) {
      await appeler(`${nom} → ${etablissement.code} : gestesSurLEtablissement`, () => page.Autorisations.gestesSurLEtablissement(etablissement.uuid));
      await appeler(`${nom} → ${etablissement.code} : dans`, () => page.Autorisations.dans(etablissement.uuid));
      await appeler(`${nom} → ${etablissement.code} : peut`, () => page.Autorisations.peut('parametres.gerer', { etablissement: etablissement.uuid }));
      await appeler(`${nom} → ${etablissement.code} : raison`, () => page.Autorisations.raison('parametres.gerer', { etablissement: etablissement.uuid }));
    }
  }
  assert.ok(appels > 5000, `chaque fonction de Autorisations appelée pour chaque session et chaque cible (${appels} appels)`);
  assert.equal(minuteries.lancees, 0, 'aucune fonction de Autorisations ne diffère rien');
  assert.equal(JSON.stringify(tablesDuSchema(essais).map((table) => essais.moteur.lignes(table))), photo);
  assert.deepEqual(essais.consignes, []);
});

test('gestes des écrans : le lecteur des gardes lit la base et lève une ErreurTechnique (motif lecture_seule) à toute écriture, avant d’agir (D6)', () => {
  const essais = ouvrirLesEssais();
  const { page, moteur } = essais;
  const lecteur = page.__base.lecteurSansEcriture(moteur);
  assert.equal(Object.isFrozen(lecteur), true);
  const compte = moteur.lire('users')[0];
  assert.equal(lecteur.un('users', compte.id), moteur.un('users', compte.id));
  assert.deepEqual(simple(lecteur.lire('users', { societe_id: compte.societe_id })), simple(moteur.lire('users', { societe_id: compte.societe_id })));
  assert.equal(lecteur.lignes('etablissements'), moteur.lignes('etablissements'));
  const avant = empreinteDeLaBase(essais);
  let appelee = false;
  const ecritures = {
    transaction: () => lecteur.transaction(() => {
      appelee = true;
    }),
    preparer: () => lecteur.preparer(() => {
      appelee = true;
    }),
    charger: () => lecteur.charger([['users', []]]),
    appliquer: () => lecteur.appliquer([]),
    fixerCompteurs: () => lecteur.fixerCompteurs({}),
    inserer: () => lecteur.inserer('notifications', {}),
    modifier: () => lecteur.modifier('users', compte.id, { updated_at: INSTANT }),
    supprimer: () => lecteur.supprimer('users', compte.id),
    vider: () => lecteur.vider('users'),
    verrouiller: () => lecteur.verrouiller('users', compte.id),
    numeroSuivant: () => lecteur.numeroSuivant(1, 'facture', '2027'),
    tirer: () => lecteur.tirer(),
    uuid: () => lecteur.uuid(),
  };
  for (const [nom, ecrire] of Object.entries(ecritures)) {
    assert.throws(ecrire, (erreur) => erreur instanceof page.ErreurTechnique && erreur.detail.motif === 'lecture_seule' && erreur.message.startsWith(`${nom} : `), nom);
  }
  assert.equal(appelee, false, 'la fonction d’une transaction n’est jamais appelée');
  verifierLEmpreinte(essais, avant, 'les écritures du lecteur des gardes');
  /* La mutation du second contrôle (mut2), une garde qui écrit par le lecteur qu'elle reçoit : levée, rien d'écrit. */
  assert.throws(() => lecteur.transaction((t) => {
    t.modifier('users', compte.id, { updated_at: INSTANT });
  }), (erreur) => erreur.detail.motif === 'lecture_seule');
  verifierLEmpreinte(essais, avant, 'une garde qui écrirait');
});
