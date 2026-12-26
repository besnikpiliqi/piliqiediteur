"""Règle à la main le registre des noms, des tables proposées et des index demandés (tâche 3, critique A2, A3, B1,
B3, B4, B5, B6, B7, B8), sur une racine du plan : la vraie, ou une copie d'essai.

Écrit :
- donnees/noms-partages.tsv : les noms que la critique règle, chacun avec sa partie propriétaire, son lot et une seule
  signature ; les autres noms des parties y entrent par la fusion ;
- donnees/tables-proposees.tsv : une ligne « demandée » par table qu'une partie non propriétaire proposait, et la
  table des lignes d'écriture de la société (A2) ;
- les .noms.tsv des trois parties d'essai : signature du registre recopiée mot pour mot, lot donné, propriétaire réglé ;
- les .tables-proposees.json des trois parties d'essai : seules les tables de la partie restent proposées, les autres
  passent en demandes (leur entrée d'origine gardée dans travail/plan-socle/demandes-de-tables.json) ;
  etats_preuve_facture passe chez son propriétaire etablissement/factures (B3) ; la clé de reprises_totaux_societe
  vise dossiers_cabinet ;
- deux cellules de texte : l'index factures_client_ouvertes_idx dans la fiche factures (B3), la clé exacte de
  totaux_ventes_taux_jour dans le tableau du tableau de bord (B5).

Usage : python3 -I regler_registre.py RACINE, puis python3 -I completer_registre.py RACINE (clé exacte de
totaux_ventes_taux_jour dans sa signature, B5 ; compte auxiliaire des lignes de GenererLesEcritures, A2) : le registre
réglé est le résultat des deux, suivis de la fusion écrite.
Refuse de toucher un fichier dont le texte attendu n'est pas trouvé une seule fois (rien n'est alors écrit).
"""
import json
import os
import sys

if len(sys.argv) != 2:
    sys.exit('usage : python3 -I regler_registre.py RACINE')
R = os.path.abspath(sys.argv[1])
ENTETE_NOMS = '# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource'
ENTETE_TABLES = '# table\tniveau\tpartie\tetat\tproposee_par\tdemandee_par\tregle\tsource'
ECRITS = {}


def lire(chemin):
    return open(chemin, encoding='utf-8').read()


def lignes_tsv(chemin):
    out = []
    for l in lire(chemin).split('\n'):
        if l.strip():
            out.append(l.split('\t'))
    return out


# ---------------------------------------------------------------- signatures communes
commun = {x[0]: x for x in lignes_tsv(f'{R}/sortie/commun/tables-de-la-base.noms.tsv') if not x[0].startswith('#')}


def sig_commune(nom):
    return commun[nom][2]


def lot_commun(nom):
    return commun[nom][4]


SIG = {
    'GardeDesFonctions': (
        "(société, fonction, jour) : oui ou non, d'après la période de fonctions_societe en vigueur ce jour-là, lue "
        "dans la transaction du geste, jamais d'après une liste ou un prix écrits dans le code ; seule garde de "
        "chaque route, action et tâche d'une fonction, aussi depuis un établissement"),
    'TvaDeLaPeriode': (
        "(société, portée : un établissement ou « Toute la société », période : un mois ou la période d'une "
        "déclaration) : en centimes, la TVA collectée, la TVA déductible des achats, la TVA déductible des charges "
        "validées et, à part, celle des charges à valider, les régularisations (acomptes, détaxe au visa, prorata, "
        "retards d'une période déjà déclarée), la TVA à payer réelle (charges validées) et estimée (avec les charges "
        "à valider), puis, quand la portée compte tous les établissements de la société situés dans un territoire "
        "de la TVA, le montant de la CA3 déposée de la période, l'écart entre ce montant et l'estimation, et le "
        "report du crédit ; additionne les montants enregistrés, chacun au mois de son établissement, jamais la TVA "
        "d'une ligne du guichet unique (OSS) ; seule source de la TVA d'une période pour tous les écrans, aucun "
        "écran n'additionnant lui-même"),
    'GenererLesEcritures': (
        "(document ou événement d'origine, désigné par son établissement, sa sorte et son uuid ; journal ; date ; "
        "pièce ; lignes : compte, débit et crédit en centimes) : écrit l'écriture générée, née validée, en ajout "
        "seul, dans la transaction du document ou de l'événement qui la fait (chacun de comptabilite.md:39), "
        "quelle que soit la tenue de l'exercice ; journaux de l'établissement (VT, AC, CA-ESP, CA-CB, CA-CHQ, "
        "CA-VIR, CA-TR, CA-DG, CA-EL, suffixés du code de l'établissement) ou de la société (CH, BQ01…, TV, OD, "
        "IN, AN) ; date du document au calendrier de son établissement ; un seul livre-journal et un seul FEC par "
        "SIREN, dans les tables d'écritures de la société, jamais celles d'un dossier du cabinet"),
    'CompterFacture': (
        "(établissement, ou société pour une facture reçue « À attribuer », jour au calendrier de l'établissement, "
        "nature_document, facture_rectifiee_id, facture_remplacee_id) : ajoute la facture comptée à "
        "totaux_factures_jour par TableDeTotaux::ajouter, dans la transaction qui l'émet ou l'enregistre, sous le "
        "verrou de sa série pour une facture émise ; le compte ne change jamais ; un avoir n'est jamais compté"),
    'RegistreAEncaisser': (
        "(document émis, paiement, contre-passation ou imputation d'un avoir) : ajoute à totaux_a_encaisser "
        "(établissement, vendeur, jour d'échéance, facture ou retenue de garantie) le nombre, le restant dû et le "
        "contre-passé, par TableDeTotaux::ajouter, dans la transaction du geste, depuis les montants enregistrés ; "
        "le retard se calcule à la lecture"),
    'CompterPiece': (
        "(établissement, jour de la pièce au calendrier de l'établissement, nature : facture ou ticket, paiement, "
        "avoir, clôture de caisse, facture d'achat, avoir fournisseur, paiement d'un rachat ou règlement d'un "
        "déposant, sans fichier : oui ou non) : ajoute la pièce à totaux_pieces_jour par TableDeTotaux::ajouter, à "
        "sa naissance et à l'ajout de son fichier, dans la transaction du geste du client qui la fait ; ne compte "
        "jamais dans la place des documents (compte_dans_la_place)"),
    'compte_dans_la_place': (
        "(p_taille bigint) RETURNS boolean LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = "
        "pg_catalog, public, pg_temp : ajoute un envoi compté à la place de la société du contexte "
        "(place_documents), dans la transaction de l'envoi, la ligne de la société verrouillée FOR UPDATE en "
        "dernier, après la ligne de tête du journal d'audit que le geste écrit, erreur si aucune ligne ; rend oui "
        "ou non, jamais la place utilisée ni la place comprise ; note sous le même verrou le seuil franchi (80 % ou "
        "premier refus) ; rend toujours oui, sans seuil, pour un cabinet d'expertise comptable tant que son "
        "abonnement ne fixe pas sa place comprise ; EXECUTE au rôle de PILIQI"),
    'retirer_de_la_place': (
        "(p_taille bigint) RETURNS void LANGUAGE plpgsql VOLATILE SECURITY DEFINER SET search_path = pg_catalog, "
        "public, pg_temp : retire de la place de la société du contexte un fichier compté effacé, sans jamais "
        "bloquer l'effacement ; une place qui passerait sous zéro s'arrête à zéro, l'écart écrit aux journaux du "
        "système et repris la nuit ; même ordre de verrous que compte_dans_la_place ; EXECUTE au rôle de PILIQI"),
    'PreferencesDuTableauDeBord': (
        "(compte, écran : « societe » ou « etablissement », réglages : graphiques affichés, leur ordre, leur type "
        "et leurs filtres) : enregistre en arrière-plan la ligne du compte pour cet écran dans "
        "preferences_tableau_de_bord, unicité (societe_id, user_id, ecran), dans la société de la session ; valeur "
        "inconnue refusée (W1)"),
    'AnonymiserLesFiches': (
        "(fiches cochées par uuid, jeton) : relit chaque fiche dans l'établissement actif avant d'écrire, puis "
        "anonymise chaque client particulier qui n'a ni facture due, ni devis envoyé qui attend sa réponse, ni "
        "document en brouillon, sans jamais changer un document émis, et dit le refus de chaque autre fiche ; "
        "jeton unique et journal d'audit (W2)"),
    'FichesAAnonymiser': (
        "(établissement, page) : clients particuliers inactifs depuis 3 ans, 50 par page, chacun avec le nombre de "
        "ses factures (tickets et avoirs compris) par factures_client_idx et de ses devis par devis_client_idx, "
        "dans l'établissement de la session (N4.6, essai F14b)"),
    'StockASurveiller': (
        "(établissement) : nombre des produits suivis en stock à leur seuil ou dessous, dont ceux en rupture, et "
        "les cinq plus bas, lus par produits_stock_a_surveiller_idx dans l'établissement de la session, pour qui "
        "voit les achats"),
    'CaissesOuvertes': (
        "(établissement) : pour chaque compte qui vend dans l'établissement, le propriétaire compris, qui y vend "
        "d'office, son dernier relevé de caisse et s'il a une vente ou un encaissement après lui, quel qu'en soit "
        "le jour (caisse encore ouverte), lus par clotures_caisse_personnelles_derniere_idx et "
        "paiements_vendeur_idx dans l'établissement de la session"),
    'LignesDesAchatsValides': (
        "(établissement, début, fin) : lignes des factures d'achat validées de la période (produit, quantité, coût "
        "d'entrée HT net, fournisseur, date de la facture), lues par factures_achat_validees_idx puis "
        "lignes_achat_facture_idx dans l'établissement de la session, pour l'écart des prix d'achat"),
    'QuestionsDesPieces': (
        "(compte, établissement) : questions ouvertes du comptable sur les pièces de l'établissement que le compte "
        "voit, avec leurs réponses, lues dans les tables du lien ou de la déclaration, jamais celles d'une pièce "
        "qu'il ne voit pas (isolation-cabinets.md:83, N15.5)"),
}

# ---------------------------------------------------------------- 1. les trois .noms.tsv d'essai
tdb_path = f'{R}/sortie/etablissement/tableau-de-bord.noms.tsv'
tdb = {x[0]: x for x in lignes_tsv(tdb_path) if not x[0].startswith('#')}
SIG['TableDeTotaux'] = tdb['TableDeTotaux'][2]
SIG['RegistreDesTotaux'] = tdb['RegistreDesTotaux'][2]
ETAT_DES_TOTAUX = tdb['EtatDesTotaux'][2]
if not ETAT_DES_TOTAUX.startswith('etat(portee, table) : '):
    sys.exit('EtatDesTotaux : signature inattendue')
SIG['EtatDesTotaux'] = '(portee, table) : ' + ETAT_DES_TOTAUX[len('etat(portee, table) : '):]
for n in ('EnregistrerJeton', 'InscrireAuJournal', 'verrouiller_lien_du_cabinet', 'sans_casse_ni_accents',
          'forme_compacte', 'garde_ajout_seul', 'garde_auteur_de_l_etablissement', 'jour_de_l_etablissement',
          'fuseau_du_territoire'):
    SIG[n] = sig_commune(n)

ALIGNE = 'signature du registre (tâche 3)'

# nom -> {colonne: valeur} ; colonnes : 0 nom, 1 sorte, 2 signature, 3 partie, 4 lot, 5 etat, 6 source
CHANGEMENTS = {
    'societe/charges': {
        'retirer_de_la_place': {2: SIG['retirer_de_la_place'], 4: 'L90'},
        'GardeDesFonctions': {2: SIG['GardeDesFonctions']},
        'ReglerLesTypesHabituelsAction': {4: 'L34'},
        'TvaDeLaPeriode': {2: SIG['TvaDeLaPeriode']},
        'GenererLesEcritures': {2: SIG['GenererLesEcritures'], 4: 'L37'},
        'CreerUneImmobilisationAction': {4: 'L104'},
        'EnregistrerJeton': {2: SIG['EnregistrerJeton'], 4: 'L08'},
        'InscrireAuJournal': {2: SIG['InscrireAuJournal'], 4: 'L05'},
        'AvertirParLaCloche': {4: 'L08'},
        'sans_casse_ni_accents': {2: SIG['sans_casse_ni_accents'], 4: lot_commun('sans_casse_ni_accents')},
        'forme_compacte': {2: SIG['forme_compacte'], 4: lot_commun('forme_compacte')},
    },
    'etablissement/factures': {
        'GardeDesFonctions': {2: SIG['GardeDesFonctions']},
        'RembourserLaDetaxe': {3: 'etablissement/avoirs', 4: 'L24'},
        'TableDeTotaux': {2: SIG['TableDeTotaux']},
        'EmettreAvoirAction': {4: 'L23'},
        'ImputerAvoirSurSesFacturesAction': {4: 'L23'},
        'InscrireEvenement': {4: 'L20'},
        'SortirDuStock': {4: 'L17'},
        'GenererEcriture': {0: 'GenererLesEcritures', 2: SIG['GenererLesEcritures'], 3: 'societe/ecritures',
                            4: 'L37'},
        'EnregistrerJeton': {2: SIG['EnregistrerJeton'], 4: 'L08'},
        'InscrireAuJournal': {2: SIG['InscrireAuJournal'], 4: 'L05'},
        'garde_ajout_seul': {2: SIG['garde_ajout_seul'], 4: lot_commun('garde_ajout_seul')},
        'garde_auteur_de_l_etablissement': {2: SIG['garde_auteur_de_l_etablissement'],
                                            4: lot_commun('garde_auteur_de_l_etablissement')},
        'jour_de_l_etablissement': {2: SIG['jour_de_l_etablissement'], 4: lot_commun('jour_de_l_etablissement')},
        'sans_casse_ni_accents': {2: SIG['sans_casse_ni_accents'], 4: lot_commun('sans_casse_ni_accents')},
        'TvaDeLaPeriode': {2: SIG['TvaDeLaPeriode']},
        'fuseau_du_territoire': {2: SIG['fuseau_du_territoire'], 4: lot_commun('fuseau_du_territoire')},
    },
    'etablissement/tableau-de-bord': {
        'EtatDesTotaux': {2: SIG['EtatDesTotaux']},
        'TvaDeLaPeriode': {2: SIG['TvaDeLaPeriode']},
        'PreferencesDuTableauDeBord': {2: SIG['PreferencesDuTableauDeBord']},
        'AnonymiserLesFiches': {2: SIG['AnonymiserLesFiches'], 4: 'L80'},
        'FichesAAnonymiser': {2: SIG['FichesAAnonymiser'], 4: 'L80'},
        'StockASurveiller': {2: SIG['StockASurveiller']},
        'CaissesOuvertes': {2: SIG['CaissesOuvertes']},
        'LignesDesAchatsValides': {2: SIG['LignesDesAchatsValides']},
        'QuestionsDesPieces': {2: SIG['QuestionsDesPieces'], 4: 'L49'},
        'GardeDesFonctions': {2: SIG['GardeDesFonctions']},
    },
}

for pid, ch in CHANGEMENTS.items():
    chemin = f'{R}/sortie/{pid}.noms.tsv'
    lignes = lignes_tsv(chemin)
    sortie = [ENTETE_NOMS]
    vus = set()
    for x in lignes:
        if x[0].startswith('#') or x[0] == 'nom':
            continue
        if len(x) != 7:
            sys.exit(f'{pid} : {x[0]} : {len(x)} colonnes')
        if x[0] in ch:
            vus.add(x[0])
            for k, v in ch[x[0]].items():
                x[k] = v
            if ALIGNE not in x[6]:
                x[6] = x[6] + ' ; ' + ALIGNE
        sortie.append('\t'.join(x))
    manquants = set(ch) - vus
    if manquants:
        sys.exit(f'{pid} : noms attendus absents : {", ".join(sorted(manquants))}')
    ECRITS[chemin] = '\n'.join(sortie) + '\n'

# ---------------------------------------------------------------- 2. registre des noms
SRC_A3 = 'critique A3 ; tva-exigible-et-regimes.md:15 ; charges-et-tva.md:84, :86, :87 ; tableau-de-bord.md:85 ; ' \
         'demandé par societe/charges, etablissement/factures, etablissement/tableau-de-bord'
REGISTRE = [
    ('CompterFacture', 'action', SIG['CompterFacture'], 'societe/fonctions-et-options', 'L21', 'demandé',
     'etablissement/factures (factures.donnees-3.md:9) ; abonnements-formules.md:40 ; cahier/5, L21 et L91 (la table '
     'naît avec son premier écrivain) ; L21 hors des lots de la partie au découpage (a-realigner.md)'),
    ('RegistreAEncaisser', 'action', SIG['RegistreAEncaisser'], 'etablissement/paiements', 'L22', 'demandé',
     'etablissement/factures (factures.donnees-3.md:97) ; vitesse-et-tables-de-totaux.md:34 ; cahier/5, L91 '
     '(totaux_a_encaisser naît en L22)'),
    ('CompterPiece', 'action', SIG['CompterPiece'], 'etablissement/factures-d-achat', 'L17', 'demandé',
     'etablissement/factures (factures.md, section 9, point 20) ; vitesse-et-tables-de-totaux.md:37 ; lot du premier '
     'écrivain, cahier/5 L91 rangeant les tables du cabinet en L48 et L53 (a-realigner.md)'),
    ('RegistreDesTotaux', 'registre', SIG['RegistreDesTotaux'], 'etablissement/tableau-de-bord', 'L91', 'fixé',
     'etablissement/tableau-de-bord (tableau-de-bord.md, section 4) ; critique B1 ; etablissement/factures (son '
     'point 17 : écrivain)'),
    ('TableDeTotaux', 'contrat', SIG['TableDeTotaux'], 'etablissement/tableau-de-bord', 'L91', 'fixé',
     'etablissement/tableau-de-bord (tableau-de-bord.md, section 4) ; critique B1 ; vitesse-et-tables-de-totaux.md:17-19'),
    ('factures_chercher_par_nom', 'fonction de la base',
     '(p_texte text) RETURNS SETOF bigint, SECURITY DEFINER, propriétaire piliqi_migrations : id des factures de '
     "l'établissement du contexte dont le nom du client contient le texte, 3 caractères au moins, \\ % _ échappés, "
     'par factures_recherche_trgm_idx ; relus sous la sécurité des lignes',
     'etablissement/factures', 'L21', 'fixé',
     'etablissement/factures (F05 ; factures.donnees-3.md, fonctions de lecture hors portée) ; critique B1 ; '
     'tables-de-la-base.md:106'),
    ('verrouiller_lien_du_cabinet', 'fonction de la base', SIG['verrouiller_lien_du_cabinet'],
     'societe/cabinet-comptable', 'L48', 'demandé',
     'commun/tables-de-la-base (critique B8 ; section 9, point 12) ; tables-de-la-base.md:167 ; societe/charges '
     '(CH-R04) ; lien_actif_du_cabinet_pour_les_charges s\'y fond, retiré du registre'),
    ('compte_dans_la_place', 'fonction de la base', SIG['compte_dans_la_place'], 'societe/abonnement', 'L90',
     'demandé', 'societe/charges (D16) ; etablissement/factures ; vitesse-et-tables-de-totaux.md:97 ; '
     'place-des-documents.md:16 ; abonnements.md:98 ; lot : premier lot de la partie dans l\'ordre de cahier/5, '
     'place-des-documents.md n\'ayant aucun lot au relevé'),
    ('retirer_de_la_place', 'fonction de la base', SIG['retirer_de_la_place'], 'societe/abonnement', 'L90',
     'demandé', 'societe/charges (D16) ; vitesse-et-tables-de-totaux.md:97 ; lot de compte_dans_la_place'),
    ('EnregistrerJeton', 'action', SIG['EnregistrerJeton'], 'commun/demandes-repetees', 'L08', 'demandé',
     'commun/tables-de-la-base (critique B1 ; section 9, points 10 et 16) ; demandes-repetees.md:35, :36 ; '
     'tables-de-la-base.md:65'),
    ('InscrireAuJournal', 'action', SIG['InscrireAuJournal'], 'commun/emails-audit-et-fichiers', 'L05', 'demandé',
     'commun/tables-de-la-base (critique B1 ; section 9, point 16) ; tables-de-la-base.md:165 ; '
     'emails-audit-fichiers.md:38'),
    ('GardeDesFonctions', 'garde', SIG['GardeDesFonctions'], 'societe/fonctions-et-options', 'L90', 'demandé',
     'critique B1 ; abonnements-formules.md:55 ; cahier/5, L90 ; demandé par societe/charges, etablissement/factures, '
     'etablissement/tableau-de-bord'),
    ('TvaDeLaPeriode', 'lecture', SIG['TvaDeLaPeriode'], 'societe/tva', 'L35', 'demandé', SRC_A3),
    ('GenererLesEcritures', 'action', SIG['GenererLesEcritures'], 'societe/ecritures', 'L37', 'demandé',
     'critique A2 ; comptabilite.md:26, :38, :39, :60 ; cahier/5, L37 ; demandé par societe/charges et '
     'etablissement/factures (qui l\'appelait GenererEcriture, à cabinet/ecritures)'),
]
reg = [ENTETE_NOMS]
for r in REGISTRE:
    if len(r) != 7:
        sys.exit(f'registre : {r[0]} : {len(r)} colonnes')
    reg.append('\t'.join(c.replace('\t', ' ').replace('\n', ' ') for c in r))
ECRITS[f'{R}/donnees/noms-partages.tsv'] = '\n'.join(reg) + '\n'

# ---------------------------------------------------------------- 3. tables : seules les tables de la partie restent proposées
CLE_DOSSIERS = 'clé composée reprises_totaux_societe_dossier_fk (societe_id, dossier_id) vers dossiers (societe_id, id)'
CLE_DOSSIERS_NOUVELLE = ('clé composée reprises_totaux_societe_dossier_fk (societe_id, dossier_id) vers dossiers_cabinet '
                         '(societe_id, id)')
NIVEAU_DEMANDE = {'attestations_assurance_etablissements': 'Établissement'}
PROPRIETAIRE_DEMANDE = {'remboursements_detaxe': 'etablissement/avoirs', 'fins_exercice': 'societe/parametres-fiscaux'}
DEMANDEURS_EN_PLUS = {'ecritures_de_la_societe': ['etablissement/factures']}
SOURCE_EN_PLUS = {
    'attestations_assurance': (
        "version de référence : celle d'etablissement/factures (unicité (societe_id, uuid), analysee_le, ajoutee_par, "
        "ajoutee_par_nom), celle d'etablissement/tableau-de-bord ne disant que ce que lit l'« À faire » (valide_au)"),
    'ecritures_de_la_societe': (
        "critique A2 : tables d'écritures de la société, un seul livre-journal et un seul FEC par SIREN, écrites par "
        "GenererLesEcritures, jamais ecritures ni lignes_ecriture (cabinet/ecritures) ; nom définitif à la fiche de "
        "societe/ecritures"),
}
# Table demandée sans entrée d'origine dans une proposition : ses lignes vont avec ecritures_de_la_societe (A2).
DEMANDES_SANS_ENTREE = [
    ['lignes_ecriture_de_la_societe', 'Société', 'societe/ecritures', 'demandée', '',
     'etablissement/factures, societe/charges', 'comptabilite.md:26',
     "tâche 3 (critique A2) : lignes de chaque écriture de ecritures_de_la_societe (compte, compte auxiliaire, débit "
     "et crédit en centimes, chaque ligne d'un seul côté et non nulle, débit égal au crédit), écrites par "
     "GenererLesEcritures ; remplace lignes_ecriture (cabinet/ecritures) chez etablissement/factures ; nom définitif à "
     "la fiche de societe/ecritures"],
]
ORIGINE = "entrée d'origine (colonnes, raison) : travail/plan-socle/demandes-de-tables.json"

# B3 : etats_preuve_facture proposée par son propriétaire, l'entrée reprise de la demande du tableau de bord.
tdb_json = json.loads(lire(f'{R}/sortie/etablissement/tableau-de-bord.tables-proposees.json'))
epf = [e for e in tdb_json if e.get('table') == 'etats_preuve_facture']
if len(epf) != 1 or epf[0].get('partie_proprietaire') != 'etablissement/factures':
    sys.exit('etats_preuve_facture : entrée du tableau de bord introuvable ou d\'un autre propriétaire')
EPF = dict(epf[0])
EPF['raison'] = (
    "Proposée par son propriétaire (tâche 3, critique B3 : ni fiche ni proposition chez lui) ; entrée reprise de la "
    "demande d'etablissement/tableau-de-bord ; sa fiche « ### etats_preuve_facture » reste à écrire dans "
    "etablissement/factures (a-realigner.md). Chaque facture exonérée y garde son état de preuve, jamais sur la "
    "facture ; source de l'entrée « Preuves et visas à suivre » et de N7.5. Index partiel "
    "etats_preuve_facture_a_suivre_idx (etablissement_id, etat, echeance) WHERE etat IN ('a_fournir', 'incomplete'), "
    "demandé par etablissement/tableau-de-bord (essai F09, passe).")

retirees = {}
for pid in ('societe/charges', 'etablissement/factures', 'etablissement/tableau-de-bord'):
    chemin = f'{R}/sortie/{pid}.tables-proposees.json'
    brut = lire(chemin)
    liste = json.loads(brut)
    if pid == 'etablissement/factures' and not any(e.get('table') == 'etats_preuve_facture' for e in liste):
        liste.append(EPF)
    garde = []
    for e in liste:
        if e.get('colonne_seule') or e.get('partie_proprietaire') == pid:
            if e.get('table') == 'reprises_totaux_societe':
                if e['colonnes'].count(CLE_DOSSIERS) != 1:
                    sys.exit('reprises_totaux_societe : clé vers dossiers introuvable')
                e['colonnes'] = e['colonnes'].replace(CLE_DOSSIERS, CLE_DOSSIERS_NOUVELLE)
            garde.append(e)
        else:
            retirees.setdefault(e['table'], []).append({'demandeur': pid, 'entree': e})
    ECRITS[chemin] = json.dumps(garde, ensure_ascii=False, indent=1) + '\n'

lignes_t = [ENTETE_TABLES]
for t in sorted(retirees):
    es = retirees[t]
    prop = PROPRIETAIRE_DEMANDE.get(t, es[0]['entree']['partie_proprietaire'])
    niveaux = {x['entree']['niveau'] for x in es}
    niveau = NIVEAU_DEMANDE.get(t) or (niveaux.pop() if len(niveaux) == 1 else None)
    if not niveau:
        sys.exit(f'{t} : niveaux {niveaux} sans choix')
    demandeurs = ', '.join(sorted({x['demandeur'] for x in es} | set(DEMANDEURS_EN_PLUS.get(t, []))))
    regle = es[0]['entree']['regle']
    source = 'tâche 3 (critique B4) : demandée par ' + ', '.join(sorted({x['demandeur'] for x in es}))
    if t in DEMANDEURS_EN_PLUS:
        source += ' ; et par ' + ', '.join(DEMANDEURS_EN_PLUS[t])
    if t in PROPRIETAIRE_DEMANDE:
        source += f" ; proposée à {es[0]['entree']['partie_proprietaire']}, propriétaire réglé (a-realigner.md)"
    if t in NIVEAU_DEMANDE:
        source += ' ; niveau réglé (a-realigner.md)'
    if t in SOURCE_EN_PLUS:
        source += ' ; ' + SOURCE_EN_PLUS[t]
    source += ' ; ' + ORIGINE
    lignes_t.append('\t'.join([t, niveau, prop, 'demandée', '', demandeurs, regle, source]))
for x in DEMANDES_SANS_ENTREE:
    if x[0] in retirees:
        sys.exit(f'{x[0]} : déjà demandée par une proposition')
    lignes_t.append('\t'.join(x))
lignes_t = [lignes_t[0]] + sorted(lignes_t[1:])
ECRITS[f'{R}/donnees/tables-proposees.tsv'] = '\n'.join(lignes_t) + '\n'
ECRITS[f'{R}/travail/plan-socle/demandes-de-tables.json'] = json.dumps(retirees, ensure_ascii=False, indent=1) + '\n'

# ---------------------------------------------------------------- 4. deux cellules de texte (B3, B5)
REMPLACEMENTS = [
    (f'{R}/sortie/etablissement/factures.donnees.md',
     "  - `factures_client_idx (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC)` : factures "
     "d'une fiche client et onglet « Mission » d'un dossier, par sa fonction (`isolation-cabinets.md:40`) ;\n",
     "  - `factures_client_idx (etablissement_id, client_id, date_emission DESC NULLS FIRST, id DESC)` : factures "
     "d'une fiche client et onglet « Mission » d'un dossier, par sa fonction (`isolation-cabinets.md:40`) ;\n"
     "  - `factures_client_ouvertes_idx (etablissement_id, client_id) WHERE restant_du > 0 OR statut = 'brouillon'` : "
     "facture due ou brouillon d'une fiche dont l'anonymisation a été refusée, demandé par "
     "etablissement/tableau-de-bord (essai F15d) ;\n"),
    (f'{R}/sortie/etablissement/tableau-de-bord.donnees.md',
     "| `vitesse-et-tables-de-totaux.md:24` | unicité (etablissement_id, jour, territoire, taux, nature) |",
     "| `vitesse-et-tables-de-totaux.md:24` | unicité (etablissement_id, jour, territoire, taux_tva, nature, pays, "
     "type_oss, trimestre_corrige), `totaux_ventes_taux_jour_cle_unique`, NULLS NOT DISTINCT |"),
]
for chemin, avant, apres in REMPLACEMENTS:
    texte = ECRITS.get(chemin) or lire(chemin)
    if texte.count(avant) != 1:
        sys.exit(f'{chemin} : texte attendu trouvé {texte.count(avant)} fois')
    ECRITS[chemin] = texte.replace(avant, apres)

# ---------------------------------------------------------------- écriture
for chemin, contenu in ECRITS.items():
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    if os.path.exists(chemin) and lire(chemin) == contenu:
        continue
    with open(chemin, 'w', encoding='utf-8') as f:
        f.write(contenu)
    print('ÉCRIT\t' + os.path.relpath(chemin, R))
