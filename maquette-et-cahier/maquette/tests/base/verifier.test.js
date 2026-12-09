/* Les contrôles C6, C7, C9, C11 et C17 de outils/verifier.py (plan, 1.16 ; I3, I4, F4 et m5 de la revue du module 1),
   lancés par python3 sur la maquette ou sur une copie à part, dans un dossier temporaire du système :
   - C6 lit la nature et le message de chaque règle dans cahier/6 et échoue une fois par écart, dans les deux sens : une
     règle sans message ni ligne, une ligne « structure » d'une règle qui a son message, une ligne « métier » sans son
     message ou avec un autre, une ligne d'une règle qu'aucune table en service n'a, un précontrôle dont le message
     manque ou est générique (une clé absente parmi plusieurs), une raison inconnue, une raison avec un autre message
     que refus.base.structure, cahier/6 absent ; chaque clé refus.… ou page.… du catalogue classée une fois : une clé
     classée nulle part, classée à la fois dans la colonne Message et hors de la base, deux fois hors de la base, une
     ligne hors de la base pour une clé absente du catalogue ; la maquette telle quelle passe ;
   - C11 compare cahier/6 à SCHEMA dans les deux sens : une règle en service sans ligne, une ligne d'une règle absente
     de SCHEMA ou d'une table qui n'est pas en service, une ligne en double, une autre sorte, une autre partie, une
     ligne illisible (une ligne hors de la base comprise), une règle absente de SCHEMA dans la section des phrases, une
     section absente, cahier/6 absent ; chaque test cité existe : un nom de regles.test.js inventé, un scénario
     inventé, un fichier inconnu, le test d'une clé cité avec l'autre portée ; la ligne d'une clé éprouvée par
     cles-de-la-societe.test.js sans son test, un gabarit retiré de son fichier ; un faux cahier/6 échoue dans les deux
     sens, la maquette telle quelle passe ;
   - C7 refuse chaque nom interdit d'un faux app-essai.js, un échec par appel, et le moteur hors de la liste blanche
     de demonstration.js ;
   - C9 refuse un écouteur branché par addEventListener, en propriété on…, en attribut on…= d'une balise d'un gabarit
     HTML (entre guillemets ou sans, en minuscules ou en majuscules, après une expression ${…} qui contient un « > »), ou par ecouter avec un gestionnaire non marqué, et un aiguillage qui écrit dans S ; il accepte les gestionnaires marqués, nommés marqués et de registre ;
   - troisième contrôle : C7 refuse chaque contournement de la sonde t08 (this, (0, eval), import(…)) et le compteur du
     serveur, et exige 'use strict' en tête de chaque app-*.js, dont la concaténation se lit en mode strict (sonde
     t08b) ; C9 refuse dans l'action d'un geste à jeton tout contrôle de son auteur (E1) ;
   - C17 (décision de l'éditeur du 08/12/2026) lit la liste de référence figée de cahier/8 et refuse, sur un petit
     dépôt fictif, un chemin de la liste oublié dans cahier/8 (une ligne de 0-index.md ne compte pas), cité deux fois,
     un chemin cité hors de la liste, cahier/8 ou sa liste absents, une liste vide, sans commit dans son en-tête, mal
     triée, en double ou à chemin à espaces ; tant que le code n'a pas commencé, il compare la liste à « git ls-files »
     dans les deux sens (fichier ajouté, fichier manquant) sur un vrai petit dépôt git, ne compte pas
     maquette-et-cahier/, .claude/, notes/ ni CLAUDE.md, s'arrête de comparer quand le code a commencé et échoue hors
     d'un dépôt git ; le dépôt lui-même passe, avec ses 2109 chemins ;
   - C18 rapproche les tests de tests/ (PHPUnit et Pest) de leur état des lieux, cahier/7-tests-de-piliqi/tests-existants/ :
     la copie elle-même passe ; sur un faux tests/ et son faux état des lieux, dans un dossier temporaire, l'état des lieux
     juste passe, et un test oublié, une entrée en double, une entrée d'un test inexistant, une entrée sans sort, sans
     module, avec la clé d'une entrée absente du fichier du module 1 ou une clé au lieu de « à reprendre par le module N »,
     un titre PHPUnit donné à un test Pest, un fichier sans état des lieux, un état des lieux sans fichier, un titre ou un
     sort du fichier manquant échouent chacun une fois ; dans l'autre sens, par le champ « Tests existants repris » des
     entrées du faux cahier/7, un test repris qu'aucune entrée ne cite, un test cité par deux entrées, une citation d'un
     test ou d'un fichier inexistants, une citation qui n'a pas la forme d'une citation, une méthode citée « description »
     ou un test Pest cité `méthode`, un test cité deux fois par la même entrée, la citation d'un test « retirer », et une
     citation par une entrée que la clé du test ne nomme pas (une autre entrée du même fichier, l'entrée de l'autre
     fichier, un test d'un module pas encore écrit) échouent chacune une fois. */
'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync } = require('node:child_process');
const vm = require('node:vm');
const { DOSSIER_DE_LA_MAQUETTE } = require('./charger.js');

const DOSSIER_DES_OUTILS = path.join(DOSSIER_DE_LA_MAQUETTE, 'outils');

/** Lance un programme Python qui importe verifier et imprime un JSON ; rend ce JSON. */
function python(programme) {
  const entete = ['import json, sys', `sys.path.insert(0, ${JSON.stringify(DOSSIER_DES_OUTILS)})`, 'import verifier'].join('\n');
  const env = { ...process.env, PYTHONDONTWRITEBYTECODE: '1', PATH: path.dirname(process.execPath) + path.delimiter + (process.env.PATH || '') };
  const sortie = execFileSync('python3', ['-B', '-c', `${entete}\n${programme}`], { encoding: 'utf8', env, maxBuffer: 64 * 1024 * 1024 });
  return JSON.parse(sortie);
}

/** Une maquette à part, dans un dossier temporaire : demo/ avec les fichiers donnés ; rend le dossier de la maquette. */
function maquetteAPart(fichiers) {
  const racine = fs.mkdtempSync(path.join(os.tmpdir(), 'piliqi-verifier-'));
  const maquette = path.join(racine, 'maquette');
  fs.mkdirSync(path.join(maquette, 'demo'), { recursive: true });
  Object.entries(fichiers).forEach(([nom, texte]) => {
    fs.mkdirSync(path.dirname(path.join(maquette, 'demo', nom)), { recursive: true });
    fs.writeFileSync(path.join(maquette, 'demo', nom), texte, 'utf8');
  });
  return { maquette, retirer: () => fs.rmSync(racine, { recursive: true, force: true }) };
}

const DEMONSTRATION = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'demonstration.js'), 'utf8');

/** Les fonctions Python des essais de cahier/6 : `essai(controle, changement)` lance le contrôle sur une copie de
    cahier/6 que `changement` a changée (None : pas de cahier/6), dans un dossier temporaire, et rend ses échecs, sans
    ceux des clés de message du catalogue ; `changer`, `retirer`, `doubler`, `ajouter_apres` et `deplacer_apres`
    changent la ligne d'une règle, la première qui commence par son nom (celle de sa section de partie). */
const ESSAIS_DE_CAHIER_6 = [
  'import pathlib, shutil, tempfile',
  `c = verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})`,
  'vrai = (c["cahier"] / verifier.CORRESPONDANCE).read_text(encoding="utf-8")',
  'def essai(controle, changement):',
  '    dossier = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-cahier6-"))',
  '    try:',
  '        texte = changement(vrai)',
  '        if texte is not None:',
  '            (dossier / verifier.CORRESPONDANCE).write_text(texte, encoding="utf-8")',
  '        copie = dict(c)',
  '        copie["cahier"] = dossier',
  '        del verifier.NOTES[:]',
  '        return [e for e in controle(copie) if not e.startswith("C6 : la clé de message")]',
  '    finally:',
  '        shutil.rmtree(dossier)',
  'def ligne(texte, regle):',
  '    return next(l for l in texte.split("\\n") if l.startswith("| `" + regle + "` | "))',
  'def changer(regle, avant, apres):',
  '    def changement(texte):',
  '        l = ligne(texte, regle)',
  '        assert avant in l, (regle, avant)',
  '        return texte.replace(l, l.replace(avant, apres, 1), 1)',
  '    return changement',
  'def retirer(regle):',
  '    return lambda texte: texte.replace(ligne(texte, regle) + "\\n", "", 1)',
  'def doubler(regle):',
  '    return lambda texte: texte.replace(ligne(texte, regle), ligne(texte, regle) + "\\n" + ligne(texte, regle), 1)',
  'def ajouter_apres(regle, nouvelle):',
  '    return lambda texte: texte.replace(ligne(texte, regle), ligne(texte, regle) + "\\n" + nouvelle, 1)',
  'def deplacer_apres(regle, cible):',
  '    def changement(texte):',
  '        deplacee = ligne(texte, regle)',
  '        texte = texte.replace(deplacee + "\\n", "", 1)',
  '        return texte.replace(ligne(texte, cible), ligne(texte, cible) + "\\n" + deplacee, 1)',
  '    return changement',
].join('\n');

const STATUT = 'users_statut_connu';
const SIRET = 'etablissements_siret_par_societe';
const PORTEE = 'affectations_portee_de_l_administrateur';
const MEME_ROLE = 'refus.comptes.meme_role';
const ACCES = 'users_societe_id_acces_redonne_par_foreign';
const TITRE_ACCES = `users.${ACCES} : la ligne d'une autre société est refusée par la base`;

test('C6 : la maquette passe ; chaque écart de cahier/6 au catalogue et au code, dans un sens comme dans l\'autre, échoue une fois', () => {
  const resultats = python([
    ESSAIS_DE_CAHIER_6,
    'C6 = verifier.c6_messages',
    'resultats = {',
    '  "telle_quelle": essai(C6, lambda t: t),',
    `  "retiree": essai(C6, retirer("${STATUT}")),`,
    `  "structure_avec_son_message": essai(C6, changer("${SIRET}", "unicité · métier | ", "unicité · structure · valeur du code | ")),`,
    `  "metier_sans_message": essai(C6, changer("${STATUT}", "contrôle · structure · valeur du code | ", "contrôle · métier | ")),`,
    `  "metier_autre_message": essai(C6, changer("${SIRET}", "\`refus.etablissements.${SIRET}\`", "\`refus.base.structure\`")),`,
    `  "inexistante": essai(C6, ajouter_apres("${SIRET}", ligne(vrai, "${SIRET}").replace("\`${SIRET}\`", "\`regle_inexistante\`"))),`,
    `  "precontrole_sans_message": essai(C6, lambda t: changer("${STATUT}", "\`refus.base.structure\`", "\`refus.comptes.message_absent\`")(changer("${STATUT}", "structure · valeur du code | ", "structure · précontrôle | ")(t))),`,
    `  "precontrole_generique": essai(C6, changer("${STATUT}", "structure · valeur du code | ", "structure · précontrôle | ")),`,
    `  "raison_inconnue": essai(C6, changer("${STATUT}", "structure · valeur du code | ", "structure · parce que | ")),`,
    `  "raison_autre_message": essai(C6, changer("${STATUT}", "\`refus.base.structure\`", "\`refus.comptes.pas_actif\`")),`,
    `  "precontrole_une_cle_absente": essai(C6, changer("${PORTEE}", "| \`refus.administrateurs.portee_vide\` |", "| \`refus.administrateurs.portee_vide\` ; \`refus.comptes.message_absent\` |")),`,
    '  "absent": essai(C6, lambda t: None),',
    `  "cle_classee_nulle_part": essai(C6, retirer("${MEME_ROLE}")),`,
    `  "cle_classee_deux_fois": essai(C6, ajouter_apres("${MEME_ROLE}", "| \`refus.administrateurs.portee_vide\` | ce qui le tient | aucun | aucun |")),`,
    `  "cle_deux_lignes_hors": essai(C6, doubler("${MEME_ROLE}")),`,
    `  "cle_hors_inconnue": essai(C6, ajouter_apres("${MEME_ROLE}", "| \`refus.inventee.cle\` | ce qui le tient | aucun | aucun |")),`,
    '}',
    'print(json.dumps(resultats, ensure_ascii=False))',
  ].join('\n'));
  assert.deepEqual(resultats.telle_quelle, []);
  const uneFois = (nom, motif) => {
    assert.equal(resultats[nom].length, 1, `${nom} : ${JSON.stringify(resultats[nom])}`);
    assert.match(resultats[nom][0], motif, nom);
  };
  uneFois('retiree', /users_statut_connu de users n'a ni message refus\.users\.users_statut_connu ni ligne dans cahier\/6/u);
  uneFois('structure_avec_son_message', /etablissements_siret_par_societe de etablissements a son message refus\.etablissements\.etablissements_siret_par_societe et est « structure »/u);
  uneFois('metier_sans_message', /users_statut_connu de users est « métier » \(cahier\/6, ligne \d+\) et n'a pas son message refus\.users\.users_statut_connu/u);
  /* Son message propre, retiré de la colonne Message, n'est plus classé nulle part : le second échec du même écart. */
  assert.equal(resultats.metier_autre_message.length, 2, JSON.stringify(resultats.metier_autre_message));
  assert.match(resultats.metier_autre_message[0], /est « métier » \(cahier\/6, ligne \d+\) et sa colonne Message donne refus\.base\.structure ; y écrire refus\.etablissements\.etablissements_siret_par_societe/u);
  assert.match(resultats.metier_autre_message[1], /^C6 : la clé refus\.etablissements\.etablissements_siret_par_societe du catalogue n'est classée nulle part dans cahier\/6/u);
  uneFois('inexistante', /donne une nature à la règle regle_inexistante de etablissements, qui n'est la règle d'aucune table en service/u);
  uneFois('precontrole_sans_message', /le précontrôle de la règle users_statut_connu de users \(cahier\/6, ligne \d+\) refuse par refus\.comptes\.message_absent, absente du catalogue ou du code/u);
  uneFois('precontrole_generique', /refuse par refus\.base\.structure, absente du catalogue ou du code, ou générique/u);
  uneFois('raison_inconnue', /la raison « parce que » de la règle users_statut_connu de users/u);
  /* refus.comptes.pas_actif a sa ligne hors de la base : écrite aussi dans la colonne Message, elle est classée deux fois. */
  assert.equal(resultats.raison_autre_message.length, 2, JSON.stringify(resultats.raison_autre_message));
  assert.match(resultats.raison_autre_message[0], /est « structure · valeur du code » \(cahier\/6, ligne \d+\) et sa colonne Message donne refus\.comptes\.pas_actif ; y écrire refus\.base\.structure/u);
  assert.match(resultats.raison_autre_message[1], /^C6 : la clé refus\.comptes\.pas_actif est le message d'une règle et a aussi sa ligne hors de la base dans cahier\/6 \(ligne \d+\)/u);
  uneFois('absent', /cahier\/6-correspondance-base-maquette\.md n'existe pas ; C6 y lit la nature/u);
  uneFois('precontrole_une_cle_absente', /le précontrôle de la règle affectations_portee_de_l_administrateur de affectations \(cahier\/6, ligne \d+\) refuse par refus\.comptes\.message_absent, absente du catalogue ou du code/u);
  uneFois('cle_classee_nulle_part', /^C6 : la clé refus\.comptes\.meme_role du catalogue n'est classée nulle part dans cahier\/6 : ni dans la colonne Message d'une règle, ni dans « Contrôles hors de la base » ou « Tenues par le type de leur colonne »/u);
  uneFois('cle_classee_deux_fois', /^C6 : la clé refus\.administrateurs\.portee_vide est le message d'une règle et a aussi sa ligne hors de la base dans cahier\/6 \(ligne \d+\)/u);
  uneFois('cle_deux_lignes_hors', /^C6 : la clé refus\.comptes\.meme_role a 2 lignes hors de la base dans cahier\/6 \(lignes (\d+), (?!\1)\d+\)/u);
  uneFois('cle_hors_inconnue', /^C6 : cahier\/6 \(ligne \d+\) classe la clé refus\.inventee\.cle, absente de demo\/messages-fr\.json/u);
});

test('C10 : la maquette passe ; une ligne de la table 1.7 en moins ou en double, une fonction LP marquée deux fois, ou un compte de la règle faux, échoue', () => {
  const resultats = python([
    'import pathlib, re, tempfile',
    `c = verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})`,
    'plan = c["plan"].read_text(encoding="utf-8")',
    'lectures = (c["base"] / "lectures-permises.js").read_text(encoding="utf-8")',
    'def essai(texte_du_plan=None, texte_des_lectures=None, compte=None):',
    '    dossier = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-c10-"))',
    '    copie = dict(c)',
    '    if texte_du_plan is not None:',
    '        (dossier / "plan.md").write_text(texte_du_plan, encoding="utf-8")',
    '        copie["plan"] = dossier / "plan.md"',
    '    if texte_des_lectures is not None:',
    '        (dossier / "lectures-permises.js").write_text(texte_des_lectures, encoding="utf-8")',
    '        copie["base"] = dossier',
    '    avant = verifier.LECTURES_PERMISES_DE_LA_REGLE',
    '    if compte is not None:',
    '        verifier.LECTURES_PERMISES_DE_LA_REGLE = compte',
    '    try:',
    '        return verifier.c10_lectures_permises(copie)',
    '    finally:',
    '        verifier.LECTURES_PERMISES_DE_LA_REGLE = avant',
    'derniere = [l for l in plan.splitlines() if re.match(r"^\\|\\s*LP-\\d{2}\\s*\\|", l)][-1]',
    'marque = re.search(r"/\\* LP-\\d{2} \\*/", lectures).group(0)',
    'print(json.dumps({',
    '  "telle_quelle": essai(),',
    '  "ligne_en_moins": essai(texte_du_plan=plan.replace(derniere + "\\n", "", 1)),',
    '  "ligne_en_double": essai(texte_du_plan=plan.replace(derniere + "\\n", derniere + "\\n" + derniere + "\\n", 1)),',
    '  "marque_doublee": essai(texte_des_lectures=lectures + "\\n" + marque + "\\n"),',
    '  "compte_faux": essai(compte=verifier.LECTURES_PERMISES_DE_LA_REGLE - 1),',
    '}))',
  ].join('\n'));
  assert.deepEqual(resultats.telle_quelle, []);
  assert.ok(resultats.ligne_en_moins.some((e) => /a 64 lignes ; la règle isolation-et-lectures\.md en a 65/u.test(e)), resultats.ligne_en_moins.join('\n'));
  assert.ok(resultats.ligne_en_double.some((e) => /sans trou ni doublon/u.test(e)), resultats.ligne_en_double.join('\n'));
  assert.ok(resultats.marque_doublee.some((e) => /marque LP-\d{2} plus d'une fois/u.test(e)), resultats.marque_doublee.join('\n'));
  assert.ok(resultats.compte_faux.some((e) => /a 65 lignes ; la règle isolation-et-lectures\.md en a 64/u.test(e)), resultats.compte_faux.join('\n'));
  assert.ok(resultats.compte_faux.some((e) => /entrées feuilles de lectures permises \(verifier\.py en attend 64\)/u.test(e)), resultats.compte_faux.join('\n'));
});

test('C11 : la maquette passe ; chaque écart entre cahier/6 et SCHEMA, dans un sens comme dans l\'autre, échoue une fois', () => {
  const resultats = python([
    ESSAIS_DE_CAHIER_6,
    'C11 = verifier.c11_correspondance',
    'donnees = verifier.introspection(c)',
    'hors_service = next(t for t in donnees["tables"] if t not in donnees["tables_en_service"] and donnees["regles"][t]["unicites"])',
    'regle_hors_service = donnees["regles"][hors_service]["unicites"][0]',
    'resultats = {',
    '  "telle_quelle": essai(C11, lambda t: t),',
    '  "notes": list(verifier.NOTES),',
    `  "regle_sans_ligne": essai(C11, retirer("${STATUT}")),`,
    `  "ligne_sans_regle": essai(C11, ajouter_apres("${STATUT}", ligne(vrai, "${STATUT}").replace("\`${STATUT}\`", "\`users_statut_inconnu\`"))),`,
    `  "table_hors_service": essai(C11, ajouter_apres("${STATUT}", ligne(vrai, "${STATUT}").replace("\`${STATUT}\` | users | contrôle", "\`" + regle_hors_service + "\` | " + hors_service + " | unicité"))),`,
    `  "doublon": essai(C11, doubler("${STATUT}")),`,
    `  "autre_sorte": essai(C11, changer("${STATUT}", "| contrôle · structure", "| clé · structure")),`,
    `  "autre_partie": essai(C11, deplacer_apres("notifications_pkey", "${STATUT}")),`,
    `  "illisible": essai(C11, changer("${STATUT}", "contrôle · structure · valeur du code", "contrôle")),`,
    '  "phrase_sans_regle": essai(C11, lambda t: t.replace("`rachats.rachats_lot_dans_son_total`", "`rachats.rachats_lot_inexistant`", 1)),',
    '  "phrase_table_inconnue": essai(C11, lambda t: t.replace("`rachats.rachats_lot_dans_son_total`", "`table_inconnue.regle`", 1)),',
    '  "phrase_illisible": essai(C11, lambda t: t.replace("`rachats.rachats_lot_dans_son_total`", "rachats_lot_dans_son_total", 1)),',
    '  "section_absente": essai(C11, lambda t: t.replace("\\n## Démonstration seule\\n", "\\n## Démonstration\\n", 1)),',
    '  "absent": essai(C11, lambda t: None),',
    `  "hors_illisible": essai(C11, lambda t: t.replace("| \`${MEME_ROLE}\` | ", "| ${MEME_ROLE} | ", 1)),`,
    `  "nom_invente": essai(C11, changer("${STATUT}", "« users.users_statut_connu refuse : un statut vide »", "« users.users_statut_connu refuse : un statut inventé »")),`,
    `  "scenario_invente": essai(C11, changer("${STATUT}", "« scénario : statut : la session d'un compte suspendu ne tient plus »", "« scénario : statut : la session d'un compte inventé »")),`,
    `  "fichier_inconnu": essai(C11, changer("${STATUT}", "\`gestes.test.js\` · « scénario : statut : la session", "\`inconnu.test.js\` · « scénario : statut : la session")),`,
    `  "cle_sans_son_test": essai(C11, changer("${ACCES}", " ; \`cles-de-la-societe.test.js\` · « ${TITRE_ACCES} »", "")),`,
    `  "cle_autre_portee": essai(C11, changer("${ACCES}", "« ${TITRE_ACCES} »", "« ${TITRE_ACCES.replace('d\'une autre société', 'd\'un autre établissement')} »")),`,
    '}',
    'print(json.dumps(resultats, ensure_ascii=False))',
  ].join('\n'));
  assert.deepEqual(resultats.telle_quelle, []);
  assert.equal(resultats.notes.filter((note) => note.startsWith('C11 : ')).length, 1, 'le sens « phrase → ligne » qui attend se dit dans NOTES');
  const uneFois = (nom, motif) => {
    assert.equal(resultats[nom].length, 1, `${nom} : ${JSON.stringify(resultats[nom])}`);
    assert.match(resultats[nom][0], motif, nom);
  };
  uneFois('regle_sans_ligne', /^C11 : la règle users_statut_connu de users n'a pas de ligne dans cahier\/6 ; l'y écrire, dans la section de la partie 1$/u);
  uneFois('ligne_sans_regle', /^C11 : cahier\/6 \(ligne \d+\) nomme la règle users_statut_inconnu de users, absente de SCHEMA/u);
  uneFois('table_hors_service', /a une ligne pour la règle .+, table qui n'est pas en service/u);
  uneFois('doublon', /^C11 : la règle users_statut_connu de users a deux lignes dans cahier\/6 \(lignes (\d+) et (?!\1)\d+\)/u);
  uneFois('autre_sorte', /users_statut_connu de users est « contrôle » dans SCHEMA et « clé » dans cahier\/6/u);
  uneFois('autre_partie', /la règle notifications_pkey de notifications est dans la section de la partie 1 de cahier\/6 \(ligne \d+\), et sa table dans la partie 12 de cahier\/2/u);
  assert.equal(resultats.illisible.length, 2, JSON.stringify(resultats.illisible));
  assert.match(resultats.illisible[0], /^C11 : la ligne \d+ de cahier\/6 est illisible : la nature s'écrit/u);
  assert.match(resultats.illisible[1], /la règle users_statut_connu de users n'a pas de ligne dans cahier\/6/u);
  uneFois('phrase_sans_regle', /la phrase de `achats-et-stock\.md` \(cahier\/6, ligne \d+\) nomme la règle rachats_lot_inexistant de rachats, absente de SCHEMA/u);
  uneFois('phrase_table_inconnue', /nomme la règle regle de table_inconnue, absente de SCHEMA/u);
  uneFois('phrase_illisible', /^C11 : la ligne \d+ de cahier\/6 est illisible : les règles s'écrivent `table\.règle`/u);
  uneFois('section_absente', /^C11 : cahier\/6 n'a pas de section « Démonstration seule »/u);
  uneFois('absent', /^C11 : cahier\/6-correspondance-base-maquette\.md n'existe pas/u);
  uneFois('hors_illisible', /^C11 : la ligne \d+ de cahier\/6 est illisible : la clé s'écrit `refus\.…` ou `page\.…`$/u);
  uneFois('nom_invente', /^C11 : cahier\/6 \(ligne \d+\) cite le test « users\.users_statut_connu refuse : un statut inventé » de regles\.test\.js, qui n'existe pas/u);
  uneFois('scenario_invente', /^C11 : cahier\/6 \(ligne \d+\) cite le test « scénario : statut : la session d'un compte inventé » de gestes\.test\.js, qui n'existe pas/u);
  uneFois('fichier_inconnu', /^C11 : cahier\/6 \(ligne \d+\) cite inconnu\.test\.js, qui n'est pas un fichier de tests\/base\//u);
  uneFois('cle_sans_son_test', /^C11 : la clé users_societe_id_acces_redonne_par_foreign de users est éprouvée par cles-de-la-societe\.test\.js ; sa ligne de cahier\/6 \(ligne \d+\) ne cite pas « users\.users_societe_id_acces_redonne_par_foreign : la ligne d'une autre société est refusée par la base »/u);
  /* Le titre d'une clé se compose depuis sa portée : cité avec l'autre, il n'existe pas, et la ligne n'a plus le sien. */
  assert.equal(resultats.cle_autre_portee.length, 2, JSON.stringify(resultats.cle_autre_portee));
  assert.match(resultats.cle_autre_portee[0], /cite le test « users\.users_societe_id_acces_redonne_par_foreign : la ligne d'un autre établissement est refusée par la base » de cles-de-la-societe\.test\.js, qui n'existe pas/u);
  assert.match(resultats.cle_autre_portee[1], /^C11 : la clé users_societe_id_acces_redonne_par_foreign de users est éprouvée par cles-de-la-societe\.test\.js ; sa ligne de cahier\/6 \(ligne \d+\) ne cite pas/u);
});

test('C11 : un gabarit que cahier/6 suppose, retiré de son fichier de tests, échoue une fois chacun', () => {
  const echecs = python([
    'import pathlib, shutil, tempfile',
    `c = verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})`,
    'donnees = verifier.introspection(c)',
    'racine = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-gabarits-"))',
    'try:',
    '    copie = dict(c)',
    '    copie["maquette"] = racine',
    '    shutil.copytree(c["maquette"] / "tests" / "base", racine / "tests" / "base")',
    '    telle_quelle = verifier.noms_des_tests(copie, donnees)[1]',
    '    for fichier, gabarit in (("gestes.test.js", verifier.GABARIT_DES_SCENARIOS), (verifier.FICHIER_DES_CLES, verifier.GABARIT_DES_CLES)):',
    '        chemin = racine / "tests" / "base" / fichier',
    '        texte = chemin.read_text(encoding="utf-8")',
    '        assert texte.count(gabarit) == 1, fichier',
    '        chemin.write_text(texte.replace(gabarit, gabarit.replace(" : ", " - ", 1)), encoding="utf-8")',
    '    print(json.dumps([telle_quelle, verifier.noms_des_tests(copie, donnees)[1]], ensure_ascii=False))',
    'finally:',
    '    shutil.rmtree(racine)',
  ].join('\n'));
  assert.deepEqual(echecs[0], []);
  assert.equal(echecs[1].length, 2, JSON.stringify(echecs[1]));
  assert.match(echecs[1][0], /^C11 : le gabarit `\$\{table\}\.\$\{cle\.nom\} : la ligne .+ n'est plus dans tests\/base\/cles-de-la-societe\.test\.js/u);
  assert.match(echecs[1][1], /^C11 : le gabarit `scénario : \$\{nom\}` n'est plus dans tests\/base\/gestes\.test\.js/u);
});

test('C11 : un faux cahier/6 échoue dans les deux sens : ses règles inventées, et chaque règle en service qu\'il oublie', () => {
  const faux = [
    '# Correspondance entre la base et la maquette',
    '',
    '## Partie 1 · Socle : sociétés, établissements, comptes',
    '',
    '| Règle | Table | Nature | Réaction de la maquette | Message | Test de la maquette | Test de PILIQI |',
    '| --- | --- | --- | --- | --- | --- | --- |',
    '| `users_statut_connu` | users | contrôle · structure · valeur du code | réaction | `refus.base.structure` | aucun | aucun |',
    '| `users_couleur_preferee` | users | contrôle · métier | réaction | `refus.users.users_couleur_preferee` | aucun | aucun |',
    '',
    '## Contrôles hors de la base',
    '',
    '## Tenues par le type de leur colonne',
    '',
    '## Ce que la maquette ne prouve pas',
    '',
    '## Ce que les règles disent que la base refuse',
    '',
    '| Fichier | Phrase | Règles de `cahier/2` | État |',
    '| --- | --- | --- | --- |',
    '| `cabinets.md` | « la base refuse tout » | `users.users_regle_inventee` | tenue |',
    '',
    '## Démonstration seule',
    '',
  ].join('\n');
  const [echecs, attendues] = python([
    ESSAIS_DE_CAHIER_6,
    `echecs = essai(verifier.c11_correspondance, lambda t: ${JSON.stringify(faux)})`,
    'attendues = len(verifier.regles_en_service(verifier.introspection(c)))',
    'print(json.dumps([echecs, attendues], ensure_ascii=False))',
  ].join('\n'));
  assert.ok(echecs.some((echec) => /nomme la règle users_couleur_preferee de users, absente de SCHEMA/u.test(echec)), 'ligne → règle');
  assert.ok(echecs.some((echec) => /nomme la règle users_regle_inventee de users, absente de SCHEMA/u.test(echec)), 'phrase → règle');
  const oubliees = echecs.filter((echec) => /n'a pas de ligne dans cahier\/6/u.test(echec));
  assert.equal(oubliees.length, attendues - 1, 'règle → ligne : chaque règle en service sauf users_statut_connu');
  assert.ok(!echecs.some((echec) => echec.includes('users_statut_connu de users n\'a pas de ligne')));
  assert.equal(echecs.length, oubliees.length + 2);
});

/** Les appels qu'un écran ne fait jamais (C7), un par ligne du faux app-essai.js, avec le nom que C7 donne. */
const APPELS_INTERDITS = Object.freeze([
  ['const tous = Demonstration.comptes();', 'Demonstration.comptes'],
  ['const tous2 = Demonstration[\'comptes\']();', 'Demonstration.comptes'],
  ['const lu = window.__piliqi.lire(\'users\');', '__piliqi'],
  ['const fictives = FICTIF.generer(\'2027-12-03\');', 'FICTIF'],
  ['Persistance.reinitialiser();', 'Persistance'],
  ['const m = Moteur.creer(null, [], {});', 'Moteur'],
  ['DECLENCHEURS.ajouter(\'x\', {});', 'DECLENCHEURS'],
  ['GESTES.declarer(\'x\', {});', 'GESTES.declarer'],
  ['const s = window.sessionStorage;', 'sessionStorage'],
  ['const b = indexedDB.open(\'x\');', 'indexedDB'],
  ['Session.brancherStockage(null);', 'Session.brancherStockage'],
  ['const g = globalThis[\'__ba\' + \'se\'];', 'globalThis['],
  ['const w = window[\'__ba\' + \'se\'];', 'window['],
  ['const lignes = moteur.lignes(\'users\');', 'moteur'],
  ['const t = SCHEMA.tables;', 'SCHEMA.tables'],
  ['tx.inserer(\'users\', {});', 'tx.'],
  ['const base = __base;', '__base'],
  /* Les contournements du second contrôle (sonde s08) : un alias, une déstructuration, un code fait d'un texte, un accès
     calculé ou la fenêtre prise comme une valeur, chacun une fois. */
  ['const D = Demonstration;', 'Demonstration'],
  ['const { comptes } = Demonstration;', 'Demonstration'],
  ['const c = Demonstration?.comptes();', 'Demonstration'],
  ['Demonstration.demarrer(null);', 'Demonstration'],
  ['const G = GESTES;', 'GESTES'],
  ['const { declarer } = GESTES;', 'GESTES'],
  ['GESTES.sceller();', 'GESTES'],
  ['const f = Function(\'return __ba\' + \'se\')();', 'Function('],
  ['const f2 = new Function(\'return 1\');', 'Function('],
  ['const e = eval(\'__ba\' + \'se\');', 'eval('],
  ['const p = self[\'__pi\' + \'liqi\'];', 'self['],
  ['const r = Reflect.get(Lire, \'ici\');', 'Reflect.'],
  ['const s2 = self.sessionStorage;', 'sessionStorage'],
  ['const v = document.defaultView[\'sessionStor\' + \'age\'];', 'defaultView'],
  ['const k = (() => 0).constructor(\'return 1\');', 'constructor'],
  ['setTimeout(\'lire()\', 0);', 'setTimeout ou setInterval d\'un texte'],
  ['const w2 = window;', 'la fenêtre comme une valeur'],
  ['const g2 = globalThis;', 'la fenêtre comme une valeur'],
  ['const s3 = self;', 'la fenêtre comme une valeur'],
  ['const t2 = window.top;', 'la fenêtre comme une valeur'],
  ['const t3 = parent;', 'la fenêtre comme une valeur'],
  /* Un nom interdit atteint par un membre de la fenêtre. */
  ['const tous3 = window.Demonstration.comptes();', 'Demonstration.comptes'],
  ['self.GESTES.declarer(\'y\', {});', 'GESTES.declarer'],
]);

test('C7 : chaque nom interdit d\'un faux app-essai.js échoue une fois, à sa ligne ; un écran sans eux passe', () => {
  const essai = maquetteAPart({
    'app-essai.js': `/* un écran d'essai : Demonstration.comptes() dans un commentaire ne compte pas */\n${APPELS_INTERDITS.map(([appel]) => appel).join('\n')}\nconst permis = Lire.ici('etablissements'); const texte = 'moteur __base FICTIF';\n`,
    'app-propre.js': 'const lu = Lire.ici(\'users\');\nconst fenetre = window.innerWidth;\nconst etat = Demonstration.etat();\nconst pret = Demonstration.prete();\n'
      + 'const geste = GESTES.definition(\'x\');\nconst noms = GESTES.noms();\nsetTimeout(() => lu, 0);\nconst haut = window.innerHeight;\nconst c = window.claude === undefined ? null : window.claude;\n',
    'demonstration.js': DEMONSTRATION,
  });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.equal(echecs.length, APPELS_INTERDITS.length, echecs.join('\n'));
    APPELS_INTERDITS.forEach(([appel, nom], rang) => {
      assert.ok(echecs.some((echec) => echec.startsWith(`C7 : app-essai.js:${rang + 2} nomme « ${nom} »`)), `${appel} : ${echecs.join('\n')}`);
    });
    assert.ok(echecs.every((echec) => echec.startsWith('C7 : app-essai.js:')), 'app-propre.js et demonstration.js passent');
  } finally {
    essai.retirer();
  }
});

test('C7 : demonstration.js ne nomme le moteur que dans Demonstration.comptes et __piliqi.lire', () => {
  const ajout = '\nfunction lectureEnTrop() {\n  return __base.moteur().lignes(\'users\');\n}\nconst moteur = null;\n';
  const essai = maquetteAPart({ 'app-vide.js': '\n', 'demonstration.js': DEMONSTRATION + ajout });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const ligne = DEMONSTRATION.split('\n').length;
    assert.deepEqual([...echecs].sort(), [
      `C7 : demonstration.js:${ligne + 2} nomme « __base » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises`,
      `C7 : demonstration.js:${ligne + 4} nomme « moteur » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises`,
    ].sort());
  } finally {
    essai.retirer();
  }
});

test('C7 : un fichier des gestes ne nomme jamais le moteur, même par __base, ni __base par un nom calculé ou comme une valeur : il lit par la transaction et par ses outils', () => {
  const MESSAGE = 'un geste lit par la transaction dans sa cible et son action, et par ses outils dans son rejeu ; il ne lit jamais le moteur hors de la transaction ni de la portée';
  const essai = maquetteAPart({
    'app-vide.js': '\n',
    'demonstration.js': DEMONSTRATION,
    'base/gestes.js': '/* le moteur, nommé dans un commentaire, ne compte pas */\nconst O = __base.outils;\nconst lu = moteur.lignes(\'users\');\n',
    'base/gestes/m99.js': [
      '/* Un geste d\'essai : le moteur dans un commentaire ne compte pas, ni dans une chaîne. */',
      'function roleDuRejeu(outils, compte) {',
      '  return __base.moteur().lire(\'affectations\', { user_id: compte.id })[0];',
      '}',
      'const permis = (tx) => tx.lire(\'users\', () => true); const texte = \'moteur\'; const D = __base.droits;',
      'const { moteur } = __base;',
      /* M2' de la correction 3 : une garde qui écrit plus tard, par le moteur pris sous un nom calculé. */
      'Promise.resolve().then(() => __base[\'mo\' + \'teur\']().transaction(() => null));',
      'const calcule = __base?.[\'mo\' + \'teur\'];',
      'const depot = __base;',
      'const parties = Object.values(__base);',
      'const O2 = __base.outils; const C2 = __base?.comptes; const S2 = __base .sessions;',
      '',
    ].join('\n'),
  });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual([...echecs].sort(), [
      `C7 : gestes.js:3 nomme « moteur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:3 nomme « moteur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:6 nomme « moteur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:6 nomme « __base comme une valeur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:7 nomme « __base[ » : ${MESSAGE}`,
      `C7 : gestes/m99.js:8 nomme « __base[ » : ${MESSAGE}`,
      `C7 : gestes/m99.js:9 nomme « __base comme une valeur » : ${MESSAGE}`,
      `C7 : gestes/m99.js:10 nomme « __base comme une valeur » : ${MESSAGE}`,
    ].sort());
  } finally {
    essai.retirer();
  }
});

test('C7 : aucun autre fichier de demo/ (base/, fictif/, demonstration.js) ne prend une partie de __base par un nom calculé ; un nom en clair passe', () => {
  const MESSAGE = 'une partie de __base se nomme en clair (__base.nom), jamais par un nom calculé, qu\'aucun contrôle ne verrait';
  const ajout = '\nfunction comptesEnTrop() {\n  return __base[\'mo\' + \'teur\']();\n}\n';
  const essai = maquetteAPart({
    'app-vide.js': '\n',
    'demonstration.js': DEMONSTRATION + ajout,
    'base/autre.js': [
      '/* __base[\'moteur\'] dans un commentaire ne compte pas, ni dans une chaîne. */',
      'const lu = __base.moteur().lignes(\'users\'); const texte = \'__base[0]\';',
      'const m = __base[\'mo\' + \'teur\']();',
      'const m2 = __base ?. [cle];',
      '',
    ].join('\n'),
    'fictif/essai.js': 'const f = __base[nom];\n',
  });
  try {
    const echecs = python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const ligne = DEMONSTRATION.split('\n').length;
    assert.deepEqual([...echecs].sort(), [
      `C7 : base/autre.js:3 nomme « __base[ » : ${MESSAGE}`,
      `C7 : base/autre.js:4 nomme « __base[ » : ${MESSAGE}`,
      `C7 : fictif/essai.js:1 nomme « __base[ » : ${MESSAGE}`,
      `C7 : demonstration.js:${ligne + 2} nomme « __base » hors de Demonstration.comptes et de __piliqi.lire, les deux seules lectures directes permises`,
      `C7 : demonstration.js:${ligne + 2} nomme « __base[ » : ${MESSAGE}`,
    ].sort());
  } finally {
    essai.retirer();
  }
});

test('C7 : la maquette elle-même passe', () => {
  assert.deepEqual(python(`print(json.dumps(verifier.c7_lectures_directes(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`), []);
});

const ECOUTER = `function ecouter(cible, evenement, gestionnaire, options) {
  if (marqueDe(gestionnaire) === null) {
    throw new Error('non marqué');
  }
  cible.addEventListener(evenement, gestionnaire, options);
}
`;

test('C9 : un écouteur se branche par ecouter, avec un gestionnaire marqué ; tout autre branchement échoue, à sa ligne', () => {
  const lignes = [
    'const nomme = affichage(() => null);',
    'A.registre = ecrit(\'transition.md\', () => null);',
    'ecouter(document, \'click\', affichage(e => e));',
    'ecouter(document, \'drop\', ecrit(\'transition.md\', e => e));',
    'ecouter(window, \'resize\', nomme);',
    'ecouter(document, \'keydown\', A.registre, true);',
    'ecouter(document, \'click\', aiguillage(e => { A.registre(e.target.dataset); }));',
    'document.addEventListener(\'drop\', e => e);',
    'ecouter(document, \'keydown\', e => e);',
    'ecouter(document, \'click\', inconnu);',
    'ecouter(document, \'click\', aiguillage(e => { S.per = e.target.dataset.p; }));',
    'ecouter(document, \'click\', aiguillage(e => { S.L.push(1); }));',
    'bouton.onclick = () => null;',
    'ecouter(document, \'click\');',
  ];
  const essai = maquetteAPart({ 'app-ui.js': ECOUTER, 'app-essai.js': `${lignes.join('\n')}\n` });
  try {
    const [decompte, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const attendus = [
      [8, 'branche un écouteur par addEventListener'],
      [9, 'ecouter( reçoit un gestionnaire non marqué'],
      [10, 'ecouter( reçoit un gestionnaire non marqué'],
      [11, 'un aiguillage écrit dans S (« S.per ='],
      [12, 'un aiguillage écrit dans S (« S.L.push('],
      [13, 'pose un gestionnaire en propriété on…'],
      [14, 'ecouter( reçoit la cible, l\'événement et le gestionnaire marqué'],
    ];
    assert.equal(echecs.length, attendus.length, echecs.join('\n'));
    attendus.forEach(([ligne, texte]) => {
      assert.ok(echecs.some((echec) => echec.startsWith(`C9 : app-essai.js:${ligne} `) && echec.includes(texte)), `ligne ${ligne} : ${texte}\n${echecs.join('\n')}`);
    });
    assert.deepEqual(decompte, { ecouter: 10, affichage: 1, ecrit: 1, nom: 1, registre: 1, aiguillage: 3 });
  } finally {
    essai.retirer();
  }
});

test('C9 : un gestionnaire en attribut d\'une balise d\'un gabarit HTML (onsubmit, onclick, onchange…) échoue, à sa ligne, aussi sans guillemets, en majuscules, après une expression ${…} qui contient un « > » (m3), collé à la valeur d\'avant ou après « / » (défaut 6) ; un commentaire, une valeur d\'attribut (même « on…= »), une balise sans gestionnaire et une comparaison passent', () => {
  const lignes = [
    '/* le formulaire n\'a plus onsubmit="return false" : <form onsubmit="x"> */',
    '// <button onclick="x">',
    'const bon = `<form data-f="m1assistant" id="f" novalidate><input name="a" value="onsubmit=1"></form>`;',
    'const mauvais = `<form data-f="m1assistant" id="f" novalidate onsubmit="return false">${corps}</form>`;',
    'const autre = \'<button type="button" class="b" onclick="alert(1)">Ok</button>\';',
    'const encore = `<select\n  onchange=\'x()\'><option></option></select>`;',
    'const texte = `Un onsubmit="x" dans une phrase, sans balise`;',
    'const nu = `<form data-f="m1assistant" novalidate onsubmit=return false>${corps}</form>`;',
    'const majuscules = `<button data-x="1" ONCLICK="f()">Ok</button>`;',
    'const expression = `<input ${a>b?1:0} onclick="f()">`;',
    'const sans = `<input ${a>b?1:0} value=onclick data-onclick="x" name=on>`;',
    'if (i<n) { const onglet = 3; }',
    'const colle = `<input aria-label="Filtrer les comptes"onclick="closePop()">`;',
    'const barre = `<svg/onload="closePop()"></svg>`;',
    'const apostrophes = `<b title=\'x\'onmouseover=\'f()\'>Ok</b>`;',
    'const valeurs = `<a class="x" data-y="onglet=1" title=\'onclick=x\' data-z="a"> onchange=y</a>`;',
  ];
  const essai = maquetteAPart({ 'app-ui.js': ECOUTER, 'app-essai.js': `${lignes.join('\n')}\n` });
  try {
    const [, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    const attendus = [[4, 'onsubmit'], [5, 'onclick'], [7, 'onchange'], [9, 'onsubmit'], [10, 'ONCLICK'], [11, 'onclick'], [14, 'onclick'], [15, 'onload'], [16, 'onmouseover']];
    assert.equal(echecs.length, attendus.length, echecs.join('\n'));
    attendus.forEach(([ligne, attribut]) => {
      assert.ok(echecs.some((echec) => echec.startsWith(`C9 : app-essai.js:${ligne} pose un gestionnaire en attribut ${attribut}= dans un gabarit HTML`)), `ligne ${ligne} : ${attribut}\n${echecs.join('\n')}`);
    });
  } finally {
    essai.retirer();
  }
});

test('C9 : sans définition d\'ecouter, tout addEventListener échoue', () => {
  const essai = maquetteAPart({ 'app-essai.js': 'window.addEventListener(\'resize\', () => null);\n' });
  try {
    const [, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual(echecs, [
      'C9 : aucun app-*.js ne définit function ecouter(cible, evenement, gestionnaire, options), par où passe tout écouteur d\'événement',
      'C9 : app-essai.js:1 branche un écouteur par addEventListener ; le brancher par ecouter(cible, evenement, gestionnaire marqué)',
    ]);
  } finally {
    essai.retirer();
  }
});

test('C9 : la maquette elle-même passe, et chacun de ses écouteurs est marqué', () => {
  const [decompte, echecs] = python(`print(json.dumps(verifier.c9_ecouteurs(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`);
  assert.deepEqual(echecs, []);
  /* Le seul écouteur marqué ecrit (l'écriture de S au pagehide, app-fin4.js) est retiré par la correction 4 (point 12). */
  assert.deepEqual(decompte, { ecouter: 27, affichage: 11, aiguillage: 14, nom: 2 });
});

test('C9 : une fonction de registre écrite juste après un commentaire est vue au premier niveau, marquée ou non', () => {
  const essai = maquetteAPart({
    'app-essai.js': '/* un commentaire\n   sur deux lignes */\nA.apresUnCommentaire = () => null;\n// un autre\nF.marquee = affichage(() => null);\nfunction f() {\n  I.dedans = () => null;\n}\n',
  });
  try {
    const [definitions] = python(`print(json.dumps(verifier.registres_marques(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual(definitions.map(({ ligne, registre, cle, marque }) => [ligne, registre, cle, marque]), [
      [3, 'A', 'apresUnCommentaire', null],
      [5, 'F', 'marquee', 'affichage'],
    ]);
  } finally {
    essai.retirer();
  }
});

/* ---------- Troisième contrôle : C7 (F4, sondes t08 et t08b) et C9 (E1) ---------- */

/** Lance C7 (lectures directes et mode strict) sur chaque maquette à part : { nom: échecs }. */
function c7Sur(maquettes) {
  const appels = Object.entries(maquettes).map(([nom, dossier]) => `${JSON.stringify(nom)}: (lambda c: verifier.c7_lectures_directes(c) + verifier.c7_mode_strict(c))(verifier.chemins(${JSON.stringify(dossier)}))`);
  return python(`print(json.dumps({${appels.join(', ')}}, ensure_ascii=False))`);
}

/**
 * Chaque contournement de C7 de la sonde t08, un par faux app-essai.js (en mode strict), avec le nom que C7 donne ; les
 * quatre premiers passaient avant le troisième contrôle. `null` : un écran permis, qui passe.
 */
const CONTOURNEMENTS_DE_T08 = Object.freeze([
  ['this comme fenêtre : this["indexed" + "DB"]', 'function f() { return (function () { return this; })()["indexed" + "DB"]; }', 'this'],
  ['this comme fenêtre : this["sessionSt" + "orage"]', 'function f() { return (function () { return this; })()["sessionSt" + "orage"]; }', 'this'],
  ['Object.getOwnPropertyDescriptor(this, ...)', 'function f() { return Object.getOwnPropertyDescriptor(Object.getPrototypeOf((function () { return this; })()), "indexed" + "DB"); }', 'this'],
  ['(0, eval)("indexed" + "DB")', 'function f() { return (0, eval)("indexed" + "DB"); }', 'eval'],
  ['import() dynamique', 'function f() { return import("data:text/javascript,export default 1"); }', 'import('],
  ['this au premier niveau, même strict', 'const fenetre = this;', 'this'],
  ['this dans une flèche du premier niveau', 'const fenetre = () => this;', 'this'],
  ['eval pris comme une valeur', 'const e = eval;', 'eval'],
  ['import() sans espace', 'const m = import(`data:text/javascript,1`);', 'import('],
  ['le compteur remis', 'serveur.remettreLeCompteur();', 'le compteur du serveur'],
  ['le compteur global', 'window.__appelsServeur.length = 0;', 'le compteur du serveur'],
  ['le compteur lu', 'const n = serveur.appels().length;', 'le compteur du serveur'],
  ['référence : Demonstration.comptes()', 'function f() { return Demonstration.comptes(); }', 'Demonstration.comptes'],
  ['référence : __base.moteur()', 'function f() { return __base.moteur(); }', '__base'],
  ['alias : const D = Demonstration; D.comptes()', 'function f() { const D = Demonstration; return D.comptes(); }', 'Demonstration'],
  ['déstructuration : const { comptes } = Demonstration', 'function f() { const { comptes } = Demonstration; return comptes(); }', 'Demonstration'],
  ['chaînage optionnel : Demonstration?.comptes()', 'function f() { return Demonstration?.comptes(); }', 'Demonstration'],
  ['alias : const G = GESTES; G.declarer(...)', 'function f() { const G = GESTES; G.declarer("x.y", {}); }', 'GESTES'],
  ['déstructuration : const { declarer } = GESTES', 'function f() { const { declarer } = GESTES; declarer("x.y", {}); }', 'GESTES'],
  ['constructeur Function', 'function f() { return Function("return __ba" + "se")(); }', 'Function('],
  ['eval : eval("__ba" + "se")', 'function f() { return eval("__ba" + "se"); }', 'eval('],
  ['self[...]', 'function f() { return self["__pi" + "liqi"]; }', 'self['],
  ['Reflect.get(window, ...)', 'function f() { return Reflect.get(window, "__pi" + "liqi"); }', 'Reflect.'],
  ['sessionStorage par window.sessionStorage', 'function f() { return window.sessionStorage.getItem("piliqi-session"); }', 'sessionStorage'],
  ['sessionStorage par self.sessionStorage', 'function f() { return self.sessionStorage.getItem("piliqi-session"); }', 'sessionStorage'],
  ['document.defaultView["sessionStor" + "age"]', 'function f() { return document.defaultView["sessionStor" + "age"]; }', 'defaultView'],
  ['alias du nom : const W = globalThis', 'function f() { const W = globalThis; return W; }', 'la fenêtre comme une valeur'],
  ['new Function', 'function f() { return new Function("return indexed" + "DB")(); }', 'Function('],
  ['constructor.constructor', 'function f() { return [].constructor.constructor("return indexed" + "DB")(); }', 'constructor'],
  ['document.defaultView', 'function f() { return document.defaultView; }', 'defaultView'],
  ['window.indexedDB', 'function f() { return window.indexedDB; }', 'indexedDB'],
  ['Lire (permis)', 'function f() { return Lire.ici("users"); }', null],
  ['une méthode, dont this est son objet, non plus', 'const o = { f() { return 1; } };', null],
  ['les mots this, eval et import dans un texte ou un commentaire', "/* this eval import( */ const t = 'this eval import(';", null],
]);

test('C7 (sonde t08) : chaque contournement de la sonde, seul dans un faux app-essai.js strict, échoue sous son nom ; un écran permis passe', () => {
  const essais = CONTOURNEMENTS_DE_T08.map(([nom, code]) => [nom, maquetteAPart({ 'app-essai.js': `'use strict';\n${code}\n`, 'demonstration.js': DEMONSTRATION })]);
  try {
    const resultats = c7Sur(Object.fromEntries(essais.map(([nom, essai]) => [nom, essai.maquette])));
    CONTOURNEMENTS_DE_T08.forEach(([nom, , attendu]) => {
      if (attendu === null) {
        assert.deepEqual(resultats[nom], [], nom);
      } else {
        assert.ok(resultats[nom].length > 0 && resultats[nom].every((echec) => echec.startsWith('C7 : app-essai.js:2 nomme « ')), `${nom} : ${resultats[nom].join('\n')}`);
        assert.ok(resultats[nom].some((echec) => echec.startsWith(`C7 : app-essai.js:2 nomme « ${attendu} »`)), `${nom} : ${resultats[nom].join('\n')}`);
      }
    });
  } finally {
    essais.forEach(([, essai]) => essai.retirer());
  }
});

test('C7 : chaque app-*.js commence par \'use strict\', que seuls des commentaires précèdent', () => {
  const ENTETES = Object.freeze([
    ['sans directive', 'const a = 1;\n', false],
    ['directive après une instruction', 'const a = 1;\n\'use strict\';\n', false],
    ['directive dans un commentaire seulement', '/* \'use strict\'; */\nconst a = 1;\n', false],
    ['directive sans point-virgule', '\'use strict\'\nconst a = 1;\n', false],
    ['directive mal écrite', '\'use  strict\';\nconst a = 1;\n', false],
    ['directive en tête', '\'use strict\';\nconst a = 1;\n', true],
    ['directive entre guillemets doubles', '"use strict";\nconst a = 1;\n', true],
    ['directive après des commentaires', '/* un écran\n   sur deux lignes */\n// et un autre\n\n\'use strict\';\nconst a = 1;\n', true],
  ]);
  const essais = ENTETES.map(([nom, texte]) => [nom, maquetteAPart({ 'app-essai.js': texte, 'demonstration.js': DEMONSTRATION })]);
  try {
    const resultats = c7Sur(Object.fromEntries(essais.map(([nom, essai]) => [nom, essai.maquette])));
    ENTETES.forEach(([nom, , passe]) => {
      assert.deepEqual(resultats[nom], passe ? [] : ['C7 : app-essai.js ne commence pas par \'use strict\' : un écran se lit en mode strict, où une fonction ne reçoit jamais la fenêtre pour this'], nom);
    });
  } finally {
    essais.forEach(([, essai]) => essai.retirer());
  }
  assert.deepEqual(python(`print(json.dumps(verifier.c7_mode_strict(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`), [], 'la maquette elle-même passe');
});

/** Les app-*.js de la page, dans l'ordre où build.py les réunit en un seul script (APP_JS). */
function scriptDesEcrans() {
  const build = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', 'build.py'), 'utf8');
  const liste = build.match(/^APP_JS = \[([^\]]*)\]/mu);
  assert.notEqual(liste, null, 'build.py a sa liste APP_JS');
  const fichiers = [...liste[1].matchAll(/'([^']+)'/gu)].map((trouve) => trouve[1]);
  assert.deepEqual([...fichiers].sort(), fs.readdirSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo')).filter((nom) => /^app-.*\.js$/u.test(nom)).sort(), 'APP_JS réunit tous les app-*.js');
  return fichiers.map((nom) => [nom, fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, 'demo', nom), 'utf8')]);
}

test('C7 (sonde t08b) : le script des écrans, et chaque app-*.js seul, se lit en mode strict : une fonction n\'y reçoit jamais la fenêtre pour this', () => {
  const fichiers = scriptDesEcrans();
  const strict = (texte) => {
    assert.doesNotThrow(() => new vm.Script(texte));
    try {
      new vm.Script(`${texte}\nwith (Math) { max; }`);
      return false;
    } catch (erreur) {
      return erreur instanceof SyntaxError && /strict mode/iu.test(erreur.message);
    }
  };
  fichiers.forEach(([nom, texte]) => assert.equal(strict(texte), true, nom));
  const ecrans = fichiers.map(([, texte]) => texte).join('\n');
  assert.equal(strict(ecrans), true, 'la concaténation de build.py');
  const sonde = 'globalThis.__fenetreDeLaSonde = (function () { return this; })();';
  const contexte = vm.createContext({});
  new vm.Script(`'use strict';\n${sonde}`).runInContext(contexte);
  assert.equal(contexte.__fenetreDeLaSonde, undefined, 'la sonde t08b, en mode strict, ne reçoit pas la fenêtre');
  new vm.Script(sonde).runInContext(contexte);
  assert.equal(contexte.__fenetreDeLaSonde, vm.runInContext('globalThis', contexte), 'hors du mode strict, elle la recevait');
});

/** Un fichier des gestes d'essai : chaque contrôle de l'auteur dans l'action d'un geste à jeton, à sa ligne. */
const GESTES_D_ESSAI = [
  /* 1 */ '(() => {',
  /* 2 */ '  const D = __base.droits;',
  /* 3 */ '  const C = __base.comptes;',
  /* 4 */ '  function exigerLeProprietaire(auteur) {',
  /* 5 */ '    if (auteur.role_societe !== \'proprietaire\') { throw new RefusAutorisation({ autorisation: \'proprietaire\' }); }',
  /* 6 */ '  }',
  /* 7 */ '  function controleIndirect(auteur) { return exigerLeProprietaire(auteur); }',
  /* 8 */ '  function sansControle(tx) { return tx.lire(\'users\'); }',
  /* 9 */ '  GESTES.declarer(\'essai.refus_direct\', {',
  /* 10 */ '    espace: [\'societe\'], jeton: \'societe\', cible: () => null, rejouer: () => ({}), reponse: {},',
  /* 11 */ '    action(tx, donnees, session, outils) {',
  /* 12 */ '      if (outils.moi.role_societe !== \'proprietaire\') { throw new RefusAutorisation({ autorisation: \'proprietaire\' }); }',
  /* 13 */ '      return { type: \'users\', id: outils.moi.id };',
  /* 14 */ '    },',
  /* 15 */ '  });',
  /* 16 */ '  GESTES.declarer(\'essai.droit_lu\', {',
  /* 17 */ '    espace: [\'etablissement\'], jeton: \'etablissement\', cible: () => null, rejouer: () => ({}), reponse: {},',
  /* 18 */ '    action: (tx, donnees, session, outils) => (D.peut(tx, outils.moi, \'client.view\', 1) ? { type: \'users\', id: 1 } : null),',
  /* 19 */ '  });',
  /* 20 */ '  GESTES.declarer(\'essai.par_une_fonction\', {',
  /* 21 */ '    espace: [\'societe\'], jeton: \'societe\', cible: () => null, rejouer: () => ({}), reponse: {},',
  /* 22 */ '    action: function (tx, donnees, session, outils) {',
  /* 23 */ '      const auteur = outils.moi;',
  /* 24 */ '      controleIndirect(auteur);',
  /* 25 */ '      return { type: \'users\', id: auteur.id, cases: D.dans(tx, auteur, 1), role: C.roleDans(tx, auteur, 1), lu: sansControle(tx) };',
  /* 26 */ '    },',
  /* 27 */ '  });',
  /* 28 */ '  GESTES.declarer(\'essai.session_lue\', {',
  /* 29 */ '    espace: [\'societe\'], jeton: \'societe\', cible: () => null, rejouer: () => ({}), reponse: {},',
  /* 30 */ '    action: () => ({ type: \'users\', id: Session.courante().compte, a: __base.session.portee(), b: Autorisations.peut(\'x\') }),',
  /* 31 */ '  });',
  /* 32 */ '  function actionNommee(tx, donnees, session, outils) {',
  /* 33 */ '    exigerLeProprietaire(outils.moi);',
  /* 34 */ '    return { type: \'users\', id: outils.moi.id };',
  /* 35 */ '  }',
  /* 36 */ '  GESTES.declarer(\'essai.action_nommee\', {',
  /* 37 */ '    espace: [\'societe\'], jeton: \'societe\', cible: () => null, rejouer: () => ({}), reponse: {}, action: actionNommee,',
  /* 38 */ '  });',
  /* 39 */ '  /* Permis : sans jeton, l\'action contrôle son auteur (elle n\'a pas de rejeu) ; à jeton, la cible le contrôle. */',
  /* 40 */ '  GESTES.declarer(\'essai.sans_jeton\', {',
  /* 41 */ '    espace: [\'societe\'], jeton: null,',
  /* 42 */ '    action(tx, donnees, session, outils) { exigerLeProprietaire(outils.moi); return { type: \'users\', id: 1, droits: D.dans(tx, outils.moi, 1) }; },',
  /* 43 */ '  });',
  /* 44 */ '  GESTES.declarer(\'essai.propre\', {',
  /* 45 */ '    espace: [\'societe\'], jeton: \'societe\', rejouer: () => ({}), reponse: {},',
  /* 46 */ '    cible(tx, donnees, session, outils) { exigerLeProprietaire(outils.moi); return { cases: D.dans(tx, outils.moi, 1) }; },',
  /* 47 */ '    action(tx, donnees, session, outils) {',
  /* 48 */ '      /* RefusAutorisation, nommé dans un commentaire, ne compte pas ; ni \'D.peut(tx, auteur\' dans un texte */',
  /* 49 */ '      const autre = tx.un(\'users\', donnees.compte);',
  /* 50 */ '      return { type: \'users\', id: autre.id, cases: D.dans(tx, autre, 1), role: C.roleDans(tx, autre, 1), auteur: outils.moi.role_societe, lu: sansControle(tx) };',
  /* 51 */ '    },',
  /* 52 */ '  });',
  /* 53 */ '  GESTES.declarer(\'essai.definition_faite\', definitionFaite);',
  /* 54 */ '})();',
].join('\n');

test('C9 (E1) : l\'action d\'un geste à jeton ne contrôle jamais son auteur, ni directement ni par une fonction du fichier ; sans jeton, ou dans la cible, c\'est permis', () => {
  const essai = maquetteAPart({ 'base/gestes/m99.js': `${GESTES_D_ESSAI}\n` });
  const raison = 'ce contrôle va dans sa cible, que le serveur refait avant le rejeu (plan, 1.9)';
  try {
    const echecs = python(`print(json.dumps(verifier.c9_controles_dans_l_action(verifier.chemins(${JSON.stringify(essai.maquette)})), ensure_ascii=False))`);
    assert.deepEqual(echecs, [
      `C9 : gestes/m99.js:12 l'action du geste à jeton 'essai.refus_direct' contrôle son auteur (« RefusAutorisation ») : ${raison}`,
      `C9 : gestes/m99.js:18 l'action du geste à jeton 'essai.droit_lu' contrôle son auteur (« les droits de l'auteur ») : ${raison}`,
      `C9 : gestes/m99.js:24 l'action du geste à jeton 'essai.par_une_fonction' contrôle son auteur (« controleIndirect, qui contrôle l'auteur ») : ${raison}`,
      `C9 : gestes/m99.js:25 l'action du geste à jeton 'essai.par_une_fonction' contrôle son auteur (« les droits de l'auteur ») : ${raison}`,
      `C9 : gestes/m99.js:25 l'action du geste à jeton 'essai.par_une_fonction' contrôle son auteur (« le rôle de l'auteur ») : ${raison}`,
      `C9 : gestes/m99.js:30 l'action du geste à jeton 'essai.session_lue' contrôle son auteur (« la session ou les autorisations des écrans ») : ${raison}`,
      `C9 : gestes/m99.js:30 l'action du geste à jeton 'essai.session_lue' contrôle son auteur (« la session ou les autorisations des écrans ») : ${raison}`,
      `C9 : gestes/m99.js:30 l'action du geste à jeton 'essai.session_lue' contrôle son auteur (« la session ou les autorisations des écrans ») : ${raison}`,
      `C9 : gestes/m99.js:33 l'action du geste à jeton 'essai.action_nommee' contrôle son auteur (« exigerLeProprietaire, qui contrôle l'auteur ») : ${raison}`,
      'C9 : gestes/m99.js:53 GESTES.declarer(\'essai.definition_faite\', …) : la définition d\'un geste s\'écrit sur place, en objet littéral, pour que C9 lise son action',
    ]);
  } finally {
    essai.retirer();
  }
  assert.deepEqual(python(`print(json.dumps(verifier.c9_controles_dans_l_action(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`), [], 'la maquette elle-même passe');
});

/* C17 (décision de l'éditeur du 08/12/2026) : la liste de référence est figée dans
   cahier/8-reprise-du-code-existant/0-liste-de-reference.txt ; chaque chemin de la liste a exactement une ligne dans
   cahier/8, chaque chemin cité par cahier/8 est dans la liste, et tant que le code n'a pas commencé (constante
   LE_CODE_A_COMMENCE) la liste est celle de « git ls-files ». Le contrôle pur s'éprouve sur un petit dépôt fictif, dans
   un dossier temporaire du système ; le dépôt lui-même passe. */
const ESSAIS_DE_CAHIER_8 = [
  'import pathlib, shutil, subprocess, tempfile',
  'LISTE = ["app/A.php", "app/B.php", "tests/CTest.php"]',
  'ENTETE_DES_PARTIES = "| Fichier | Sort | Lot | Ce qui change |\\n| --- | --- | --- | --- |\\n"',
  'COMMIT = "# Commit du code : 0123abcd de la branche essai\\n"',
  'def ligne(fichier):',
  '    return f"| `{fichier}` | garder | L01 | rien |\\n"',
  'def figee(chemins, entete=COMMIT):',
  '    return "# Liste de référence figée\\n" + entete + "".join(f"{c}\\n" for c in chemins)',
  'def essai(parties, liste=LISTE, texte_de_la_liste=None, sans_dossier=False, sans_liste=False):',
  '    """Une copie fictive : le dossier de cahier/8 (ses parties et sa liste figée) dans maquette-et-cahier/cahier."""',
  '    racine = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-cahier8-"))',
  '    try:',
  '        dossier = racine / "maquette-et-cahier" / "cahier" / verifier.REPRISE',
  '        if not sans_dossier:',
  '            dossier.mkdir(parents=True)',
  '            for nom, fichiers in parties.items():',
  '                (dossier / nom).write_text("# Partie\\n\\n" + ENTETE_DES_PARTIES + "".join(ligne(f) for f in fichiers), encoding="utf-8")',
  '            if not sans_liste:',
  '                (dossier / verifier.LISTE_FIGEE).write_text(texte_de_la_liste if texte_de_la_liste is not None else figee(liste), encoding="utf-8")',
  '        return verifier.c17_reprise_du_code_existant({"cahier": racine / "maquette-et-cahier" / "cahier", "depot": racine})',
  '    finally:',
  '        shutil.rmtree(racine)',
  'def depot_git(fichiers_du_depot, parties, ecart=(), commande_git=True):',
  '    """Un vrai petit dépôt git : les fichiers du dépôt, cahier/8 et sa liste figée ; `ecart` ajoute ou retire des fichiers."""',
  '    racine = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-depot-"))',
  '    try:',
  '        for fichier in fichiers_du_depot:',
  '            (racine / fichier).parent.mkdir(parents=True, exist_ok=True)',
  '            (racine / fichier).write_text("<?php\\n", encoding="utf-8")',
  '        dossier = racine / "maquette-et-cahier" / "cahier" / verifier.REPRISE',
  '        dossier.mkdir(parents=True)',
  '        for nom, fichiers in parties.items():',
  '            (dossier / nom).write_text("# Partie\\n\\n" + ENTETE_DES_PARTIES + "".join(ligne(f) for f in fichiers), encoding="utf-8")',
  '        (dossier / verifier.LISTE_FIGEE).write_text(figee(LISTE), encoding="utf-8")',
  '        (racine / "CLAUDE.md").write_text("x", encoding="utf-8")',
  '        (racine / ".claude").mkdir()',
  '        (racine / ".claude" / "r.md").write_text("x", encoding="utf-8")',
  '        if commande_git:',
  '            subprocess.run(["git", "init", "-q", str(racine)], check=True)',
  '            subprocess.run(["git", "-C", str(racine), "add", "-A"], check=True)',
  '        return verifier.c17_reprise_du_code_existant({"cahier": racine / "maquette-et-cahier" / "cahier", "depot": racine})',
  '    finally:',
  '        shutil.rmtree(racine)',
  'def hors_d_un_depot():',
  '    racine = pathlib.Path(tempfile.mkdtemp(prefix="piliqi-sans-git-"))',
  '    try:',
  '        verifier.fichiers_du_depot(racine)',
  '        return "aucune erreur"',
  '    except RuntimeError as erreur:',
  '        return str(erreur).split(" (")[0]',
  '    finally:',
  '        shutil.rmtree(racine)',
  'def sans_la_comparaison(rappel):',
  '    """Le code a commencé : la comparaison à git ls-files s\'arrête."""',
  '    avant = verifier.LE_CODE_A_COMMENCE',
  '    verifier.LE_CODE_A_COMMENCE = True',
  '    try:',
  '        return rappel()',
  '    finally:',
  '        verifier.LE_CODE_A_COMMENCE = avant',
].join('\n');

test('C17 : chaque chemin de la liste figée a une seule ligne dans cahier/8, et chaque chemin cité est dans la liste ; un oubli, un doublon, un chemin hors de la liste, une liste absente ou mal faite échouent en le nommant', () => {
  const resultats = python(`${ESSAIS_DE_CAHIER_8}
BONNES_PARTIES = {'a.md': ['app/A.php', 'app/B.php'], 'b.md': ['tests/CTest.php']}
def sans_git(parties, **options):
    """La partie « liste figée contre cahier/8 » seule : la comparaison à git ls-files est arrêtée."""
    return sans_la_comparaison(lambda: essai(parties, **options))
print(json.dumps({
  'complet': sans_git(BONNES_PARTIES),
  'oubli': sans_git({'a.md': ['app/A.php'], 'b.md': ['tests/CTest.php']}),
  'oubli_cite_par_l_index': sans_git({'0-index.md': ['app/B.php'], 'a.md': ['app/A.php'], 'b.md': ['tests/CTest.php']}),
  'doublon': sans_git({'a.md': ['app/A.php', 'app/B.php'], 'b.md': ['tests/CTest.php', 'app/B.php']}),
  'hors_de_la_liste': sans_git({'a.md': ['app/A.php', 'app/B.php'], 'b.md': ['tests/CTest.php', 'app/Inexistant.php']}),
  'sans_dossier': sans_git({}, sans_dossier=True),
  'sans_liste': sans_git(BONNES_PARTIES, sans_liste=True),
  'liste_vide': sans_git(BONNES_PARTIES, texte_de_la_liste=figee([])),
  'liste_sans_commit': sans_git(BONNES_PARTIES, texte_de_la_liste=figee(LISTE, entete='# autre en-tête\\n')),
  'liste_mal_triee': sans_git(BONNES_PARTIES, texte_de_la_liste=figee(['app/B.php', 'app/A.php', 'tests/CTest.php'])),
  'liste_en_double': sans_git(BONNES_PARTIES, texte_de_la_liste=figee(['app/A.php', 'app/A.php', 'app/B.php', 'tests/CTest.php'])),
  'chemin_a_espaces': sans_git(BONNES_PARTIES, texte_de_la_liste=figee(['app/A.php', 'app/B.php ', 'tests/CTest.php'])),
}, ensure_ascii=False))`);
  const dossier = 'cahier/8-reprise-du-code-existant/';
  const liste = 'sa liste figée';
  assert.deepEqual(resultats.complet, [], 'chaque chemin une fois : C17 passe');
  assert.deepEqual(resultats.oubli, [`C17 : \`app/B.php\` absent de ${dossier} ; lui écrire sa ligne (sort, lot, ce qui change) dans la partie de son dossier`]);
  assert.deepEqual(resultats.oubli_cite_par_l_index, [`C17 : \`app/B.php\` absent de ${dossier} ; lui écrire sa ligne (sort, lot, ce qui change) dans la partie de son dossier`], 'une ligne de 0-index.md ne compte pas');
  assert.deepEqual(resultats.doublon, [`C17 : \`app/B.php\` cité 2 fois dans ${dossier} (a.md, ligne 6 ; b.md, ligne 6) ; une seule ligne par fichier`]);
  assert.deepEqual(resultats.hors_de_la_liste, [`C17 : \`app/Inexistant.php\`, cité dans ${dossier} (b.md, ligne 6), n'est pas dans la liste figée 0-liste-de-reference.txt ; corriger son chemin ou retirer sa ligne`]);
  assert.deepEqual(resultats.sans_dossier, [`C17 : ${dossier} absent ; chaque fichier du code existant y a sa ligne (décision de l'éditeur du 08/12/2026)`]);
  assert.equal(resultats.sans_liste.length, 1, liste + ' absente : un seul échec');
  assert.match(resultats.sans_liste[0], /^C17 : la liste de référence figée cahier\/8-reprise-du-code-existant\/0-liste-de-reference\.txt est absente/u);
  assert.deepEqual(resultats.liste_vide, ['C17 : 0-liste-de-reference.txt ne contient aucun chemin']);
  assert.deepEqual(resultats.liste_sans_commit, ["C17 : 0-liste-de-reference.txt : l'en-tête ne dit pas le commit du code d'où la liste vient (une ligne « # Commit du code : … »)"]);
  assert.deepEqual(resultats.liste_mal_triee, ["C17 : 0-liste-de-reference.txt n'est pas triée, ou nomme deux fois un même chemin"]);
  assert.deepEqual(resultats.liste_en_double, ["C17 : 0-liste-de-reference.txt n'est pas triée, ou nomme deux fois un même chemin (app/A.php)"]);
  assert.equal(resultats.chemin_a_espaces.length, 1, 'un chemin à espaces en queue : un échec');
  assert.match(resultats.chemin_a_espaces[0], /^C17 : 0-liste-de-reference\.txt, ligne \d+ : le chemin « app\/B\.php  » a des espaces en tête ou en queue$/u);
});

test('C17 : tant que le code n\'a pas commencé, la liste figée est celle de git ls-files, dans les deux sens ; le code commencé, la comparaison s\'arrête ; hors d\'un dépôt git, C17 échoue', () => {
  const resultats = python(`${ESSAIS_DE_CAHIER_8}
BONNES_PARTIES = {'a.md': ['app/A.php', 'app/B.php'], 'b.md': ['tests/CTest.php']}
print(json.dumps({
  'identique': depot_git(LISTE, BONNES_PARTIES),
  'fichier_ajoute': depot_git(LISTE + ['app/Nouveau.php'], BONNES_PARTIES),
  'fichier_manquant': depot_git(['app/A.php', 'tests/CTest.php'], BONNES_PARTIES),
  'hors_de_la_reprise': depot_git(LISTE + ['maquette-et-cahier/x.md', 'notes/n.md'], BONNES_PARTIES),
  'code_commence': sans_la_comparaison(lambda: depot_git(LISTE + ['app/Nouveau.php', 'app/Renomme.php'], BONNES_PARTIES)),
  'hors_d_un_depot': hors_d_un_depot(),
}, ensure_ascii=False))`);
  const conseil = 'un fichier du code a changé sans que cahier/8-reprise-du-code-existant/ le suive ; si le code a commencé (L01), passer LE_CODE_A_COMMENCE à True dans outils/verifier.py';
  assert.deepEqual(resultats.identique, [], 'la liste figée et git ls-files sont les mêmes : C17 passe');
  assert.deepEqual(resultats.hors_de_la_reprise, [], 'maquette-et-cahier/, .claude/, notes/ et CLAUDE.md ne comptent pas');
  assert.deepEqual(resultats.fichier_ajoute, [`C17 : \`app/Nouveau.php\`, fichier du dépôt, n'est pas dans la liste figée ; ${conseil}`]);
  assert.deepEqual(resultats.fichier_manquant, [`C17 : \`app/B.php\`, dans la liste figée, n'est plus un fichier du dépôt ; ${conseil}`]);
  assert.deepEqual(resultats.code_commence, [], 'le code a commencé : un fichier ajouté ou renommé ne fait plus échouer C17');
  assert.equal(resultats.hors_d_un_depot, 'C17 : la comparaison de la liste figée de cahier/8-reprise-du-code-existant/ au dépôt se lit par « git ls-files » à la racine du dépôt', 'hors d\'un dépôt git, C17 échoue au lieu de passer en silence');
});

test('C17 : le dépôt lui-même passe ; sa liste figée tient les 2109 chemins du code existant, triés, sous un en-tête qui dit le commit', () => {
  const depot = python(`c = verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})
liste, echecs = verifier.lire_la_liste_figee(c['cahier'] / verifier.REPRISE)
print(json.dumps({'liste': len(liste), 'lecture': echecs, 'echecs': verifier.c17_reprise_du_code_existant(c), 'code_commence': verifier.LE_CODE_A_COMMENCE, 'depot': len(verifier.fichiers_du_depot(c['depot']))}, ensure_ascii=False))`);
  assert.equal(depot.liste, 2109, 'la liste figée tient les 2109 chemins');
  assert.deepEqual(depot.lecture, [], 'la liste figée est bien faite');
  assert.deepEqual(depot.echecs, [], 'le dépôt lui-même passe');
  assert.equal(depot.code_commence, false, 'le code n\'a pas commencé');
  assert.equal(depot.depot, 2109, 'git ls-files donne les mêmes 2109 fichiers');
  const texte = fs.readFileSync(path.join(DOSSIER_DE_LA_MAQUETTE, '..', 'cahier', '8-reprise-du-code-existant', '0-liste-de-reference.txt'), 'utf8');
  assert.match(texte, /^# Commit du code : 860014ae de la branche claude\/saas-invoice-editor-architecture-q6eizh/mu, 'l\'en-tête dit le commit du code');
});

/* Un faux tests/ et son faux état des lieux, pour C18 : une classe de base abstraite, une classe PHPUnit (deux méthodes
   test… et une méthode #[Test], une méthode d'aide et une classe abstraite qui ne comptent pas), un fichier Pest
   (test( et it(, un jeu de données), une fixture, et cahier/7 avec le module 1 et les tests généraux. */
const FAUX_TESTS = {
  'tests/TestCase.php': '<?php\n\nnamespace Tests;\n\nabstract class TestCase extends \\Illuminate\\Foundation\\Testing\\TestCase\n{\n}\n',
  'tests/Feature/Socle/ExempleTest.php': [
    '<?php', '', 'namespace Tests\\Feature\\Socle;', '', 'use PHPUnit\\Framework\\Attributes\\Test;', 'use Tests\\TestCase;', '',
    'class ExempleTest extends TestCase', '{',
    '    public function test_un(): void', '    {', '        $this->assertTrue(true);', '    }', '',
    '    public function test_deux(): void', '    {', "        $this->assertSame('a', 'a');", '    }', '',
    '    #[Test]', '    public function troisieme(): void', '    {', '        $this->aide();', '    }', '',
    '    private function aide(): void', '    {', '        $this->assertNull(null);', '    }', '}', '',
    'abstract class BaseAbstraiteTest extends TestCase', '{', '    public function test_jamais_lance(): void', '    {', '    }', '}', '',
  ].join('\n'),
  'tests/Browser/ParcoursTest.php': [
    '<?php', '', "test('un geste dans la page', function (): void {", "    expect(1)->toBe(1);", '});', '',
    "it('marche avec des données', function (int $n): void {", '    expect($n)->toBeInt();', '})->with([1, 2]);', '',
  ].join('\n'),
  'tests/Fixtures/donnees.json': '{}\n',
};
const CLE_DU_MODULE_1 = '`tests/Feature/Socle/ExempleTest` · `test_exemple`';
const CLE_AUTRE_DU_MODULE_1 = '`tests/Feature/Socle/ExempleTest` · `test_autre`';
const CLE_GENERALE = '`tests/Unit/Qualite/QualiteTest` · `test_seuils`';
const REPRIS = (...citations) => ['- **Tests existants repris** :', ...citations.map((citation) => `  - ${citation}`)].join('\n');
const CITE_UN = '`tests/Feature/Socle/ExempleTest.php` · `test_un`';
const CITE_DEUX = '`tests/Feature/Socle/ExempleTest.php` · `test_deux`';
const CITE_PEST = '`tests/Browser/ParcoursTest.php` · « marche avec des données »';
const FAUX_CAHIER_7 = {
  'module-01-socle.md': `# Module 1\n\n### ${CLE_DU_MODULE_1}\n\n- **Lot** : L01\n${REPRIS(CITE_UN, CITE_PEST)}\n\n### ${CLE_AUTRE_DU_MODULE_1}\n\n- **Lot** : L01\n`,
  'tests-generaux.md': `# Tests généraux\n\n### ${CLE_GENERALE}\n\n- **Lot** : L01\n${REPRIS(CITE_DEUX)}\n`,
};
const ENTREE = (titre, sort, module, cle) => [titre, '', '- **Ligne** : 1', `- **Sort** : ${sort}`, `- **Module** : ${module}`, `- **Clé** : ${cle}`,
  '- **Assertions** (1) :', '', '~~~~~', '## `test_dans_un_bloc` (ne compte pas : dans un bloc)', '1. $this->assertTrue(true)', '~~~~~', ''].join('\n');
const FAUX_ETAT_DES_LIEUX = {
  'TestCase.md': '# `tests/TestCase.php`\n\n- **Sort du fichier** : adapter\n- **Module** : tests généraux\n',
  'Fixtures/donnees.json.md': '# `tests/Fixtures/donnees.json`\n\n- **Sort du fichier** : garder\n- **Module** : 1\n',
  'Feature/Socle/ExempleTest.md': ['# `tests/Feature/Socle/ExempleTest.php`', '', '- **Sort du fichier** : adapter', '',
    ENTREE('## `test_un`', 'garder', '1', CLE_DU_MODULE_1),
    ENTREE('## `test_deux`', 'adapter', 'tests généraux', CLE_GENERALE),
    ENTREE('## `troisieme`', 'retirer', '19', '—')].join('\n'),
  'Browser/ParcoursTest.md': ['# `tests/Browser/ParcoursTest.php`', '', '- **Sort du fichier** : adapter', '',
    ENTREE('## « un geste dans la page »', 'adapter', '5', 'à reprendre par le module 5'),
    ENTREE('## « marche avec des données »', 'remplacer', '1', CLE_DU_MODULE_1)].join('\n'),
};

test('C18 : la copie passe ; sur un faux tests/, un test oublié, en double, inexistant, sans sort, sans module, dont la clé n\'existe pas, ou que les entrées ne citent pas en retour, échoue une fois', () => {
  const racine = fs.mkdtempSync(path.join(os.tmpdir(), 'piliqi-c18-'));
  try {
    Object.entries(FAUX_TESTS).forEach(([nom, texte]) => {
      fs.mkdirSync(path.dirname(path.join(racine, nom)), { recursive: true });
      fs.writeFileSync(path.join(racine, nom), texte, 'utf8');
    });
    const cahier7 = path.join(racine, 'cahier', '7-tests-de-piliqi');
    Object.entries(FAUX_CAHIER_7).forEach(([nom, texte]) => {
      fs.mkdirSync(cahier7, { recursive: true });
      fs.writeFileSync(path.join(cahier7, nom), texte, 'utf8');
    });
    const resultats = python([
      'import pathlib, shutil',
      `racine = pathlib.Path(${JSON.stringify(racine)})`,
      `etat = ${JSON.stringify(FAUX_ETAT_DES_LIEUX)}`,
      `cahier = ${JSON.stringify(FAUX_CAHIER_7)}`,
      'c = {"tests": racine / "tests", "cahier": racine / "cahier"}',
      'dossier = racine / "cahier" / "7-tests-de-piliqi" / "tests-existants"',
      'def essai(changer=lambda e: e, changer_le_cahier=lambda e: e):',
      '    if dossier.exists():',
      '        shutil.rmtree(dossier)',
      '    for nom, texte in changer(dict(etat)).items():',
      '        (dossier / nom).parent.mkdir(parents=True, exist_ok=True)',
      '        (dossier / nom).write_text(texte, encoding="utf-8")',
      '    for nom, texte in changer_le_cahier(dict(cahier)).items():',
      '        (dossier.parent / nom).write_text(texte, encoding="utf-8")',
      '    return verifier.c18_tests_existants(c)',
      'def ensemble(*changements):',
      '    def changement(e):',
      '        for un_changement in changements:',
      '            e = un_changement(e)',
      '        return e',
      '    return changement',
      'def remplacer(nom, avant, apres, fois=1):',
      '    def changement(e):',
      '        assert avant in e[nom], (nom, avant)',
      '        e[nom] = e[nom].replace(avant, apres, fois)',
      '        return e',
      '    return changement',
      'def sans(nom):',
      '    def changement(e):',
      '        del e[nom]',
      '        return e',
      '    return changement',
      'def avec(nom, texte):',
      '    def changement(e):',
      '        e[nom] = texte',
      '        return e',
      '    return changement',
      'E = "Feature/Socle/ExempleTest.md"',
      'P = "Browser/ParcoursTest.md"',
      'M = "module-01-socle.md"',
      'G = "tests-generaux.md"',
      `CITE_UN = ${JSON.stringify('  - ' + CITE_UN)}`,
      `CITE_DEUX = ${JSON.stringify('  - ' + CITE_DEUX)}`,
      `CITE_PEST = ${JSON.stringify('  - ' + CITE_PEST)}`,
      `AUTRE = ${JSON.stringify('### ' + CLE_AUTRE_DU_MODULE_1 + '\n\n- **Lot** : L01\n')}`,
      `REPRIS = ${JSON.stringify('- **Tests existants repris** :')}`,
      'un = etat[E][etat[E].index("## `test_un`"):etat[E].index("## `test_deux`")]',
      'tests, problemes = verifier.tests_existants(racine / "tests")',
      'print(json.dumps({',
      '  "tests": sorted([r, n, s] for r, n, _, s in tests), "problemes": problemes,',
      '  "juste": essai(),',
      '  "oublie": essai(remplacer(E, un, "")),',
      '  "en_double": essai(remplacer(E, un, un + un)),',
      '  "inexistant": essai(remplacer(E, un, un + un.replace("test_un", "test_inconnu"))),',
      '  "sans_sort": essai(remplacer(E, "- **Sort** : garder\\n", "")),',
      '  "sort_inconnu": essai(remplacer(E, "- **Sort** : garder", "- **Sort** : conserver")),',
      '  "sans_module": essai(remplacer(E, "- **Module** : tests généraux\\n", "")),',
      '  "cle_absente": essai(remplacer(E, "- **Clé** : " + ' + JSON.stringify(CLE_DU_MODULE_1) + ', "- **Clé** : `tests/Feature/Socle/ExempleTest` · `test_inconnu`")),',
      '  "cle_d_un_autre_fichier": essai(remplacer(E, "- **Clé** : " + ' + JSON.stringify(CLE_GENERALE) + ', "- **Clé** : " + ' + JSON.stringify(CLE_DU_MODULE_1) + ')),',
      '  "cle_d_un_module_non_ecrit": essai(remplacer(P, "à reprendre par le module 5", "`tests/Feature/Achats/AchatTest` · `test_achat`")),',
      '  "mauvais_numero": essai(remplacer(P, "à reprendre par le module 5", "à reprendre par le module 6")),',
      '  "titre_phpunit_d_un_pest": essai(remplacer(P, "## « un geste dans la page »", "## `un geste dans la page`")),',
      '  "fichier_sans_etat": essai(sans(P)),',
      '  "etat_sans_fichier": essai(avec("Feature/Socle/AutreTest.md", "# `tests/Feature/Socle/AutreTest.php`\\n\\n- **Sort du fichier** : garder\\n")),',
      '  "mauvais_titre": essai(remplacer("TestCase.md", "# `tests/TestCase.php`", "# `tests/Base.php`")),',
      '  "sans_sort_du_fichier": essai(remplacer("TestCase.md", "- **Sort du fichier** : adapter\\n", "")),',
      '  "non_cite": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", "")),',
      '  "cite_par_deux_entrees": essai(changer_le_cahier=remplacer(M, AUTRE, AUTRE + REPRIS + "\\n" + CITE_UN + "\\n")),',
      '  "citation_d_un_test_inexistant": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n" + CITE_UN.replace("test_un", "test_inconnu") + "\\n")),',
      '  "citation_d_un_fichier_inexistant": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n" + CITE_UN.replace("ExempleTest.php", "AutreTest.php") + "\\n")),',
      '  "citation_mal_formee": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n  - ExempleTest · test_un\\n")),',
      '  "methode_citee_en_description": essai(changer_le_cahier=remplacer(M, CITE_UN, CITE_UN.replace("`test_un`", "« test_un »"))),',
      '  "pest_cite_en_methode": essai(changer_le_cahier=remplacer(M, CITE_PEST, CITE_PEST.replace("« marche avec des données »", "`marche avec des données`"))),',
      '  "cite_deux_fois_par_l_entree": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n" + CITE_UN + "\\n")),',
      '  "citation_d_un_test_retire": essai(changer_le_cahier=remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n" + CITE_UN.replace("test_un", "troisieme") + "\\n")),',
      '  "cle_d_une_autre_entree": essai(remplacer(E, "- **Clé** : " + ' + JSON.stringify(CLE_DU_MODULE_1) + ', "- **Clé** : " + ' + JSON.stringify(CLE_AUTRE_DU_MODULE_1) + ')),',
      '  "citation_dans_l_autre_fichier": essai(changer_le_cahier=ensemble(remplacer(G, REPRIS + "\\n" + CITE_DEUX + "\\n", ""), remplacer(M, CITE_UN + "\\n", CITE_UN + "\\n" + CITE_DEUX + "\\n"))),',
      '  "citation_d_un_module_non_ecrit": essai(changer_le_cahier=remplacer(M, CITE_PEST, CITE_PEST + "\\n" + CITE_PEST.replace("marche avec des données", "un geste dans la page"))),',
      '}, ensure_ascii=False))',
    ].join('\n'));
    assert.deepEqual(resultats.problemes, []);
    assert.deepEqual(resultats.tests, [
      ['tests/Browser/ParcoursTest.php', 'marche avec des données', 'pest'],
      ['tests/Browser/ParcoursTest.php', 'un geste dans la page', 'pest'],
      ['tests/Feature/Socle/ExempleTest.php', 'test_deux', 'phpunit'],
      ['tests/Feature/Socle/ExempleTest.php', 'test_un', 'phpunit'],
      ['tests/Feature/Socle/ExempleTest.php', 'troisieme', 'phpunit'],
    ], 'les tests de PHPUnit et de Pest, sans l\'aide ni la classe abstraite');
    assert.deepEqual(resultats.juste, []);
    const uneFois = (nom, motif) => {
      assert.equal(resultats[nom].length, 1, `${nom} : ${JSON.stringify(resultats[nom])}`);
      assert.match(resultats[nom][0], motif, nom);
    };
    uneFois('oublie', /^C18 : le test test_un \(tests\/Feature\/Socle\/ExempleTest\.php, ligne 10\) n'a pas d'entrée dans tests-existants\/Feature\/Socle\/ExempleTest\.md$/u);
    uneFois('en_double', /^C18 : tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+ : test_un a deux entrées \(lignes \d+ et \d+\)/u);
    uneFois('inexistant', /^C18 : tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+ : l'entrée test_inconnu ne désigne aucun test de tests\/Feature\/Socle\/ExempleTest\.php/u);
    uneFois('sans_sort', /: test_un n'a pas de sort parmi garder, adapter, remplacer, retirer$/u);
    uneFois('sort_inconnu', /: test_un n'a pas de sort parmi garder, adapter, remplacer, retirer$/u);
    uneFois('sans_module', /: test_deux n'a pas de module \(1 à 19, ou « tests généraux »\)$/u);
    uneFois('cle_absente', /: test_un \(garder\) cite la clé « `tests\/Feature\/Socle\/ExempleTest` · `test_inconnu` », qui n'est pas une entrée de module-01-socle\.md/u);
    uneFois('cle_d_un_autre_fichier', /: test_deux \(adapter\) cite la clé « `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` », qui n'est pas une entrée de tests-generaux\.md/u);
    uneFois('cle_d_un_module_non_ecrit', /: un geste dans la page est du module 5, dont le fichier de cahier\/7 n'est pas écrit ; sa clé s'écrit « à reprendre par le module 5 »$/u);
    uneFois('mauvais_numero', /: un geste dans la page est du module 5, dont le fichier de cahier\/7 n'est pas écrit ; sa clé s'écrit « à reprendre par le module 5 »$/u);
    uneFois('titre_phpunit_d_un_pest', /: un geste dans la page s'écrit « ## `nom` » pour une méthode PHPUnit, « ## « description » » pour un test Pest$/u);
    uneFois('fichier_sans_etat', /^C18 : tests\/Browser\/ParcoursTest\.php n'a pas son état des lieux tests-existants\/Browser\/ParcoursTest\.md$/u);
    uneFois('etat_sans_fichier', /^C18 : tests-existants\/Feature\/Socle\/AutreTest\.md ne désigne aucun fichier de tests\/ ; le retirer, ou corriger son chemin$/u);
    uneFois('mauvais_titre', /^C18 : tests-existants\/TestCase\.md ne s'ouvre pas sur le titre « # `tests\/TestCase\.php` »$/u);
    uneFois('sans_sort_du_fichier', /^C18 : tests-existants\/TestCase\.md n'a pas de « Sort du fichier » parmi garder, adapter, remplacer, retirer$/u);
    uneFois('non_cite', /^C18 : tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+ : test_un \(garder\) n'est cité par aucune entrée ; l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` de module-01-socle\.md le cite dans « Tests existants repris »$/u);
    uneFois('cite_par_deux_entrees', /^C18 : tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+ : test_un est cité par 2 entrées \(module-01-socle\.md · `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` ; module-01-socle\.md · `tests\/Feature\/Socle\/ExempleTest` · `test_autre`\) ; seule l'entrée de sa clé, `tests\/Feature\/Socle\/ExempleTest` · `test_exemple`, le cite$/u);
    uneFois('citation_d_un_test_inexistant', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Feature\/Socle\/ExempleTest\.php · test_inconnu, qui n'est pas un test de tests\/ ; corriger la citation, ou la retirer$/u);
    uneFois('citation_d_un_fichier_inexistant', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Feature\/Socle\/AutreTest\.php · test_un, qui n'est pas un test de tests\/ ; corriger la citation, ou la retirer$/u);
    uneFois('citation_mal_formee', /^C18 : module-01-socle\.md, ligne \d+ : « - ExempleTest · test_un » n'est pas une citation de « Tests existants repris » ; une par ligne/u);
    uneFois('methode_citee_en_description', /^C18 : module-01-socle\.md, ligne \d+ : tests\/Feature\/Socle\/ExempleTest\.php · test_un se cite « `méthode` » pour une méthode PHPUnit, « « description » » pour un test Pest$/u);
    uneFois('pest_cite_en_methode', /^C18 : module-01-socle\.md, ligne \d+ : tests\/Browser\/ParcoursTest\.php · marche avec des données se cite « `méthode` » pour une méthode PHPUnit, « « description » » pour un test Pest$/u);
    uneFois('cite_deux_fois_par_l_entree', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite deux fois tests\/Feature\/Socle\/ExempleTest\.php · test_un \(lignes \d+ et \d+\) ; n'en garder qu'une$/u);
    uneFois('citation_d_un_test_retire', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Feature\/Socle\/ExempleTest\.php · troisieme, que son état des lieux \(tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+\) retire ; un test retiré n'est repris par aucune entrée$/u);
    uneFois('cle_d_une_autre_entree', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Feature\/Socle\/ExempleTest\.php · test_un, dont l'état des lieux \(tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+\) nomme la clé « `tests\/Feature\/Socle\/ExempleTest` · `test_autre` » \(module-01-socle\.md\) ; la citation va dans l'entrée que nomme sa clé$/u);
    uneFois('citation_dans_l_autre_fichier', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Feature\/Socle\/ExempleTest\.php · test_deux, dont l'état des lieux \(tests-existants\/Feature\/Socle\/ExempleTest\.md, ligne \d+\) nomme la clé « `tests\/Unit\/Qualite\/QualiteTest` · `test_seuils` » \(tests-generaux\.md\) ; la citation va dans l'entrée que nomme sa clé$/u);
    uneFois('citation_d_un_module_non_ecrit', /^C18 : module-01-socle\.md, ligne \d+ : l'entrée `tests\/Feature\/Socle\/ExempleTest` · `test_exemple` cite tests\/Browser\/ParcoursTest\.php · un geste dans la page, dont l'état des lieux \(tests-existants\/Browser\/ParcoursTest\.md, ligne \d+\) nomme la clé « à reprendre par le module 5 » \(module-05-[a-z-]+\.md\) ; la citation va dans l'entrée que nomme sa clé$/u);
  } finally {
    fs.rmSync(racine, { recursive: true, force: true });
  }
  assert.deepEqual(python(`print(json.dumps(verifier.c18_tests_existants(verifier.chemins(${JSON.stringify(DOSSIER_DE_LA_MAQUETTE)})), ensure_ascii=False))`), [], 'la copie elle-même passe');
});
