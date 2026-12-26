"""Construit le découpage corrigé du groupe cabinet à partir de decoupage/cabinet.json.

Sortie : travail-correction-cabinet/cabinet.json (copiée ensuite dans decoupage/ après la porte).
"""
import copy
import csv
import glob
import json
import os
import sys
from collections import defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
R = '/home/user/piliqiediteur/.claude/rules/'
W = f'{P}/travail-correction-cabinet'

base = json.load(open(f'{W}/cabinet-avant.json', encoding='utf-8'))
d = copy.deepcopy(base)
L = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
E = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
LID = {l['id']: l for l in L}
ECH = {e['chemin']: e for e in E}


def P_(pid):
    for p in d['parties']:
        if p['id'] == pid:
            return p
    raise KeyError(pid)


def ids(fichier, a, b):
    out = [f'{fichier}:{n}' for n in range(a, b + 1) if f'{fichier}:{n}' in LID]
    return out


def ajouter_communs(pid, *communs):
    p = P_(pid)
    for c in communs:
        if c not in p['communs']:
            p['communs'].append(c)
    p['communs'].sort()


def retirer_commun(pid, c):
    p = P_(pid)
    if c in p['communs']:
        p['communs'].remove(c)


def bouton(libelle, sorte, comptes):
    return {'libelle': libelle, 'sorte': sorte, 'comptes': comptes}


# ---------------------------------------------------------------- réaffectations de départ
reg_r = {r['id']: r['partie'] for r in base['regles']}
reg_e = {e['chemin']: e['partie'] for e in base['ecrans']}

# ---------------------------------------------------------------- problème 3 : Portefeuille dans Dossiers
d['parties'] = [p for p in d['parties'] if p['id'] != 'cabinet/portefeuille']
for c, pid in list(reg_e.items()):
    if pid == 'cabinet/portefeuille':
        reg_e[c] = 'cabinet/dossiers'
dos = P_('cabinet/dossiers')
dos['boutons'] = [
    bouton('Dossiers', 'entrée de menu',
           "Tout compte du cabinet : le propriétaire voit tous les dossiers ; un membre, les dossiers qu'il ouvre par ses rôles"),
    bouton('Portefeuille', 'entrée de menu',
           "Tout compte du cabinet, propriétaire compris : les seuls dossiers où il tient lui-même un rôle, avec ce rôle"),
]
dos['description'] = (
    "Liste des dossiers du cabinet et de leurs états (non lié, en invitation, lié, lien terminé), avec ses filtres "
    "« Tous », « Liés », « Non liés », « Invitations envoyées » et « Liens terminés » ; les invitations et demandes de lien "
    "en attente, leur expiration et leur retrait par le propriétaire, et l'acceptation d'une demande de lien. "
    "« Portefeuille » ouvre la même liste, bornée aux dossiers où le compte tient lui-même un rôle, chacun avec ce rôle, sans autre chiffre.")
dos['paths'] = [
    'app/Filament/Cabinet/Pages/Dossiers*',
    'app/Filament/Cabinet/Pages/Portefeuille*',
    'app/Filament/Cabinet/Resources/Dossier*',
    'app/Domain/Cabinets/**/RetirerUneInvitation*',
    'app/Domain/Cabinets/**/LienCabinet*',
    'app/Domain/Cabinets/**/DemandeDeLien*',
    'app/Domain/Cabinets/Models/DossierCabinet.php',
    'app/Domain/Production/**/Portefeuille*',
    'app/Policies/DossierCabinetPolicy.php',
    'database/migrations/*_dossiers_cabinet_table.php',
    'database/migrations/*_liens_cabinet_table.php',
    'tests/Feature/Cabinets/Dossiers*',
    'tests/Feature/Cabinets/Portefeuille*',
    'tests/Browser/Cabinet/Dossiers*',
    'tests/Browser/Cabinet/Portefeuille*',
]
dos['lots'] = ['L48', 'L53', 'L69', 'L70']

# ---------------------------------------------------------------- problème 10 : filtre, pas sous-menu (fait ci-dessus)

# ---------------------------------------------------------------- nouveaux communs
NOUVEAUX = {}


def commun(cid, sujet, vient_de, paths, lignes):
    NOUVEAUX[cid] = {'id': cid, 'sujet': sujet, 'vient_de': vient_de, 'paths': paths, 'lignes': lignes}
    for i in lignes:
        reg_r[i] = cid


commun('commun/cabinets-et-liens',
       "Cabinets d'expertise comptable et leurs liens (cabinets.md:17-97, la ligne mère « Cabinets d'expertise comptable » et "
       "toutes ses sous-puces) : inscription, code 69.20Y et vérification à l'Ordre, établissement et honoraires du cabinet, "
       "comptes du cabinet, accès par le lien, espace du cabinet, clients, invitations et demandes de lien et leur expiration, "
       "rattachement, téléchargement accordé, ce que règle le propriétaire du client (huit cases, établissements, partages), "
       "fin du lien, expert-comptable déclaré et ses comptes, limite de 50 invitations, abonnement d'un cabinet. "
       "Lu par chaque partie du groupe cabinet et par les parties de la société qui tiennent le lien et l'expert-comptable déclaré.",
       ['cabinet/dossiers', 'cabinet/equipe', 'cabinet/verification-du-cabinet', 'cabinet/identite-du-cabinet'],
       ['app/Domain/Cabinets/**', 'app/Filament/Cabinet/**', 'app/Filament/Societe/**/CabinetComptable*',
        'app/Filament/Societe/**/LiaisonEtPartage*', 'app/Filament/Societe/**/InvitationCabinet*', 'app/Integrations/Ordre/**',
        'tests/Feature/Cabinets/**', 'tests/Browser/Cabinet/**'],
       ids('cabinets.md', 17, 97))

commun('commun/cabinet-hors-des-etablissements',
       "Le cabinet hors des établissements de son client (cabinet-hors-des-etablissements.md:15-44, la ligne mère et toutes ses "
       "sous-puces) : aucun compte d'un cabinet ni de l'expert-comptable déclaré n'ouvre le panneau d'un établissement ; huit cases, "
       "ni fiche, ni saisie, ni chiffres clés ; « Ventes et achats » du dossier (trois vues, ZIP, journaux, export, chemin d'une pièce, "
       "« À faire » du suivi, case fermée, bandeau) ; réponse aux questions ; partages du dossier ; production du cabinet et vue miroir ; "
       "renvois vers les échanges, la comptabilité des dossiers, les autres missions et la « Tenue dans PILIQI ». "
       "Fichier à part de commun/isolation-cabinets, qui dépasserait 40 000 caractères avec ces lignes.",
       ['cabinet/ventes-et-achats'],
       ['app/Domain/Cabinets/**', 'app/Domain/Production/**', 'app/Filament/Cabinet/**', 'app/Filament/Societe/**/MonCabinet/**',
        'tests/Feature/Cabinets/**', 'tests/Feature/Production/**', 'tests/Browser/Cabinet/**'],
       ids('cabinet-hors-des-etablissements.md', 15, 44))

commun('commun/a-faire',
       "Vendeurs, tableau de bord et « À faire » de chaque espace (tableau-de-bord.md:13-66, la ligne mère « Vendeurs » et toutes ses "
       "sous-puces) : factures et relevé de caisse d'un vendeur, « À faire » et « À surveiller » de l'établissement, chiffres et "
       "raccourcis du tableau de bord, entrées de l'« À faire » de la société (achats, médiateur, TVA, comptabilité), de la production "
       "du cabinet et des autres missions (DSN, vie sociale), des données personnelles, du paiement en ligne, de l'abonnement, "
       "de l'éditeur et de la facture électronique, avoirs non utilisés.",
       [],
       ['app/Domain/TableauDeBord/**', 'app/Filament/App/**/TableauDeBord*', 'app/Filament/Societe/**/TableauDeBord*',
        'app/Filament/Cabinet/Pages/Accueil*', 'tests/**/AFaire*', 'tests/**/TableauDeBord*'],
       ids('tableau-de-bord.md', 13, 66))

commun('commun/paie-du-dossier',
       "Paie d'un dossier (missions-du-cabinet.md:19-26, la ligne mère « Paie » et toutes ses sous-puces) : pièces de paie de chaque "
       "mois et de chaque établissement employeur, qui dépose, écriture de paie au brouillard, variables par un échange « Paie », "
       "lecture côté société, conservation, jamais le numéro de sécurité sociale. Lu par l'onglet « Paie et DSN » du dossier et par "
       "« Rémunérations » de la société.",
       [],
       ['app/Domain/Paie/**', 'app/Filament/Cabinet/**/Dossier/PaieEtDsn*', 'app/Filament/Societe/**/Remunerations*',
        'tests/Feature/Paie/**', 'tests/**/Remunerations*'],
       ids('missions-du-cabinet.md', 19, 26))

commun('commun/juridique-du-dossier',
       "Approbation des comptes et décisions des associés (missions-du-cabinet.md:32-36, la ligne mère et toutes ses sous-puces) : "
       "délai, associés et titres tenus sur la société, ni registre légal ni signature dans PILIQI, délai passé, formalités notées. "
       "Lu par « Juridique » du cabinet et par « Associés et dividendes » de la société.",
       [],
       ['app/Domain/Juridique/**', 'app/Filament/Cabinet/Pages/Juridique*', 'app/Filament/Cabinet/**/Dossier/Juridique*',
        'app/Filament/Societe/**/AssociesEtDividendes*', 'tests/Feature/Juridique/**', 'tests/**/AssociesEtDividendes*'],
       ids('missions-du-cabinet.md', 32, 36))

commun('commun/facture-electronique',
       "Facture électronique par SUPER PDP (facture-electronique.md:14-123, la ligne mère et toutes ses sous-puces) : obligation "
       "d'émettre et de recevoir, connexion et accord formel, adresses de l'annuaire, réception par le cabinet pour ses dossiers non "
       "liés, attribution d'une facture reçue, émission, statuts, e-reporting. Lu par « Facture électronique » de la société, par les "
       "parties de l'établissement qui émettent, reçoivent ou déclarent (factures d'achat, e-reporting) et par « Pièces » du dossier.",
       [],
       ['app/Integrations/Pdp/**', 'app/Domain/Facturation/**/FactureElectronique*', 'app/Domain/Facturation/**/EReporting*',
        'app/Filament/Societe/**/FactureElectronique*', 'app/Filament/App/**/EReporting*', 'app/Filament/Cabinet/**/Dossier/Pieces*',
        'tests/**/FactureElectronique*', 'tests/**/EReporting*'],
       ids('facture-electronique.md', 14, 123))

commun('commun/cloture-et-comptes-annuels',
       "Comptes annuels, liasse fiscale, bilan d'ouverture, clôture et à-nouveaux, travaux d'inventaire "
       "(comptabilite-cloture-banque-et-tresorerie.md:12-32, cinq lignes mères et leurs sous-puces). La comptabilité d'un dossier "
       "suit le même code et les mêmes règles que celle de la société (production-comptable-du-cabinet.md:17) : lu par « Clôture de "
       "l'exercice » et « Tenue de l'exercice » de la société, et par « Contrôles », « Bilan d'ouverture » et « Conseil et IS » du "
       "dossier. Vient de societe/cloture-de-l-exercice et societe/tenue-de-l-exercice, déplacées ligne par ligne (aucune ancienne "
       "partie de la société n'est coupée).",
       [],
       ['app/Domain/Comptabilite/**/Cloture*', 'app/Domain/Comptabilite/**/ComptesAnnuels*', 'app/Domain/Comptabilite/**/Liasse*',
        'app/Domain/Comptabilite/**/BilanDOuverture*', 'app/Domain/Comptabilite/**/TravauxDInventaire*',
        'app/Domain/Production/**/Cloture*', 'app/Domain/Production/**/BilanDOuverture*', 'app/Domain/Production/**/Liasse*',
        'app/Filament/Societe/**/ClotureDeLExercice*', 'app/Filament/Societe/**/TenueDeLExercice*',
        'app/Filament/Cabinet/**/Dossier/Controles*', 'app/Filament/Cabinet/**/Dossier/BilanDOuverture*',
        'tests/**/Cloture*', 'tests/**/BilanDOuverture*', 'tests/**/ComptesAnnuels*'],
       ids('comptabilite-cloture-banque-et-tresorerie.md', 12, 32))

commun('commun/banque-et-rapprochement',
       "Banque, rapprochement, compte d'attente et lettrage (comptabilite-cloture-banque-et-tresorerie.md:34-46, la ligne mère "
       "« Banque » et toutes ses sous-puces). Lu par « Banque » de la société et par les onglets « Banque » et « Recettes et "
       "dépenses » du dossier. Vient de societe/banque, déplacée ligne par ligne.",
       [],
       ['app/Domain/Comptabilite/**/Banque*', 'app/Domain/Comptabilite/**/Rapprochement*', 'app/Domain/Comptabilite/**/Lettrage*',
        'app/Domain/Production/**/Banque*', 'app/Domain/Production/**/Rapprochement*', 'app/Filament/Societe/**/Banque*',
        'app/Filament/Cabinet/**/Dossier/Banque*', 'tests/**/Banque*', 'tests/**/Rapprochement*'],
       ids('comptabilite-cloture-banque-et-tresorerie.md', 34, 46))

commun('commun/controles-comptables',
       "Contrôles de la comptabilité (comptabilite-cloture-banque-et-tresorerie.md:47) : les contrôles de la société sont ceux du "
       "dossier d'un cabinet, calculés par le même code. Lu par « Contrôles » de la société, par l'onglet « Contrôles » du dossier et "
       "par les parties qui nomment commun/methodes-du-cabinet (methodes-du-cabinet.md:35 y renvoie). Vient de societe/controles.",
       [],
       ['app/Domain/Comptabilite/**/Controle*', 'app/Domain/Production/**/Revision*', 'app/Filament/Societe/**/Controles*',
        'app/Filament/Cabinet/**/Dossier/Controles*', 'tests/**/Controles*'],
       ids('comptabilite-cloture-banque-et-tresorerie.md', 47, 47))

commun('commun/plan-de-comptes-et-editions',
       "Plan de comptes de la société, subdivisions et désignations, grand livre et balance "
       "(comptabilite-cloture-banque-et-tresorerie.md:55-61, la ligne mère et toutes ses sous-puces). Lu par « Grand livre » et "
       "« Balance » de la société, et par les onglets « Comptes » et « Écritures » du dossier et « Méthodes du cabinet » (plan "
       "standard). Vient de societe/grand-livre-et-balance.",
       [],
       ['app/Domain/Comptabilite/**/PlanDeComptes*', 'app/Domain/Comptabilite/**/GrandLivre*', 'app/Domain/Comptabilite/**/Balance*',
        'app/Domain/Production/**/PlanStandard*', 'app/Domain/Production/**/Edition*', 'app/Filament/Societe/**/GrandLivre*',
        'app/Filament/Societe/**/Balance*', 'app/Filament/Cabinet/**/Dossier/Comptes*', 'tests/**/GrandLivre*', 'tests/**/Balance*'],
       ids('comptabilite-cloture-banque-et-tresorerie.md', 55, 61))

commun('commun/fichier-des-ecritures',
       "FEC de la société et extraction « Écritures de l'exercice » (comptabilite.md:14 et 71-76) : qui le produit et le télécharge, "
       "dix-huit champs, numéros, contrôles avant remise, description jointe. Lu par « Fichier des écritures » de la société et par "
       "l'onglet « Écritures » du dossier (FEC d'un dossier, production-comptable-du-cabinet.md:25-26). Vient de "
       "societe/fichier-des-ecritures.",
       [],
       ['app/Domain/Comptabilite/**/Fec*', 'app/Domain/Production/**/Fec*', 'app/Filament/Societe/**/FichierDesEcritures*',
        'app/Filament/Cabinet/**/Dossier/Ecritures*', 'tests/**/Fec*', 'tests/**/FichierDesEcritures*'],
       ids('comptabilite.md', 14, 14) + ids('comptabilite.md', 71, 76))

# lignes rendues à des communs existants
for i in ids('emails-audit-fichiers.md', 34, 34) + ids('emails-audit-fichiers.md', 38, 53):
    reg_r[i] = 'commun/emails-audit-et-fichiers'

# ---------------------------------------------------------------- communs existants du groupe : sujets à jour
for c in d['communs_proposes']:
    if c['id'] == 'commun/dossiers-du-cabinet':
        c['sujet'] = ("Dossiers du cabinet : création par SIREN, états d'un dossier, établissement de facturation, lettre de mission "
                      "d'un dossier, uuid, fin du lien, sous-traitance, conservation (equipe-du-cabinet.md:59 et toutes ses sous-puces). "
                      "La production du cabinet et la vue miroir (cabinet-hors-des-etablissements.md:39-40) sont dans "
                      "commun/cabinet-hors-des-etablissements.")
    if c['id'] == 'commun/comptabilite-du-dossier':
        c['sujet'] = ("Comptabilité d'un dossier du cabinet : tenue, même code que la société, plan standard, mois figés, compte "
                      "auxiliaire, conservation, « Tenue par mon cabinet », FEC d'un dossier et livrables de fin d'exercice "
                      "(production-comptable-du-cabinet.md:15-26 et 35-39). Le renvoi de cabinet-hors-des-etablissements.md:42 est "
                      "dans commun/cabinet-hors-des-etablissements.")

# ---------------------------------------------------------------- problème 4 : écrans de l'accueil mal rangés
ACC_VERS = {
    'en-cours/images-module-18/N18.2-revue-annuelle-vigilance-dossier.html': 'cabinet/identification-du-client',
    'en-cours/images-module-18/N18.2-revue-annuelle-vigilance-dossier-apres.html': 'cabinet/identification-du-client',
    'en-cours/images-module-26/N26.1-revue-annuelle-vigilance-dossier-cabinet.html': 'cabinet/identification-du-client',
    'en-cours/images-module-26b/N26.22-revue-annuelle-vigilance-dossier.html': 'cabinet/identification-du-client',
    'en-cours/images-module-26b/N26.22-revue-annuelle-vigilance-dossier-apres.html': 'cabinet/identification-du-client',
    'en-cours/images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont.html': 'cabinet/identification-du-client',
    'en-cours/images-module-13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres.html': 'cabinet/identification-du-client',
    'en-cours/images-module-26b/N26.22-noter-date-fin-relation-avec-client.html': 'cabinet/identification-du-client',
    'en-cours/images-module-26b/N26.22-noter-date-fin-relation-avec-client-apres.html': 'cabinet/identification-du-client',
    'en-cours/images-module-24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple.html': 'societe/abonnement',
    'en-cours/images-module-25/N25.20-opposition-cabinet.html': 'societe/journal-d-audit',
    'en-cours/images-module-25/N25.20-opposition-opposee-vue-proprietaire-cabinet-clai.html': 'societe/journal-d-audit',
}
reg_e.update(ACC_VERS)

# ---------------------------------------------------------------- problème 6 : écrans du miroir avec un onglet actif
MIROIR = {
    'en-cours/images-module-15/F15.7-098-administrateur.html': 'cabinet/synthese',
    'en-cours/images-module-17/F17.22-F15.7-098-administrateur.html': 'cabinet/synthese',
    'en-cours/images-module-18/F18.9-F17.22-F15.7-098-administrateur.html': 'cabinet/synthese',
    'en-cours/images-module-22/F21b.2-F15.7-098-administrateur-bande.html': 'cabinet/synthese',
    'en-cours/images-module-15/N15.7-dossier-vu-cabinet-vu-fontaine-administrateur.html': 'cabinet/synthese',
    'en-cours/images-module-15/F15.7-098-echanges-lecture-seule.html': 'cabinet/echanges',
    'en-cours/images-module-22/F21b.2-F15.7-098-echanges-lecture-seule-bande.html': 'cabinet/echanges',
    'en-cours/images-module-17/N17.17-revision-vue-par-la-societe.html': 'cabinet/controles',
    'en-cours/images-module-17/N17.17-revision-vue-par-la-societe-aucune-revision.html': 'cabinet/controles',
    'en-cours/images-module-17/N17.17-revision-vue-par-la-societe-visee-niveau-3.html': 'cabinet/controles',
    'en-cours/images-module-22/N21b.2-onglet-controles-dossier-vu-cabinet-lecture-seul.html': 'cabinet/controles',
}
reg_e.update(MIROIR)

# ---------------------------------------------------------------- problème 9 : dossier du Dr K. après l'acceptation
reg_e['en-cours/images-module-13/N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien.html'] = 'cabinet/fiche'

# ---------------------------------------------------------------- problème 11 : production du FEC
for c in ['en-cours/images-module-17/F17.12-N13.4-comptabilite-double-authentification.html',
          'en-cours/images-module-13/N13.4-comptabilite-double-authentification.html',
          'en-cours/images-module-17/N17.12-fec-produit-dossier-telechargement-etat-fec-prod.html']:
    reg_e[c] = 'societe/fichier-des-ecritures'

# ---------------------------------------------------------------- problème 12 : stock et livre de police
for c in ['en-cours/images-module-19/E19.13-etat-du-stock-cabinet.html',
          'en-cours/images-module-14/N14.2-etat-du-stock-cabinet.html',
          'en-cours/images-module-19/N19.1-comptages-et-casses-cabinet.html',
          'en-cours/images-module-19/N19.1-fiche-comptage-ou-casse-validee-lue-lecture-seul.html',
          'en-cours/images-module-21/F21.1-198-livre-de-police-completer-la-piece-d-identite.html',
          'en-cours/images-module-21/F21.1-202-livre-de-police-completer-la-piece-d-identite.html',
          'en-cours/images-module-21/F21.1-206-livre-de-police-completer-la-piece-d-identite.html',
          'en-cours/images-module-14/R14.3-stock-et-occasions-retire.html']:
    reg_e[c] = 'societe/stock-et-occasions'

# contrôle : chaque chemin cité existe
for c in list(ACC_VERS) + list(MIROIR):
    assert c in ECH, c

# ---------------------------------------------------------------- boutons, descriptions, communs, chemins, lots
TOUS = [p['id'] for p in d['parties']]
for pid in TOUS:
    ajouter_communs(pid, 'commun/cabinets-et-liens', 'commun/cabinet-hors-des-etablissements')

# commun/ecritures-comptables et communs de la comptabilité
for pid in ['cabinet/ecritures', 'cabinet/comptes', 'cabinet/banque', 'cabinet/controles', 'cabinet/bilan-d-ouverture',
            'cabinet/pieces', 'cabinet/paie-et-dsn', 'cabinet/conseil-et-is', 'cabinet/declaration',
            'cabinet/recettes-et-depenses', 'cabinet/synthese', 'cabinet/methodes-du-cabinet']:
    ajouter_communs(pid, 'commun/ecritures-comptables')
for pid in ['cabinet/controles', 'cabinet/bilan-d-ouverture', 'cabinet/conseil-et-is']:
    ajouter_communs(pid, 'commun/cloture-et-comptes-annuels')
for pid in ['cabinet/banque', 'cabinet/recettes-et-depenses']:
    ajouter_communs(pid, 'commun/banque-et-rapprochement')
for pid in ['cabinet/controles', 'cabinet/methodes-du-cabinet']:
    ajouter_communs(pid, 'commun/controles-comptables')
for pid in ['cabinet/comptes', 'cabinet/ecritures', 'cabinet/methodes-du-cabinet']:
    ajouter_communs(pid, 'commun/plan-de-comptes-et-editions')
ajouter_communs('cabinet/ecritures', 'commun/fichier-des-ecritures', 'commun/comptabilite-du-dossier', 'commun/cloture-et-comptes-annuels')
ajouter_communs('cabinet/comptes', 'commun/banque-et-rapprochement')
ajouter_communs('cabinet/synthese', 'commun/a-faire')
ajouter_communs('cabinet/echanges', 'commun/a-faire')
for pid in ['cabinet/accueil', 'cabinet/echeancier', 'cabinet/paie-et-dsn', 'cabinet/juridique', 'cabinet/mission', 'cabinet/mon-temps']:
    ajouter_communs(pid, 'commun/a-faire')
ajouter_communs('cabinet/paie-et-dsn', 'commun/paie-du-dossier')
ajouter_communs('cabinet/juridique', 'commun/juridique-du-dossier')
ajouter_communs('cabinet/pieces', 'commun/facture-electronique')
for pid in ['cabinet/journal-d-audit', 'cabinet/pieces']:
    ajouter_communs(pid, 'commun/emails-audit-et-fichiers')

# boutons de l'espace de la société et du menu du compte (problème 5), onglets du miroir (problème 6)
MC = "Propriétaire de la société cliente liée ; administrateur de tous les établissements en lecture seule"
MIR = ("Propriétaire et administrateur de tous les établissements de la société cliente liée, en lecture seule ; "
       "l'onglet n'apparaît que si le dossier l'a")
EXP = "Expert-comptable déclaré de la société, selon sa déclaration et ses partages"

acc = P_('cabinet/accueil')
acc['boutons'].append(bouton('Espace du cabinet (menu du compte)', 'entrée de menu',
                             "Tout compte du cabinet, depuis le panneau de l'établissement du cabinet ou l'espace de sa société"))
acc['description'] = ("Accueil de l'espace du cabinet : « À faire » de la production et des autres missions, files de chaque rôle, "
                      "bloc « Votre société » du propriétaire, menu du cabinet ; on y arrive aussi par « Espace du cabinet » du menu "
                      "du compte. La revue de la vigilance et la date de fin de relation qu'il ouvre sont à "
                      "cabinet/identification-du-client, le moyen de paiement à societe/abonnement, l'opposition à "
                      "societe/journal-d-audit.")

ech = P_('cabinet/echanges')
ech['boutons'] += [
    bouton('Messages (sous-menu « Mon cabinet », espace de la société)', 'sous-menu', MC),
    bouton('Documents (sous-menu « Mon cabinet », espace de la société)', 'sous-menu', MC),
    bouton('« À faire » de « Mon cabinet » et « Mon expert-comptable » (espace de la société)', 'page hors menu',
           "Propriétaire de la société et comptes de la société à qui s'adressent les demandes et questions du dossier"),
    bouton('Échanges (menu de l’expert-comptable déclaré)', 'entrée de menu', EXP + " ; les échanges « Paie » sous le partage « paie »"),
    bouton('Justificatifs (menu de l’expert-comptable déclaré)', 'entrée de menu', EXP + ", en lecture, par mois"),
    bouton('Échanges (onglet du miroir, espace de la société)', 'onglet du dossier', MIR),
]
ech['description'] = ("Échanges entre le cabinet et son client : fils de messages, demandes de documents, questions du dossier, dépôts "
                      "et leur retrait, échanges « Paie », avis et relances. Vue du cabinet (« Messagerie » et onglet « Échanges ») "
                      "et vue de la société (« Messages » et « Documents » de « Mon cabinet », « Mon expert-comptable », « Échanges » "
                      "et « Justificatifs » de l'expert-comptable déclaré, onglet « Échanges » du miroir en lecture seule).")

paie = P_('cabinet/paie-et-dsn')
paie['boutons'] += [
    bouton('Paie (sous-menu « Mon cabinet », espace de la société)', 'sous-menu',
           "Propriétaire de la société cliente liée, qui seul y écrit ; administrateur de tous les établissements qui a l'autorisation « Paie », en lecture"),
    bouton('Paie et DSN (onglet du miroir, espace de la société)', 'onglet du dossier',
           "Propriétaire de la société cliente liée ; administrateur de tous les établissements qui a l'autorisation « Paie » ; en lecture seule"),
]
paie['description'] = ("Paie et DSN du dossier : journaux de paie déposés, écriture de paie, DSN à déposer et dépôts notés. "
                       "La société lit et dépose les mêmes données dans « Paie » de « Mon cabinet » et l'onglet du miroir, en lecture "
                       "seule hors du dépôt.")

jur = P_('cabinet/juridique')
jur['boutons'] += [
    bouton('Juridique (sous-menu « Mon cabinet », espace de la société)', 'sous-menu', MC),
    bouton('Juridique (onglet du miroir, espace de la société)', 'onglet du dossier', MIR),
]
jur['description'] = ("Juridique des sociétés : approbation des comptes, décisions des associés, dépôt au greffe noté, portefeuille "
                      "juridique du cabinet et onglet « Juridique » du dossier ; la société lit les mêmes données dans « Juridique » "
                      "de « Mon cabinet » et l'onglet du miroir.")

mis = P_('cabinet/mission')
mis['boutons'].append(bouton('Mission et honoraires (sous-menu « Mon cabinet », espace de la société)', 'sous-menu',
                             MC + " ; la signature de la lettre par le propriétaire seul, aussi depuis l'« À faire »"))
mis['description'] = ("Mission du dossier : lettre de mission et ses versions, signature, dépôt hors de PILIQI, missions qui ouvrent "
                      "les onglets, temps passé et budget, attestation particulière remise comme un livrable. La société lit la "
                      "lettre, la signe et voit ses factures d'honoraires dans « Mission et honoraires » de « Mon cabinet ».")
mis['lots'] = ['L47', 'L69', 'L75']

ecr = P_('cabinet/echeancier')
ecr['boutons'].append(bouton('Déclarations (sous-menu « Mon cabinet », espace de la société)', 'sous-menu', MC))
ecr['description'] = ("Échéances fiscales et juridiques de chaque dossier, déclarations complémentaires détectées, leurs états "
                      "(à faire, faite, sans objet) et leur passage dans l'« À faire » ; la société lit les échéances et dépôts de "
                      "son dossier dans « Déclarations » de « Mon cabinet ».")
ecr['lots'] = ['L60', 'L66', 'L69', 'L77']

vea = P_('cabinet/ventes-et-achats')
vea['boutons'].append(bouton('Ventes et achats (menu de l’expert-comptable déclaré)', 'entrée de menu',
                             EXP + ", selon les huit cases"))
vea['description'] = ("Ventes et achats du client lié, en lecture : journaux, mois par mois, suivi des pièces, pièce ouverte, "
                      "questions au client et export CSV, selon les huit cases ; même écran pour l'expert-comptable déclaré dans "
                      "l'espace de la société. L'état du stock, les comptages et les casses qu'il ouvre sont à societe/stock-et-occasions.")

pie = P_('cabinet/pieces')
pie['boutons'] += [
    bouton('Pièces (menu de l’expert-comptable déclaré)', 'entrée de menu', EXP + ", quand il tient la comptabilité de la société"),
    bouton('Pièces (onglet du miroir, espace de la société)', 'onglet du dossier', MIR),
]
pie['description'] = ("Pièces du dossier : collecte, propositions d'écriture de la « Tenue par mon cabinet », factures reçues d'autres "
                      "plateformes pour un dossier non lié ; même page pour l'expert-comptable déclaré qui tient la comptabilité, "
                      "et onglet « Pièces » du miroir en lecture seule.")

ff = P_('cabinet/foyer-fiscal')
ff['boutons'] = [
    bouton('Foyer fiscal', 'page hors menu', 'Équipe du dossier du foyer fiscal et propriétaire du cabinet'),
    bouton('Fiche (onglet du foyer fiscal)', 'onglet du dossier', 'Équipe du dossier du foyer fiscal'),
    bouton('Pièces (onglet du foyer fiscal)', 'onglet du dossier', 'Équipe du dossier du foyer fiscal'),
    bouton('Notes (onglet du foyer fiscal)', 'onglet du dossier', 'Équipe du dossier du foyer fiscal'),
    bouton('Échéances (onglet du foyer fiscal)', 'onglet du dossier', 'Équipe du dossier du foyer fiscal'),
    bouton('Équipe (onglet du foyer fiscal)', 'onglet du dossier', 'Propriétaire du cabinet'),
    bouton('Ma déclaration de revenus (espace de la société)', 'entrée de menu',
           'Le seul dirigeant concerné, dans l’espace de sa société'),
]
ff['description'] = ("Dossier du foyer fiscal d'un dirigeant, tenu à part des dossiers par SIREN : pièces, notes et échéances, sans "
                     "rien lire de la société ; le dirigeant concerné le lit dans « Ma déclaration de revenus » de l'espace de sa "
                     "société. Ses onglets sont des sous-onglets de son écran.")
ff['paths'] = ['app/Domain/Conseil/**/FoyerFiscal*', 'app/Filament/Cabinet/**/FoyerFiscal*',
               'app/Filament/Societe/**/MaDeclarationDeRevenus*', 'tests/Feature/Conseil/FoyerFiscal*',
               'tests/Browser/Cabinet/FoyerFiscal*', 'tests/Browser/Societe/MaDeclarationDeRevenus*']

syn = P_('cabinet/synthese')
syn['boutons'].append(bouton('Synthèse (onglet du miroir, espace de la société)', 'onglet du dossier', MIR))
syn['description'] = ("Synthèse du dossier : tuiles, graphique, « À faire » de la comptabilité et états du dossier selon sa tenue et "
                      "son lien ; la société la lit en lecture seule, onglet « Synthèse » du miroir, où « Le dossier vu par le "
                      "cabinet » s'ouvre.")
syn['lots'] = ['L53', 'L63', 'L84']

fic = P_('cabinet/fiche')
fic['boutons'].append(bouton('Fiche (onglet du miroir, espace de la société)', 'onglet du dossier', MIR))
fic['description'] = ("Fiche du dossier : identité, fiscalité, mission et équipe, lien avec le client, huit cases et cinq partages, "
                      "dossier permanent, établissement de facturation et fin du lien ; la page du dossier qui vient d'être lié, "
                      "équipe proposée puis validée ; onglet « Fiche » du miroir en lecture seule.")

ban = P_('cabinet/banque')
ban['boutons'].append(bouton('Banque (onglet du miroir, espace de la société)', 'onglet du dossier', MIR))
ban['description'] = ("Banque du dossier : relevés, opérations à affecter, règles d'affectation du dossier et rapprochement ; onglet "
                      "« Banque » du miroir en lecture seule.")

ecrit = P_('cabinet/ecritures')
ecrit['boutons'].append(bouton('Écritures (onglet du miroir, espace de la société)', 'onglet du dossier', MIR))
ecrit['description'] = ("Écritures du dossier : brouillards, saisie, écriture depuis un modèle, écriture de paie, mois figés, travaux "
                        "d'inventaire, extournes, éditions et FEC du dossier ; onglet « Écritures » du miroir en lecture seule. Le "
                        "code des écritures est celui de la société (commun/ecritures-comptables).")
ecrit['paths'] = ['app/Filament/Cabinet/**/Dossier/Ecritures*', 'app/Domain/Production/**/Ecriture*',
                  'app/Domain/Production/**/Fec*', 'tests/Feature/Production/Ecriture*', 'tests/Feature/Production/Fec*',
                  'tests/Browser/Cabinet/Ecritures*']
ecrit['lots'] = ['L53', 'L55', 'L59', 'L62', 'L65']

cpt = P_('cabinet/comptes')
cpt['boutons'].append(bouton('Comptes (onglet du miroir, espace de la société)', 'onglet du dossier', MIR))
cpt['description'] = ("Comptes du dossier tenu par le cabinet : grand livre, balance, clients et fournisseurs, lettrage, balance âgée "
                      "et éditions ; onglet « Comptes » du miroir en lecture seule.")
cpt['paths'] = ['app/Filament/Cabinet/**/Dossier/Comptes*', 'app/Domain/Production/**/Edition*',
                'app/Domain/Production/**/BalanceAgee*', 'app/Domain/Production/**/Tiers*', 'tests/Feature/Production/Comptes*',
                'tests/Browser/Cabinet/Comptes*']

ctl = P_('cabinet/controles')
ctl['boutons'].append(bouton('Contrôles (onglet du miroir, espace de la société)', 'onglet du dossier',
                             MIR + " ; de la révision, les feuilles et leurs visas"))
ctl['description'] = ("Contrôles et révision du dossier : seuil de signification, feuilles maîtresses, visas, et étapes de la clôture "
                      "de l'exercice ; la révision vue par la société, onglet « Contrôles » du miroir en lecture seule.")

dec = P_('cabinet/declaration')
dec['titre'] = 'Déclaration 2035'
dec['boutons'] = [bouton('Déclaration 2035 (onglet du dossier en BNC)', 'onglet du dossier',
                         'Équipe d’un dossier au régime de la déclaration contrôlée')]

cis = P_('cabinet/conseil-et-is')
cis['paths'] = ['app/Filament/Cabinet/**/Dossier/ConseilEtIs*', 'app/Domain/Conseil/**/EstimationIs*',
                'app/Domain/Conseil/**/NoteDeConseil*', 'app/Domain/Conseil/**/Plaquette*', 'app/Domain/Production/**/Liasse*',
                'app/Domain/Production/**/Livrable*', 'tests/Feature/Conseil/EstimationIs*', 'tests/Feature/Conseil/NoteDeConseil*',
                'tests/Feature/Conseil/Plaquette*', 'tests/Browser/Cabinet/ConseilEtIs*']
cis['lots'] = ['L66', 'L67', 'L68', 'L73', 'L75', 'L77']

inv = P_('cabinet/inviter-le-client')
inv['paths'] = [x for x in inv['paths'] if 'Http/Controllers' not in x]
inv['description'] = ("Étape 5 de la mise en place : invitation du client sur PILIQI par son SIREN et une adresse e-mail, "
                      "établissements et activités choisis, ou demande de rattachement d'une société déjà inscrite, dans la limite "
                      "de 50 par 24 heures. La page d'acceptation /invitation-cabinet/{jeton} est à societe/cabinet-comptable.")

meq = P_('cabinet/membres-et-equipes')
meq['boutons'].append(bouton('Composer l’équipe (accueil et page d’un dossier sans équipe)', 'page hors menu',
                             'Propriétaire du cabinet seul'))
meq['description'] = ("Membres du cabinet, leurs comptes, qualités et leur vérification, responsable du dispositif anti-blanchiment, "
                      "équipes de chaque dossier, suspension, retrait et réintégration. « Composer l’équipe », depuis l’accueil ou la "
                      "page d’un dossier, ouvre l’équipe du dossier ; « Valider cette équipe » l’enregistre et mène à la fiche du "
                      "dossier (cabinet/fiche).")

ech_m = P_('cabinet/echanges')
ech_m['paths'] = ['app/Domain/Cabinets/**/Echange*', 'app/Domain/Cabinets/**/Message*', 'app/Domain/Cabinets/**/DemandeDeDocument*',
                  'app/Domain/Cabinets/**/QuestionDuDossier*', 'app/Domain/Cabinets/**/Depot*',
                  'app/Filament/Cabinet/Pages/Messagerie*', 'app/Filament/Cabinet/**/Dossier/Echanges*',
                  'app/Filament/Societe/**/MonCabinet/Messages*', 'app/Filament/Societe/**/MonCabinet/Documents*',
                  'tests/Feature/Cabinets/Echange*', 'tests/Browser/Cabinet/Messagerie*', 'tests/Browser/Cabinet/Echanges*']

jda = P_('cabinet/journal-d-audit')
jda['paths'] = ['app/Filament/Cabinet/Pages/JournalDAudit*', 'tests/Feature/Cabinets/JournalDAudit*',
                'tests/Browser/Cabinet/JournalDAudit*']
jda['description'] = ("Journal d'audit du cabinet entier, actes de l'éditeur et événements de liaison compris, lu par le "
                      "propriétaire ; le mécanisme du journal (ajout seul, chaînage) est celui de la société "
                      "(commun/emails-audit-et-fichiers).")

# ---------------------------------------------------------------- vient_de : les anciennes parties ajoutées au commun deviennent coupées
# (verification-du-cabinet et identite-du-cabinet : chaque écran et chaque ligne listés plus bas)

# ---------------------------------------------------------------- parties d'autres espaces
pae = d['parties_d_autres_espaces']
for x in pae:
    if x['partie'] == 'societe/charges':
        x['bouton'] = "Charges (onglet du dossier, espace du cabinet ; et onglet « Charges » du miroir, espace de la société)"
        x['raison'] += " L'onglet « Charges » du miroir de la société montre la même page en lecture seule."
    if x['partie'] == 'societe/tva':
        x['bouton'] = "TVA (onglet du dossier, espace du cabinet ; et onglet « TVA » du miroir, espace de la société)"
        x['raison'] += " L'onglet « TVA » du miroir de la société montre la même page en lecture seule."
    if x['partie'] == 'societe/ecritures':
        x['raison'] = x['raison'].replace(
            "Ses 13 écrans du cabinet (sous-onglet « Écritures » actif, et les états lien insuffisant, lien terminé, double authentification, exercice clos) vont à societe/ecritures, qui décrit la vue du cabinet et ses droits.",
            "Ses NB_ECR écrans du cabinet au sous-onglet « Écritures » (et les états lien insuffisant, lien terminé, exercice clos) vont à societe/ecritures ; les trois qui produisent le FEC (F17.12-N13.4 et N13.4 double authentification, N17.12 extraction produite) vont à societe/fichier-des-ecritures.")
pae.append({'bouton': "Fichier des écritures (sous-onglet de « Comptabilité » du dossier en « Tenue dans PILIQI », espace du cabinet)",
            'partie': 'societe/fichier-des-ecritures',
            'raison': "Produire le FEC de la société depuis le dossier (double authentification, extraction produite) : même page "
                      "que « Fichier des écritures » de la société ; ses trois écrans du cabinet y sont réaffectés."})
pae.append({'bouton': "Changer le moyen de paiement (« À faire » de l'accueil du cabinet)",
            'partie': 'societe/abonnement',
            'raison': "La fenêtre N24.2-fenetre-changer-moyen-paiement-cabinet-exemple écrit le moyen de paiement de l'abonnement "
                      "de la société du cabinet."})
pae.append({'bouton': "Opposition (« À faire » de l'accueil du cabinet)",
            'partie': 'societe/journal-d-audit',
            'raison': "Les écrans N25.20 de l'opposition vue par le propriétaire du cabinet sont la même page que ceux de la "
                      "société (annotation : « la même page pour le cabinet »)."})
pae.append({'bouton': "État du stock à une date, comptages et casses (depuis « Ventes et achats » du dossier)",
            'partie': 'societe/stock-et-occasions',
            'raison': "Écrans E19.13, N14.2 et N19.1 du cabinet : le stock de la société lu en lecture ; avec eux, les écrans de "
                      "l'onglet « Stock et occasions » retiré du dossier (R14.3, annotation qui ne se code pas, et F21.1-198, 202, 206)."})

# ---------------------------------------------------------------- remarques
d['remarques'] = [
    "Une partie par bouton : chaque entrée du menu de l'espace du cabinet et chaque onglet du dossier ; deux boutons qui ouvrent les mêmes données forment une partie (« Messagerie » et l'onglet « Échanges » ; le menu « Juridique » et l'onglet « Juridique » ; « Dossiers » et « Portefeuille » ; « Nouveau dossier » et la page « Mise en place » ; « Fiche » et « Fiche du dossier » ; « Mission » et « Lettre de mission »). Les étapes de la mise en place qui ouvrent des données à elles sont des parties : « Vérifier l’identité » (cabinet/identification-du-client), « Préparer le bilan d’ouverture » (cabinet/bilan-d-ouverture), « Inviter le client » (cabinet/inviter-le-client) ; l'étape « Lettre de mission » ouvre cabinet/mission ; « Mandats et accès » se coche sur la page « Mise en place » ; l'étape « Banque » n'a pas de bouton.",
    "Une partie décrit ses deux vues : les entrées de la société qui ouvrent une partie du cabinet sont des boutons de cette partie (« Messages », « Documents », « Paie », « Juridique », « Mission et honoraires », « Déclarations » de « Mon cabinet » ; « Ventes et achats », « Échanges », « Justificatifs », « Pièces » de l'expert-comptable déclaré ; « Ma déclaration de revenus » ; « Espace du cabinet » du menu du compte), et chaque onglet du miroir (« Le dossier vu par le cabinet ») est un bouton de la partie de son onglet, ses écrans avec lui. societe/le-dossier-vu-par-le-cabinet garde son entrée, « Poser une question sur cet écran » et la page « lien terminé ». Charges et TVA du miroir ouvrent societe/charges et societe/tva (parties_d_autres_espaces).",
    "Sous-puces : chaque ligne reste avec toutes ses sous-puces. Blocs mis dans des fichiers communs parce que plusieurs parties les lisent : cabinets.md:17-97 (commun/cabinets-et-liens, nouveau), cabinet-hors-des-etablissements.md:15-44 (commun/cabinet-hors-des-etablissements, nouveau, à part de commun/isolation-cabinets qui passerait 40 000 caractères), tableau-de-bord.md:13-66 (commun/a-faire), missions-du-cabinet.md:19-26 (commun/paie-du-dossier) et :32-36 (commun/juridique-du-dossier), facture-electronique.md:14-123 (commun/facture-electronique), emails-audit-fichiers.md:34 et :38-53 (commun/emails-audit-et-fichiers, avec leur mère :14 ou leur bloc), equipe-du-cabinet.md:15-58 (commun/equipe-du-cabinet), :59-77 (commun/dossiers-du-cabinet), methodes-du-cabinet.md:15-37 et :56-61 (commun/methodes-du-cabinet), production-comptable-du-cabinet.md:15-26 et :35-39 (commun/comptabilite-du-dossier). Restent dans une partie : methodes-du-cabinet.md:38-55 (cabinet/controles), echanges-cabinet-client.md:15-29 (cabinet/echanges), missions-du-cabinet.md:15-17 (cabinet/mission), :43-45 et :48 (cabinet/conseil-et-is), :46-47 (cabinet/foyer-fiscal), tableau-de-bord.md:90-91 (cabinet/accueil).",
    "Comptabilité : la comptabilité d'un dossier suit le même code et les mêmes règles que celle de la société (production-comptable-du-cabinet.md:17). Ses règles passent des parties de la société à des fichiers communs que nomment les deux côtés : commun/ecritures-comptables (déjà proposé par le groupe de la société), commun/cloture-et-comptes-annuels (comptabilite-cloture-banque-et-tresorerie.md:12-32), commun/banque-et-rapprochement (:34-46), commun/controles-comptables (:47), commun/plan-de-comptes-et-editions (:55-61), commun/fichier-des-ecritures (comptabilite.md:14 et 71-76). comptabilite-cloture-banque-et-tresorerie.md:33 (immobilisations) reste à societe/immobilisations : un dossier hors « Tenue dans PILIQI » n'a pas de fiche d'immobilisation, et L61 (Immobilisations, M09) est un lot de societe/immobilisations.",
    "Invitations : l'envoi (« Inviter le client », étape de la mise en place, ou « Inviter sur PILIQI » du dossier d'un client non lié) et ses tables (invitations_cabinet, invitations_cabinet_etablissements) sont à cabinet/inviter-le-client ; la liste des invitations envoyées (filtre de la page « Dossiers »), leur expiration et leur retrait sont à cabinet/dossiers ; la page d'acceptation /invitation-cabinet/{jeton} est à societe/cabinet-comptable. Toutes les règles des invitations sont dans commun/cabinets-et-liens.",
    "Fin du lien : le bouton « Mettre fin au lien » est sur l'onglet « Fiche » ; la fenêtre et les pages du dossier au lien terminé vont à cabinet/fiche. Ses règles sont dans commun/cabinets-et-liens (cabinets.md:68-72) et commun/dossiers-du-cabinet (equipe-du-cabinet.md:72).",
    "Clôture : l'ancienne partie cabinet/cloture se partage par l'onglet actif de chaque écran : étapes de la clôture et visa du niveau 3 à cabinet/controles, remise du FEC du dossier à cabinet/ecritures, pages de l'onglet « Comptabilité » (Tenue dans PILIQI) à societe/ecritures, production du FEC de la société à societe/fichier-des-ecritures ; ses règles (FEC d'un dossier, livrables) vont à commun/comptabilite-du-dossier.",
    "« Stock et occasions » : onglet retiré du dossier ; aucune partie du cabinet. Son annotation R14.3-stock-et-occasions-retire (ne se code pas) et les corrections F21.1-198, 202, 206 de ses pages vont à societe/stock-et-occasions, avec l'état du stock, les comptages et les casses que lit le cabinet. Des barres de la maquette le montrent encore (14 + 12 + 2 + 1 + 1 pages).",
    "Lots : chaque lot cité a son titre dans cahier/5. L61 (Immobilisations, M09) n'est porté par aucune partie du cabinet : un dossier hors « Tenue dans PILIQI » n'a pas de fiche d'immobilisation ; il revient à societe/immobilisations (groupe de la société). L84 reste à cabinet/synthese : il code ce que voient le cabinet lié et l'expert-comptable déclaré d'une société suspendue (administration-de-l-editeur.md:60, seule ligne de la partie).",
    "missions-du-cabinet.md:15 (ligne changée, vérifiée) reste à cabinet/mission, réaffectée explicitement puisque l'ancienne partie cabinet/mission est coupée ; elle règle la barre d'onglets de chaque dossier selon ses missions.",
    "Banque : l'onglet reste au cabinet (relevés importés, règles du dossier, rapprochement, L57) ; son état « Tenue dans PILIQI » (R16.4-banque-tenue-dans-piliqi) montre la banque de la société sous le partage « banque en lecture seule » et reste ici comme état de l'onglet.",
    "Les identifiants societe/charges, societe/tva, societe/ecritures, societe/fichier-des-ecritures, societe/stock-et-occasions, societe/journal-d-audit, societe/donnees-personnelles, societe/abonnement, societe/assistance, societe/tableau-de-bord, societe/cabinet-comptable et etablissement/telecharger-les-documents sont ceux des groupes de la société et de l'établissement .",
]

# ---------------------------------------------------------------- communs proposés
for cid, c in NOUVEAUX.items():
    d['communs_proposes'].append({'id': cid, 'sujet': c['sujet'], 'vient_de': c['vient_de'], 'paths': c['paths'], 'taille_estimee': 0})

# ---------------------------------------------------------------- listes complètes des anciennes parties coupées
anc = defaultdict(set)
for p in d['parties']:
    for v in p['vient_de']:
        anc[v].add(p['id'])
for c in d['communs_proposes']:
    for v in c.get('vient_de', []):
        anc[v].add(c['id'])
coupees = {k for k, v in anc.items() if len(v) > 1 and k.startswith('cabinet/')}
# destination actuelle d'un écran/ligne d'une ancienne partie non coupée jusqu'ici
anc_base = defaultdict(set)
for p in base['parties']:
    for v in p['vient_de']:
        anc_base[v].add(p['id'])
for c in base['communs_proposes']:
    for v in c.get('vient_de', []):
        anc_base[v].add(c['id'])


def defaut(old):
    s = anc_base.get(old, set())
    if len(s) == 1:
        v = next(iter(s))
        return 'cabinet/dossiers' if v == 'cabinet/portefeuille' else v
    return None


manque = []
for e in E:
    if e['partie proposée'] in coupees and e['chemin'] not in reg_e:
        v = defaut(e['partie proposée'])
        if v is None:
            manque.append(e['chemin'])
        else:
            reg_e[e['chemin']] = v
for l in L:
    if l['partie_etude'] in coupees and l['id'] not in reg_r:
        v = defaut(l['partie_etude'])
        if v is None:
            manque.append(l['id'])
        else:
            reg_r[l['id']] = v
if manque:
    print('SANS DESTINATION', manque)
    sys.exit(1)

# retirer les réaffectations devenues inutiles (ancienne partie non coupée et destination égale au défaut)
def utile_e(c, pid):
    old = ECH[c]['partie proposée']
    if old in coupees:
        return True
    s = anc.get(old, set())
    return not (len(s) == 1 and next(iter(s)) == pid)


def utile_r(i, pid):
    old = LID[i]['partie_etude']
    if old in coupees:
        return True
    s = anc.get(old, set())
    return not (len(s) == 1 and next(iter(s)) == pid)


d['ecrans'] = [{'chemin': c, 'partie': p} for c, p in sorted(reg_e.items()) if utile_e(c, p)]
d['regles'] = [{'id': i, 'partie': p} for i, p in sorted(reg_r.items(), key=lambda x: (x[0].rsplit(':', 1)[0], int(x[0].rsplit(':', 1)[1])))
               if utile_r(i, p)]

# ---------------------------------------------------------------- tailles réelles des communs du groupe
src = {}


def texte(i):
    f, n = i.rsplit(':', 1)
    if f not in src:
        src[f] = open(R + f, encoding='utf-8').read().split('\n')
    return src[f][int(n) - 1]


taille = defaultdict(int)
for l in L:
    pid = reg_r.get(l['id'])
    if pid is None:
        s = anc.get(l['partie_etude'], set())
        pid = next(iter(s)) if len(s) == 1 else None
    if pid:
        taille[pid] += len(l['texte']) + 1
for c in d['communs_proposes']:
    c['taille_estimee'] = taille.get(c['id'], 0)


# ---------------------------------------------------------------- remarques pour les autres groupes, d'après leurs fichiers actuels
def plages(liste):
    par = defaultdict(list)
    for i in liste:
        f, n = i.rsplit(':', 1)
        par[f].append(int(n))
    out = []
    for f in sorted(par):
        ns = sorted(par[f]); morceaux = []; a = b = ns[0]
        for n in ns[1:]:
            if n == b + 1:
                b = n
            else:
                morceaux.append((a, b)); a = b = n
        morceaux.append((a, b))
        out.append(f + ':' + ', '.join(f'{x}' if x == y else f'{x}-{y}' for x, y in morceaux))
    return ' ; '.join(out)


Rf = {r['id']: r['partie'] for r in d['regles']}
Ef = {e['chemin']: e['partie'] for e in d['ecrans']}
CONFLITS = {}
for g in ['autres', 'etablissement', 'societe']:
    x = json.load(open(f'{P}/decoupage/{g}.json', encoding='utf-8'))
    cr = [r['id'] for r in x['regles'] if r['id'] in Rf and Rf[r['id']] != r['partie']]
    ce = [e['chemin'] for e in x['ecrans'] if e['chemin'] in Ef and Ef[e['chemin']] != e['partie']]
    CONFLITS[g] = (cr, ce)


def phrase_ecrans(ce):
    par = defaultdict(list)
    for c in ce:
        par[Ef[c]].append(os.path.basename(c)[:-5])
    return ' ; '.join(f"{', '.join(sorted(v))} → {k}" for k, v in sorted(par.items()))


cr, ce = CONFLITS['societe']
t = ("À faire par le groupe de la société (decoupage/societe.json, qui passe après le cabinet et l'emporte), pour que ces déplacements "
     "s'appliquent sans « ligne réaffectée deux fois » ni sous-puce séparée de sa ligne mère : ")
if cr:
    t += f"retirer de « regles » {plages(cr)} ; "
if ce:
    t += f"retirer de « ecrans » les {len(ce)} écrans réaffectés ici ({phrase_ecrans(ce)}) ; "
t += ("nommer les communs dans les parties qui lisent ces lignes : commun/cabinets-et-liens (societe/cabinet-comptable, societe/bonjour, "
      "societe/abonnement, societe/le-dossier-vu-par-le-cabinet), commun/cabinet-hors-des-etablissements (societe/cabinet-comptable, "
      "societe/le-dossier-vu-par-le-cabinet, societe/tenue-de-l-exercice, societe/bonjour), commun/a-faire (societe/tableau-de-bord, "
      "societe/bonjour, societe/donnees-personnelles, societe/abonnement, societe/facture-electronique), commun/paie-du-dossier "
      "(societe/remunerations), commun/juridique-du-dossier (societe/associes-et-dividendes), commun/facture-electronique "
      "(societe/facture-electronique), commun/cloture-et-comptes-annuels (societe/cloture-de-l-exercice, societe/tenue-de-l-exercice), "
      "commun/banque-et-rapprochement (societe/banque), commun/controles-comptables (societe/controles), commun/plan-de-comptes-et-editions "
      "(societe/grand-livre-et-balance), commun/fichier-des-ecritures (societe/fichier-des-ecritures) ; resserrer les chemins larges qui "
      "recouvrent ceux du cabinet : societe/le-dossier-vu-par-le-cabinet (« app/Domain/Production/** », « app/Domain/Cabinets/** » → "
      "« app/Domain/Production/**/Miroir* »), societe/remunerations (« app/Domain/Paie/** » → ses classes propres), "
      "societe/associes-et-dividendes (« app/Domain/Juridique/** » → « app/Domain/Juridique/**/Dividende* », « app/Domain/Juridique/**/Associe* »), "
      "societe/bonjour et societe/cabinet-comptable (« app/Domain/Cabinets/** »), societe/tableau-de-bord (« app/Domain/TableauDeBord/** »), "
      "societe/journal-d-audit (« app/Domain/Tenancy/** ») ; laisser le lien « Règles fiscales 2027.4 » au seul commun/veille-et-mises-a-jour "
      "et le retirer de societe/tableau-de-bord. Deux tables sont réclamées des deux côtés : liens_cabinet (cabinet/dossiers et "
      "societe/cabinet-comptable) et invitations_cabinet, invitations_cabinet_etablissements (cabinet/inviter-le-client et "
      "societe/cabinet-comptable) : le cabinet les écrit à l'envoi, la société à l'acceptation ; à trancher à la phase « base ».")
REM_AUTRES = [t]
cr, ce = CONFLITS['etablissement']
t = "À faire par le groupe de l'établissement (decoupage/etablissement.json, qui passe après le cabinet et l'emporte) : "
if cr:
    t += (f"retirer de « regles » {plages(cr)} : tableau-de-bord.md:13 est la ligne mère de tout le bloc 13-66, qui ne se partage pas "
          "et va en entier à commun/a-faire ; ")
if ce:
    t += f"retirer de « ecrans » {phrase_ecrans(ce)} ; "
t += ("nommer commun/a-faire dans etablissement/tableau-de-bord, etablissement/equipe-de-l-etablissement, etablissement/factures, "
      "etablissement/les-caisses, etablissement/paiement-en-ligne et dans les communs qui lisaient ces lignes (commun/documents-de-vente, "
      "commun/lien-de-paiement), et commun/facture-electronique dans etablissement/factures-d-achat et etablissement/e-reporting.")
REM_AUTRES.append(t)
cr, ce = CONFLITS['autres']
t = "À faire par le groupe des autres espaces (decoupage/autres.json) : "
if cr:
    t += (f"retirer de « regles » {plages(cr)} (sous-puces de cabinets.md:18, qui va en entier à commun/cabinets-et-liens) ; "
          "commun/ecrans-et-gestes peut nommer commun/cabinets-et-liens pour l'espace du cabinet ; ")
if ce:
    t += f"retirer de « ecrans » {phrase_ecrans(ce)} ; "
t += "remplacer « societe/mon-cabinet », ancienne partie, par « societe/cabinet-comptable » là où une remarque le nomme encore."
REM_AUTRES.append(t)
k = next(i for i, r in enumerate(d['remarques']) if r.startswith('Comptabilité : '))
d['remarques'][k + 1:k + 1] = REM_AUTRES
print('conflits', {g: (len(a), len(b)) for g, (a, b) in CONFLITS.items()})

nb = sum(1 for e in d['ecrans'] if e['partie'] == 'societe/ecritures')
for x in d['parties_d_autres_espaces']:
    x['raison'] = x['raison'].replace('NB_ECR', str(nb))
nbc = sum(1 for e in d['ecrans'] if e['partie'] == 'societe/charges')
nbt = sum(1 for e in d['ecrans'] if e['partie'] == 'societe/tva')
print('societe/ecritures', nb, 'charges', nbc, 'tva', nbt)
json.dump(d, open(f'{W}/cabinet.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('parties', len(d['parties']), 'ecrans', len(d['ecrans']), 'regles', len(d['regles']), 'coupees', sorted(coupees))
for c in d['communs_proposes']:
    print(c['id'], c['taille_estimee'])
