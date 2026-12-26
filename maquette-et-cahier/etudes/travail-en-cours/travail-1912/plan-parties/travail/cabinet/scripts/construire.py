"""Construit decoupage/cabinet.json : parties de l'espace du cabinet, un bouton chacune.

Lit : travail/cabinet/actifs.json (menu et onglet actifs de chaque écran du cabinet),
      donnees/lignes-regles.tsv (lignes de règles et partie de l'étude).
Écrit : decoupage/cabinet.json.
"""
import csv
import json
import os
import re
from collections import defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
SORTIE = f'{P}/decoupage/cabinet.json'

ecrans_anciens = json.load(open(f'{P}/travail/cabinet/actifs.json', encoding='utf-8'))
lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
lignes_cab = [l for l in lignes if l['partie_etude'].startswith('cabinet/')]


def nom(chemin):
    return os.path.basename(chemin)


# ---------------------------------------------------------------- écrans
def partie_ecran(e):
    a = e['ancienne']
    n = nom(e['chemin'])
    o = e['onglet']
    if a == 'cabinet/accueil':
        return 'cabinet/accueil'
    if a == 'cabinet/banque':
        return 'cabinet/banque'
    if a == 'cabinet/charges-et-tva':
        if o == 'Charges':
            return 'societe/charges'
        if o == 'TVA':
            return 'societe/tva'
        raise SystemExit(f'onglet inattendu : {n}')
    if a == 'cabinet/cloture':
        return {'Contrôles': 'cabinet/controles', 'Écritures': 'cabinet/ecritures',
                'Comptabilité': 'societe/ecritures'}[o]
    if a == 'cabinet/conseil-et-is':
        if n.startswith('R17.3-declaration-2035') or n == 'N17.3-livrables-client-non-lie.html':
            return 'cabinet/declaration'
        if n.startswith('Q18.4-'):
            return 'cabinet/foyer-fiscal'
        return 'cabinet/conseil-et-is'
    if a == 'cabinet/controles-et-revision':
        return 'cabinet/controles'
    if a == 'cabinet/dossiers':
        if n.startswith('N13.6-portefeuille') or n.startswith('N16.1-portefeuille'):
            return 'cabinet/portefeuille'
        if n.startswith('N18.7-'):
            return 'cabinet/foyer-fiscal'
        if n == 'R13.3-nouveau-dossier.html' or n.startswith('F9.4-'):
            return 'cabinet/nouveau-dossier'
        if n.startswith('R9.4-identification-du-client'):
            return 'cabinet/identification-du-client'
        if n.startswith('R9.4-bilan-d-ouverture'):
            return 'cabinet/bilan-d-ouverture'
        if n.startswith('R13.3-inviter') or n == 'R24.1-inviter-sur-piliqi-qui-paie.html':
            return 'cabinet/inviter-le-client'
        if n == 'N13.1-dossier-dr-k-apres-refus-sa-demande-lien.html':
            return 'cabinet/synthese'
        if (n.startswith('R13.3-dossiers-') or n.startswith('N13.2-page-dossiers') or '-retrait-' in n
                or n.startswith('N24.1-retrait') or n.startswith('N26.22-retrait') or n.startswith('N13.3-retrait')
                or n == 'N24.14-dossiers-invitation-en-attente.html'
                or n == 'R24.1-dossiers-invitations-envoyees-qui-paie.html'
                or n == 'N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien.html'):
            return 'cabinet/dossiers'
        return 'cabinet/fiche'
    if a == 'cabinet/echanges':
        return 'cabinet/echanges'
    if a == 'cabinet/echeancier':
        return 'cabinet/echeancier'
    if a == 'cabinet/ecritures-et-comptes':
        return {'Écritures': 'cabinet/ecritures', 'Comptes': 'cabinet/comptes',
                'Comptabilité': 'societe/ecritures'}[o]
    if a == 'cabinet/equipe':
        if 'R13.3-dossier-lien-termine' in n:
            return 'cabinet/fiche'
        return 'cabinet/membres-et-equipes'
    if a == 'cabinet/honoraires-et-temps':
        if n.startswith('N17.5-'):
            return 'cabinet/honoraires-a-facturer'
        return 'cabinet/mon-temps'
    if a == 'cabinet/identite-du-cabinet':
        return 'cabinet/identite-du-cabinet'
    if a == 'cabinet/journaux-d-audit':
        if 'journal-dossiers' in n or 'journal-des-dossiers' in n:
            return 'cabinet/journal-des-dossiers'
        return 'cabinet/journal-d-audit'
    if a == 'cabinet/juridique':
        return 'cabinet/juridique'
    if a == 'cabinet/methodes-du-cabinet':
        return 'cabinet/methodes-du-cabinet'
    if a == 'cabinet/mission':
        return 'cabinet/mission'
    if a == 'cabinet/paie-et-dsn':
        return 'cabinet/paie-et-dsn'
    if a == 'cabinet/suivi-des-pieces':
        return 'cabinet/pieces'
    if a == 'cabinet/synthese':
        return 'cabinet/synthese'
    if a == 'cabinet/ventes-et-achats':
        if n.startswith('R16.4-recettes-et-depenses'):
            return 'cabinet/recettes-et-depenses'
        return 'cabinet/ventes-et-achats'
    if a == 'cabinet/verification-du-cabinet':
        return 'cabinet/verification'
    raise SystemExit(f'ancienne partie inconnue : {a}')


# ---------------------------------------------------------------- lignes
def plage(fichier, debut, fin):
    return {f'{fichier}:{k}' for k in range(debut, fin + 1)}


CA = 'cabinets.md'
EQ = 'equipe-du-cabinet.md'
ME = 'methodes-du-cabinet.md'
MI = 'missions-du-cabinet.md'
PC = 'production-comptable-du-cabinet.md'
CH = 'cabinet-hors-des-etablissements.md'
LR = 'lois-a-relire.md'

EXPLICITE = {}


def mettre(ids, partie):
    for i in ids:
        EXPLICITE[i] = partie


# « Équipe du cabinet » (equipe-du-cabinet.md:15 et toutes ses sous-puces) : un seul fichier commun
mettre(plage(EQ, 15, 58), 'commun/equipe-du-cabinet')
# « Dossiers du cabinet » (equipe-du-cabinet.md:59 et toutes ses sous-puces), modèles de lettres de mission
mettre(plage(EQ, 59, 77), 'commun/dossiers-du-cabinet')
# méthodes du cabinet : réglées sur la page « Méthodes du cabinet », appliquées dans Banque, Écritures, Contrôles et Mission
mettre(plage(ME, 15, 37), 'commun/methodes-du-cabinet')
mettre(plage(ME, 56, 61), 'commun/methodes-du-cabinet')
mettre(plage(CH, 39, 40), 'commun/dossiers-du-cabinet')
# comptabilité d'un dossier, « Tenue par mon cabinet », FEC, livrables
mettre(plage(PC, 15, 26), 'commun/comptabilite-du-dossier')
mettre(plage(PC, 35, 39), 'commun/comptabilite-du-dossier')
mettre({f'{CH}:42'}, 'commun/comptabilite-du-dossier')
mettre({f'{LR}:148', f'{LR}:150'}, 'cabinet/comptes')
# recettes et dépenses d'un BNC
mettre({f'{PC}:27'}, 'cabinet/recettes-et-depenses')
# honoraires
mettre(plage(PC, 28, 30), 'cabinet/honoraires-a-facturer')
# invitations : l'envoi se fait à l'étape « Inviter le client » de la mise en place
mettre({f'{CA}:44', f'{CA}:96'} | plage(CA, 47, 54), 'cabinet/inviter-le-client')
# foyer fiscal d'un dirigeant
mettre(plage(MI, 46, 47), 'cabinet/foyer-fiscal')
# membres et équipes
mettre({f'{CA}:36', f'{CA}:98', f'{LR}:144', f'{LR}:146'}, 'cabinet/membres-et-equipes')

DEFAUT = {
    'cabinet/accueil': 'cabinet/accueil',
    'cabinet/banque': 'cabinet/banque',
    'cabinet/conseil-et-is': 'cabinet/conseil-et-is',
    'cabinet/controles-et-revision': 'cabinet/controles',
    'cabinet/dossiers': 'cabinet/dossiers',
    'cabinet/echanges': 'cabinet/echanges',
    'cabinet/echeancier': 'cabinet/echeancier',
    'cabinet/identite-du-cabinet': 'cabinet/identite-du-cabinet',
    'cabinet/journaux-d-audit': 'cabinet/journal-d-audit',
    'cabinet/juridique': 'cabinet/juridique',
    'cabinet/methodes-du-cabinet': 'cabinet/methodes-du-cabinet',
    'cabinet/mission': 'cabinet/mission',
    'cabinet/paie-et-dsn': 'cabinet/paie-et-dsn',
    'cabinet/suivi-des-pieces': 'cabinet/pieces',
    'cabinet/synthese': 'cabinet/synthese',
    'cabinet/ventes-et-achats': 'cabinet/ventes-et-achats',
    'cabinet/verification-du-cabinet': 'cabinet/verification',
}


def partie_ligne(l):
    if l['id'] in EXPLICITE:
        return EXPLICITE[l['id']]
    a = l['partie_etude']
    if a in DEFAUT:
        return DEFAUT[a]
    raise SystemExit(f"ligne sans partie : {l['id']} ({a})")


for i in EXPLICITE:
    if i not in {l['id'] for l in lignes}:
        raise SystemExit(f'id absent de lignes-regles.tsv : {i}')

# lignes d'autres groupes que ce découpage déplacerait : aucune
for l in lignes:
    if l['id'] in EXPLICITE and not l['partie_etude'].startswith('cabinet/'):
        raise SystemExit(f"ligne d'un autre groupe : {l['id']} ({l['partie_etude']})")

aff_e = {e['chemin']: partie_ecran(e) for e in ecrans_anciens}
aff_l = {l['id']: partie_ligne(l) for l in lignes_cab}

# ---------------------------------------------------------------- d'où vient chaque nouvelle partie
vient = defaultdict(set)
for e in ecrans_anciens:
    vient[aff_e[e['chemin']]].add(e['ancienne'])
for l in lignes_cab:
    vient[aff_l[l['id']]].add(l['partie_etude'])

cibles = defaultdict(set)
for nouvelle, anciennes in vient.items():
    if nouvelle.startswith('societe/'):
        continue
    for a in anciennes:
        cibles[a].add(nouvelle)
coupees = {a for a, c in cibles.items() if len(c) > 1}

# ---------------------------------------------------------------- communs à lire
C_BASE = ['commun/isolation-cabinets', 'commun/developpement-et-securite', 'commun/ecrans-et-gestes',
          'commun/emails-audit-et-fichiers', 'commun/conservation', 'commun/outillage', 'commun/organisation']
EQUIPE = 'commun/equipe-du-cabinet'
DOSSIERS = 'commun/dossiers-du-cabinet'
COMPTA = 'commun/comptabilite-du-dossier'
METHODES = 'commun/methodes-du-cabinet'
REPET = 'commun/demandes-repetees'
VITESSE = 'commun/vitesse-et-tables-de-totaux'
VERSIONS = 'commun/versions-des-regles-fiscales'
CALCULS = 'commun/calculs'
ISOL = 'commun/isolation'


def communs(*extra):
    return sorted(set(C_BASE) | {ISOL} | set(extra))


TOUS = 'Tout compte du cabinet : le propriétaire et chaque membre, selon ses rôles'
PROPRIO = 'Propriétaire du cabinet seul'


def onglet(libelle, comptes):
    return {'libelle': libelle, 'sorte': 'onglet du dossier', 'comptes': comptes}


def menu(libelle, comptes):
    return {'libelle': libelle, 'sorte': 'entrée de menu', 'comptes': comptes}


EQUIPE_DOSSIER = "L'équipe du dossier (signataire, chef de mission, collaborateur comptable, assistant, consultation) et le propriétaire du cabinet, chacun selon ce que son rôle ouvre"

PARTIES = [
    # ------------------------------------------------ menu de l'espace du cabinet
    dict(id='cabinet/accueil', titre='Accueil',
         boutons=[menu('Accueil', TOUS + ' ; le bloc « Votre société » et les entrées de l’abonnement, des données personnelles et de l’éditeur au propriétaire seul')],
         description="Accueil de l'espace du cabinet : « À faire » de la production et des autres missions, files de chaque rôle, bloc « Votre société » du propriétaire et menu du cabinet.",
         paths=['app/Filament/Cabinet/Pages/Accueil*', 'app/Domain/Cabinets/**/AFaire*', 'app/Domain/TableauDeBord/**/*Cabinet*',
                'tests/Feature/Cabinets/Accueil*', 'tests/Browser/Cabinet/Accueil*'],
         communs=communs(EQUIPE, DOSSIERS, VITESSE, VERSIONS), lots=['L46', 'L48', 'L63', 'L69', 'L71']),
    dict(id='cabinet/dossiers', titre='Dossiers',
         boutons=[menu('Dossiers', TOUS + ' ; un membre ne voit que les dossiers où il a un rôle'),
                  {'libelle': 'Invitations envoyées', 'sorte': 'sous-menu', 'comptes': PROPRIO + ' (invitations, demandes de lien reçues et leur retrait)'}],
         description="Liste des dossiers du cabinet, leurs états (non lié, en invitation, lié, lien terminé), les invitations et demandes de lien en attente, leur retrait et l'acceptation d'une demande de lien.",
         paths=['app/Filament/Cabinet/Pages/Dossiers*', 'app/Filament/Cabinet/Resources/Dossier*', 'app/Domain/Cabinets/**/RetirerUneInvitation*',
                'app/Domain/Cabinets/**/*Lien*', 'app/Domain/Cabinets/Models/DossierCabinet.php', 'app/Policies/DossierCabinetPolicy.php',
                'database/migrations/*_dossiers_cabinet_table.php', 'database/migrations/*_liens_cabinet_table.php',
                'tests/Feature/Cabinets/Dossiers*', 'tests/Browser/Cabinet/Dossiers*'],
         communs=communs(EQUIPE, DOSSIERS, VITESSE, REPET), lots=['L48', 'L70']),
    dict(id='cabinet/portefeuille', titre='Portefeuille',
         boutons=[menu('Portefeuille', 'Propriétaire du cabinet (tous les dossiers) ; chaque membre, pour les seuls dossiers où il tient lui-même un rôle')],
         description="Portefeuille du cabinet : les dossiers, leurs missions, budgets et avancement, en lecture, selon les rôles de chacun.",
         paths=['app/Filament/Cabinet/Pages/Portefeuille*', 'app/Domain/Production/**/Portefeuille*',
                'tests/Feature/Cabinets/Portefeuille*', 'tests/Browser/Cabinet/Portefeuille*'],
         communs=communs(EQUIPE, DOSSIERS, VITESSE), lots=['L48', 'L69']),
    dict(id='cabinet/juridique', titre='Juridique',
         boutons=[menu('Juridique', 'Propriétaire du cabinet et membres qui ont un rôle juridique dans au moins un dossier'),
                  onglet('Juridique', 'Équipe du dossier dont la lettre de mission prévoit la mission juridique, selon son rôle')],
         description="Juridique des sociétés : approbation des comptes, décisions des associés, dépôt au greffe noté, portefeuille juridique du cabinet et onglet « Juridique » du dossier.",
         paths=['app/Domain/Juridique/**', 'app/Filament/Cabinet/Pages/Juridique*', 'app/Filament/Cabinet/**/Dossier/Juridique*',
                'tests/Feature/Juridique/**', 'tests/Browser/Cabinet/Juridique*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, VERSIONS), lots=['L68', 'L72']),
    dict(id='cabinet/echeancier', titre='Échéancier',
         boutons=[menu('Échéancier', TOUS + ' ; chacun pour les dossiers où il a un rôle')],
         description="Échéances fiscales et juridiques de chaque dossier, leurs états et leur passage dans l'« À faire ».",
         paths=['app/Filament/Cabinet/Pages/Echeancier*', 'app/Domain/Production/**/Echeance*', 'database/migrations/*_echeances_dossier*.php',
                'tests/Feature/Production/Echeance*', 'tests/Browser/Cabinet/Echeancier*'],
         communs=communs(EQUIPE, DOSSIERS, VERSIONS), lots=['L66', 'L69']),
    dict(id='cabinet/echanges', titre='Messagerie',
         boutons=[menu('Messagerie', TOUS + ' ; un compte ne lit que les fils des dossiers où il a un rôle'),
                  onglet('Échanges', EQUIPE_DOSSIER + ' ; les échanges « Paie » au gestionnaire de paie et au signataire')],
         description="Échanges entre le cabinet et son client : fils de messages, demandes de documents, questions du dossier, dépôts et leur retrait, échanges « Paie », avis et relances.",
         paths=['app/Domain/Cabinets/**/Echange*', 'app/Domain/Cabinets/**/Message*', 'app/Domain/Cabinets/**/Demande*',
                'app/Filament/Cabinet/Pages/Messagerie*', 'app/Filament/Cabinet/**/Dossier/Echanges*',
                'tests/Feature/Cabinets/Echange*', 'tests/Browser/Cabinet/Messagerie*', 'tests/Browser/Cabinet/Echanges*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, VITESSE), lots=['L49', 'L52', 'L56', 'L70']),
    dict(id='cabinet/nouveau-dossier', titre='Nouveau dossier',
         boutons=[menu('Nouveau dossier', PROPRIO),
                  onglet('Mise en place', 'Propriétaire du cabinet et équipe du dossier pendant sa mise en place, chacun selon son rôle')],
         description="Création d'un dossier par son SIREN (la société, la mission, l'équipe, ce que PILIQI paramètre seul), puis la page « Mise en place » qui suit ses étapes, mandats et accès compris.",
         paths=['app/Filament/Cabinet/Pages/NouveauDossier*', 'app/Filament/Cabinet/**/Dossier/MiseEnPlace*',
                'app/Domain/Cabinets/**/CreerUnDossier*', 'app/Domain/Production/**/MiseEnPlace*',
                'tests/Feature/Cabinets/NouveauDossier*', 'tests/Browser/Cabinet/NouveauDossier*', 'tests/Browser/Cabinet/MiseEnPlace*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, VERSIONS), lots=['L48', 'L53']),
    dict(id='cabinet/identification-du-client', titre='Identification du client',
         boutons=[{'libelle': 'Vérifier l’identité', 'sorte': 'étape', 'comptes': 'Signataire du dossier, responsable du dispositif anti-blanchiment et propriétaire du cabinet ; le chef de mission et le collaborateur comptable y déposent sans lire'}],
         description="Étape 1 de la mise en place : identification du client et de son bénéficiaire effectif, niveau de risque, vigilance anti-blanchiment du dossier, avant d'accepter la mission.",
         paths=['app/Filament/Cabinet/**/Dossier/Vigilance*', 'app/Domain/Cabinets/**/Vigilance*', 'database/migrations/*_vigilances_dossier*.php',
                'tests/Feature/Cabinets/Vigilance*', 'tests/Browser/Cabinet/Vigilance*'],
         communs=communs(EQUIPE, DOSSIERS, REPET), lots=['L47', 'L53']),
    dict(id='cabinet/bilan-d-ouverture', titre='Bilan d’ouverture',
         boutons=[{'libelle': 'Préparer le bilan d’ouverture', 'sorte': 'étape', 'comptes': 'Équipe du dossier selon son rôle ; validation par le chef de mission ou le signataire'}],
         description="Étape 3 de la mise en place : bilan d'ouverture du premier exercice tenu dans PILIQI, importé d'un FEC ou d'une balance, ou saisi, contrôlé puis validé.",
         paths=['app/Filament/Cabinet/**/Dossier/BilanDOuverture*', 'app/Domain/Production/**/BilanDOuverture*',
                'tests/Feature/Production/BilanDOuverture*', 'tests/Browser/Cabinet/BilanDOuverture*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L53']),
    dict(id='cabinet/inviter-le-client', titre='Inviter le client',
         boutons=[{'libelle': 'Inviter le client', 'sorte': 'étape', 'comptes': PROPRIO},
                  {'libelle': 'Inviter sur PILIQI', 'sorte': 'page hors menu', 'comptes': PROPRIO + ', depuis le dossier d’un client non lié'}],
         description="Étape 5 de la mise en place : invitation du client sur PILIQI par son SIREN et une adresse e-mail, établissements et activités choisis, ou demande de rattachement d'une société déjà inscrite, dans la limite de 50 par 24 heures.",
         paths=['app/Domain/Cabinets/**/Inviter*', 'app/Domain/Cabinets/**/Invitation*', 'app/Filament/Cabinet/**/Dossier/Inviter*',
                'app/Http/Controllers/*InvitationDuCabinet*', 'database/migrations/*_invitations_cabinet_table.php',
                'database/migrations/*_invitations_cabinet_etablissements_table.php',
                'tests/Feature/Cabinets/Invitation*', 'tests/Browser/Cabinet/InviterLeClient*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, 'commun/isolation-espace-de-la-societe'), lots=['L48']),
    dict(id='cabinet/membres-et-equipes', titre='Membres et équipes',
         boutons=[menu('Membres et équipes', 'Propriétaire du cabinet (gestes) ; chaque membre en lecture, sans aucun geste')],
         description="Membres du cabinet, leurs comptes, qualités et leur vérification, responsable du dispositif anti-blanchiment, équipes de chaque dossier, suspension, retrait et réintégration.",
         paths=['app/Filament/Cabinet/Pages/MembresEtEquipes*', 'app/Filament/Cabinet/Resources/Membre*', 'app/Domain/Cabinets/**/Membre*',
                'app/Domain/Cabinets/**/Qualite*', 'app/Domain/Cabinets/**/Equipe*', 'app/Policies/EquipeDossierPolicy.php',
                'database/migrations/*_equipes_dossier_table.php', 'tests/Feature/Cabinets/Equipe*', 'tests/Browser/Cabinet/MembresEtEquipes*'],
         communs=communs(EQUIPE, DOSSIERS, REPET), lots=['L47']),
    dict(id='cabinet/identite-du-cabinet', titre='Identité du cabinet',
         boutons=[menu('Identité du cabinet', 'Propriétaire du cabinet (gestes) ; chaque membre en lecture')],
         description="Identité du cabinet et de ses établissements, où il facture ses honoraires avec le moteur de vente de PILIQI.",
         paths=['app/Filament/Cabinet/Pages/IdentiteDuCabinet*', 'app/Domain/Cabinets/**/Identite*',
                'tests/Feature/Cabinets/Identite*', 'tests/Browser/Cabinet/IdentiteDuCabinet*'],
         communs=communs(EQUIPE), lots=['L46']),
    dict(id='cabinet/verification', titre='Vérification',
         boutons=[menu('Vérification', 'Propriétaire du cabinet (gestes) ; chaque membre en lecture')],
         description="Vérification du cabinet : code 69.20Y, inscription à l'Ordre et sa revérification, courrier recommandé, dépôt de pièces, suspension, révocation et radiation.",
         paths=['app/Filament/Cabinet/Pages/Verification*', 'app/Domain/Cabinets/**/Verification*', 'app/Integrations/Ordre/**',
                'database/migrations/*_cabinets_table.php', 'app/Policies/CabinetPolicy.php',
                'tests/Feature/Cabinets/Verification*', 'tests/Browser/Cabinet/Verification*'],
         communs=communs(EQUIPE, REPET), lots=['L46']),
    dict(id='cabinet/honoraires-a-facturer', titre='Honoraires à facturer',
         boutons=[menu('Honoraires à facturer', 'Propriétaire du cabinet pour tout le cabinet ; signataire et chef de mission pour leurs dossiers')],
         description="Honoraires à facturer : préparation des factures d'honoraires de chaque dossier, émises comme toute facture de l'établissement de facturation du cabinet.",
         paths=['app/Filament/Cabinet/Pages/HonorairesAFacturer*', 'app/Domain/Production/**/Honoraire*',
                'tests/Feature/Production/Honoraire*', 'tests/Browser/Cabinet/HonorairesAFacturer*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, CALCULS), lots=['L69']),
    dict(id='cabinet/mon-temps', titre='Mon temps',
         boutons=[menu('Mon temps', 'Chaque compte du cabinet qui saisit son temps passé, pour ses seuls dossiers')],
         description="Saisie du temps passé par semaine, sa correction et son retrait en ajout seul.",
         paths=['app/Filament/Cabinet/Pages/MonTemps*', 'app/Domain/Production/**/Temps*', 'database/migrations/*_temps_passes*.php',
                'tests/Feature/Production/Temps*', 'tests/Browser/Cabinet/MonTemps*'],
         communs=communs(EQUIPE, DOSSIERS, REPET), lots=['L69']),
    dict(id='cabinet/journal-d-audit', titre='Journal d’audit',
         boutons=[menu('Journal d’audit', PROPRIO)],
         description="Journal d'audit du cabinet entier, actes de l'éditeur compris, lu par le propriétaire.",
         paths=['app/Filament/Cabinet/Pages/JournalDAudit*', 'app/Domain/Tenancy/**/JournalDAudit*',
                'tests/Feature/Cabinets/JournalDAudit*', 'tests/Browser/Cabinet/JournalDAudit*'],
         communs=communs(EQUIPE), lots=['L51']),
    dict(id='cabinet/journal-des-dossiers', titre='Journal des dossiers',
         boutons=[menu('Journal des dossiers', TOUS + ' ; chacun pour les seuls dossiers où il a un rôle (le propriétaire : tous)')],
         description="Historique des dossiers où le compte a un rôle, par période et par dossier, 50 lignes par page.",
         paths=['app/Filament/Cabinet/Pages/JournalDesDossiers*', 'app/Domain/Cabinets/**/JournalDesDossiers*',
                'tests/Feature/Cabinets/JournalDesDossiers*', 'tests/Browser/Cabinet/JournalDesDossiers*'],
         communs=communs(EQUIPE, DOSSIERS, VITESSE), lots=['L51']),
    dict(id='cabinet/methodes-du-cabinet', titre='Méthodes du cabinet',
         boutons=[menu('Méthodes du cabinet', PROPRIO + ' pour les gestes')],
         description="Méthodes du cabinet : plan standard, modèle de la plaquette, modèles d'écritures, règles d'affectation, réglage des cycles de révision et seuils, modèles de lettres de mission.",
         paths=['app/Filament/Cabinet/Pages/MethodesDuCabinet*', 'app/Domain/Production/**/Methode*', 'app/Domain/Production/**/ModeleDEcriture*',
                'app/Domain/Production/**/RegleDAffectation*', 'app/Domain/Production/**/CycleDeRevision*', 'app/Domain/Production/**/PlanStandard*',
                'tests/Feature/Production/Methode*', 'tests/Browser/Cabinet/MethodesDuCabinet*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET, VERSIONS), lots=['L47', 'L54', 'L55', 'L57', 'L63', 'L69']),
    # ------------------------------------------------ onglets du dossier
    dict(id='cabinet/synthese', titre='Synthèse',
         boutons=[onglet('Synthèse', EQUIPE_DOSSIER),
                  {'libelle': 'Dossiers du menu (numéro et nom de chaque dossier)', 'sorte': 'sous-menu', 'comptes': TOUS + ' ; chacun voit les dossiers où il a un rôle, qui s’ouvrent sur leur synthèse'}],
         description="Synthèse du dossier : tuiles, graphique, « À faire » de la comptabilité et états du dossier selon sa tenue et son lien.",
         paths=['app/Filament/Cabinet/**/Dossier/Synthese*', 'app/Domain/Production/**/Synthese*',
                'tests/Feature/Production/Synthese*', 'tests/Browser/Cabinet/Synthese*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, VITESSE), lots=['L63', 'L84']),
    dict(id='cabinet/fiche', titre='Fiche',
         boutons=[onglet('Fiche', EQUIPE_DOSSIER),
                  {'libelle': 'Fiche du dossier', 'sorte': 'onglet du dossier', 'comptes': 'Propriétaire du cabinet et équipe du dossier pendant sa mise en place'},
                  {'libelle': 'Mettre fin au lien', 'sorte': 'page hors menu', 'comptes': PROPRIO}],
         description="Fiche du dossier : identité, fiscalité, mission et équipe, lien avec le client, huit cases et cinq partages, dossier permanent, établissement de facturation et fin du lien.",
         paths=['app/Filament/Cabinet/**/Dossier/Fiche*', 'app/Domain/Cabinets/**/FicheDuDossier*', 'app/Domain/Cabinets/**/MettreFinAuLien*',
                'tests/Feature/Cabinets/FicheDuDossier*', 'tests/Browser/Cabinet/Fiche*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, 'commun/isolation-espace-de-la-societe'), lots=['L48', 'L49', 'L53', 'L70']),
    dict(id='cabinet/foyer-fiscal', titre='Foyer fiscal',
         boutons=[{'libelle': 'Foyer fiscal', 'sorte': 'page hors menu', 'comptes': 'Équipe du dossier du foyer fiscal et propriétaire du cabinet'},
                  onglet('Fiche', 'Équipe du dossier du foyer fiscal'), onglet('Pièces', 'Équipe du dossier du foyer fiscal'),
                  onglet('Notes', 'Équipe du dossier du foyer fiscal'), onglet('Échéances', 'Équipe du dossier du foyer fiscal'),
                  onglet('Équipe', 'Propriétaire du cabinet')],
         description="Dossier du foyer fiscal d'un dirigeant, tenu à part des dossiers par SIREN : pièces, notes et échéances, sans rien lire de la société.",
         paths=['app/Domain/Conseil/**/FoyerFiscal*', 'app/Filament/Cabinet/**/FoyerFiscal*',
                'tests/Feature/Conseil/FoyerFiscal*', 'tests/Browser/Cabinet/FoyerFiscal*'],
         communs=communs(EQUIPE, DOSSIERS, VERSIONS), lots=['L74']),
    dict(id='cabinet/pieces', titre='Pièces',
         boutons=[onglet('Pièces', EQUIPE_DOSSIER)],
         description="Pièces du dossier : collecte, propositions d'écriture de la « Tenue par mon cabinet », factures reçues d'autres plateformes pour un dossier non lié.",
         paths=['app/Filament/Cabinet/**/Dossier/Pieces*', 'app/Domain/Production/**/Piece*', 'app/Domain/Production/**/Proposition*',
                'tests/Feature/Production/Piece*', 'tests/Browser/Cabinet/Pieces*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L49', 'L56']),
    dict(id='cabinet/ventes-et-achats', titre='Ventes et achats',
         boutons=[onglet('Ventes et achats', EQUIPE_DOSSIER + ', selon les huit cases que coche le client')],
         description="Ventes et achats du client lié, en lecture : journaux, mois par mois, suivi des pièces, questions au client et export CSV, selon les huit cases.",
         paths=['app/Filament/Cabinet/**/Dossier/VentesEtAchats*', 'app/Domain/Cabinets/**/SuiviDesPieces*', 'app/Domain/Cabinets/**/QuestionPiece*',
                'database/migrations/*_suivis_pieces_cabinet_table.php', 'database/migrations/*_questions_pieces_table.php',
                'tests/Feature/Cabinets/VentesEtAchats*', 'tests/Browser/Cabinet/VentesEtAchats*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, 'commun/isolation-espace-de-la-societe'), lots=['L49', 'L56']),
    dict(id='cabinet/recettes-et-depenses', titre='Recettes et dépenses',
         boutons=[onglet('Recettes et dépenses', 'Équipe d’un dossier au régime de la déclaration contrôlée')],
         description="Livre des recettes et dépenses d'un dossier BNC au régime de la déclaration contrôlée, outil du cabinet.",
         paths=['app/Filament/Cabinet/**/Dossier/RecettesEtDepenses*', 'app/Domain/Production/**/RecetteDepense*',
                'tests/Feature/Production/RecettesEtDepenses*', 'tests/Browser/Cabinet/RecettesEtDepenses*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, CALCULS), lots=['L76']),
    dict(id='cabinet/declaration', titre='Déclaration',
         boutons=[onglet('Déclaration', 'Équipe d’un dossier au régime de la déclaration contrôlée (la maquette dit « Déclaration 2035 »)')],
         description="Déclaration 2035 d'un dossier BNC : préparation, dépôt noté et livrables d'un client non lié.",
         paths=['app/Filament/Cabinet/**/Dossier/Declaration*', 'app/Domain/Production/**/Declaration2035*',
                'tests/Feature/Production/Declaration2035*', 'tests/Browser/Cabinet/Declaration*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, CALCULS, VERSIONS), lots=['L66', 'L76']),
    dict(id='cabinet/banque', titre='Banque',
         boutons=[onglet('Banque', EQUIPE_DOSSIER + ' ; en « Tenue dans PILIQI », la banque de la société sous le partage « banque en lecture seule »')],
         description="Banque du dossier : relevés, opérations à affecter, règles d'affectation du dossier et rapprochement.",
         paths=['app/Filament/Cabinet/**/Dossier/Banque*', 'app/Domain/Production/**/Banque*', 'app/Domain/Production/**/Rapprochement*',
                'tests/Feature/Production/Banque*', 'tests/Browser/Cabinet/Banque*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L57']),
    dict(id='cabinet/ecritures', titre='Écritures',
         boutons=[onglet('Écritures', EQUIPE_DOSSIER)],
         description="Écritures du dossier : brouillards, saisie, écriture depuis un modèle, écriture de paie, mois figés, extournes et remise du FEC.",
         paths=['app/Filament/Cabinet/**/Dossier/Ecritures*', 'app/Domain/Comptabilite/**/Ecriture*', 'app/Domain/Production/**/Fec*',
                'tests/Feature/Production/Ecriture*', 'tests/Browser/Cabinet/Ecritures*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L53', 'L55', 'L65']),
    dict(id='cabinet/comptes', titre='Comptes',
         boutons=[onglet('Comptes', EQUIPE_DOSSIER)],
         description="Comptes du dossier tenu par le cabinet : grand livre, balance, clients et fournisseurs, lettrage, balance âgée et éditions.",
         paths=['app/Filament/Cabinet/**/Dossier/Comptes*', 'app/Domain/Comptabilite/**/GrandLivre*',
                'app/Domain/Comptabilite/**/Balance*', 'app/Domain/Comptabilite/**/Lettrage*', 'app/Domain/Production/**/Edition*',
                'tests/Feature/Production/Comptes*', 'tests/Browser/Cabinet/Comptes*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, VERSIONS), lots=['L54', 'L58', 'L59']),
    dict(id='cabinet/controles', titre='Contrôles',
         boutons=[onglet('Contrôles', EQUIPE_DOSSIER + ' ; visas selon le niveau de chaque rôle')],
         description="Contrôles et révision du dossier : seuil de signification, feuilles maîtresses, visas, et étapes de la clôture de l'exercice.",
         paths=['app/Filament/Cabinet/**/Dossier/Controles*', 'app/Domain/Production/**/Revision*', 'app/Domain/Production/**/FeuilleMaitresse*',
                'app/Domain/Production/**/Cloture*', 'tests/Feature/Production/Revision*', 'tests/Feature/Production/Cloture*',
                'tests/Browser/Cabinet/Controles*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, METHODES, REPET), lots=['L62', 'L63', 'L64']),
    dict(id='cabinet/paie-et-dsn', titre='Paie et DSN',
         boutons=[onglet('Paie et DSN', 'Gestionnaire de paie et signataire du dossier dont la lettre de mission prévoit la paie')],
         description="Paie et DSN du dossier : journaux de paie déposés, écriture de paie, DSN à déposer et dépôts notés.",
         paths=['app/Domain/Paie/**', 'app/Filament/Cabinet/**/Dossier/PaieEtDsn*', 'tests/Feature/Paie/**', 'tests/Browser/Cabinet/PaieEtDsn*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, VERSIONS), lots=['L71']),
    dict(id='cabinet/conseil-et-is', titre='Conseil et IS',
         boutons=[onglet('Conseil et IS', 'Équipe du dossier dont la lettre de mission prévoit le conseil ; remise par le chef de mission ou le signataire')],
         description="Estimation de l'impôt sur les sociétés et de ses acomptes, liasse et dépôt noté, livrables de fin d'exercice (plaquette, attestation), notes de conseil.",
         paths=['app/Domain/Conseil/**', 'app/Filament/Cabinet/**/Dossier/ConseilEtIs*', 'app/Domain/Production/**/Liasse*',
                'app/Domain/Production/**/Livrable*', 'tests/Feature/Conseil/**', 'tests/Browser/Cabinet/ConseilEtIs*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, CALCULS, VERSIONS), lots=['L66', 'L67', 'L73', 'L75', 'L77']),
    dict(id='cabinet/mission', titre='Mission',
         boutons=[onglet('Mission', 'Signataire et chef de mission (lettre, temps et rentabilité) ; chaque membre pour son temps'),
                  {'libelle': 'Lettre de mission', 'sorte': 'onglet du dossier', 'comptes': 'Chef de mission et signataire du dossier pendant sa mise en place'}],
         description="Mission du dossier : lettre de mission et ses versions, signature, dépôt hors de PILIQI, missions qui ouvrent les onglets, temps passé et budget.",
         paths=['app/Filament/Cabinet/**/Dossier/Mission*', 'app/Domain/Production/**/LettreDeMission*', 'app/Domain/Production/**/Mission*',
                'tests/Feature/Production/LettreDeMission*', 'tests/Browser/Cabinet/Mission*'],
         communs=communs(EQUIPE, DOSSIERS, METHODES, REPET), lots=['L47', 'L69']),
]

ids_parties = {p['id'] for p in PARTIES}
for nouvelle in vient:
    if nouvelle.startswith('cabinet/') and nouvelle not in ids_parties:
        raise SystemExit(f'partie sans fiche : {nouvelle}')
for p in PARTIES:
    p['espace'] = 'cabinet'
    p['vient_de'] = sorted(vient.get(p['id'], set()))
    if not p['vient_de']:
        raise SystemExit(f"partie sans origine : {p['id']}")

ordre = ['id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots']
PARTIES = [{k: p[k] for k in ordre} for p in PARTIES]


def taille(partie):
    return sum(len(l['texte']) + 1 for l in lignes_cab if aff_l[l['id']] == partie)


COMMUNS = [
    {'id': EQUIPE,
     'sujet': "Équipe du cabinet : comptes des membres, double authentification, qualités et leur vérification, responsable du dispositif anti-blanchiment, rôles d'un dossier, signataire valable, dossier sans signataire, ce que chaque rôle ouvre, vigilance d'un dossier, méthodes réglées par le propriétaire, Journal des dossiers, retrait d'un membre et transmission de la propriété (equipe-du-cabinet.md:15 et toutes ses sous-puces)",
     'vient_de': sorted(vient[EQUIPE]),
     'paths': ['app/Domain/Cabinets/**', 'app/Domain/Authorization/**', 'app/Filament/Cabinet/**', 'app/Policies/*Dossier*Policy.php',
               'tests/Feature/Cabinets/**', 'tests/Browser/Cabinet/**'],
     'taille_estimee': taille(EQUIPE)},
    {'id': DOSSIERS,
     'sujet': "Dossiers du cabinet : création par SIREN, états d'un dossier, établissement de facturation, lettre de mission d'un dossier, uuid, fin du lien, sous-traitance, conservation, production du cabinet et vue miroir (equipe-du-cabinet.md:59 et ses sous-puces, cabinet-hors-des-etablissements.md:39-40)",
     'vient_de': sorted(vient[DOSSIERS]),
     'paths': ['app/Domain/Cabinets/**', 'app/Domain/Production/**', 'app/Filament/Cabinet/**', 'database/migrations/*_dossiers_cabinet_table.php',
               'tests/Feature/Cabinets/**', 'tests/Feature/Production/**', 'tests/Browser/Cabinet/**'],
     'taille_estimee': taille(DOSSIERS)},
    {'id': METHODES,
     'sujet': "Méthodes du cabinet : règles communes (propriétaire seul, versions datées en ajout seul, rien d'enregistré ne change), modèles d'écritures, règles d'affectation du cabinet et du dossier, réglage des cycles de révision et seuils, modèles de lettres de mission et préparation d'une lettre (methodes-du-cabinet.md:15-37 et 56-61) ; réglées sur la page « Méthodes du cabinet », appliquées dans « Banque », « Écritures », « Contrôles » et « Mission »",
     'vient_de': sorted(vient[METHODES]),
     'paths': ['app/Domain/Production/**', 'app/Filament/Cabinet/Pages/MethodesDuCabinet*', 'app/Filament/Cabinet/**/Dossier/**',
               'tests/Feature/Production/**', 'tests/Browser/Cabinet/**'],
     'taille_estimee': taille(METHODES)},
    {'id': COMPTA,
     'sujet': "Comptabilité d'un dossier du cabinet : tenue, même code que la société, plan standard, mois figés, compte auxiliaire, conservation, « Tenue par mon cabinet », FEC d'un dossier et livrables de fin d'exercice (production-comptable-du-cabinet.md:15-26 et 35-39, cabinet-hors-des-etablissements.md:42)",
     'vient_de': sorted(vient[COMPTA]),
     'paths': ['app/Domain/Comptabilite/**', 'app/Domain/Production/**', 'app/Filament/Cabinet/**/Dossier/**',
               'tests/Feature/Production/**', 'tests/Browser/Cabinet/**'],
     'taille_estimee': taille(COMPTA)},
]

AUTRES = [
    {'bouton': 'Charges (onglet du dossier, espace du cabinet)', 'partie': 'societe/charges',
     'raison': "L'onglet « Charges » du dossier est la même page que « Charges » de l'espace de la société, sur ses données (charges-et-tva.md) ; ses 24 écrans du cabinet y sont réaffectés."},
    {'bouton': 'TVA (onglet du dossier, espace du cabinet)', 'partie': 'societe/tva',
     'raison': "La page « TVA » et la CA3 que prépare le cabinet lié vivent dans la société (declaration-de-tva.md, « Page « TVA » », « Déclaration de TVA (CA3) ») ; ses 26 écrans du cabinet y sont réaffectés, dossier non lié compris (CA3 notée)."},
    {'bouton': 'Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet), et ses sous-onglets', 'partie': 'societe/ecritures',
     'raison': "En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société dans son grand livre (cabinet-hors-des-etablissements.md:40, :44) : l'onglet « Comptabilité » remplace « Écritures » et « Comptes » et ouvre les pages de la société, « Écritures » d'abord, puis Grand livre, Balance, Lettrage, Immobilisations, Travaux d'inventaire, Clôture, Comptes annuels et liasse, Fichier des écritures, chacune partie de la société du même nom. Ses 13 écrans du cabinet (sous-onglet « Écritures » actif, et les états lien insuffisant, lien terminé, double authentification, exercice clos) vont à societe/ecritures, qui décrit la vue du cabinet et ses droits."},
    {'bouton': 'Télécharger les documents (menu de l’espace du cabinet)', 'partie': 'etablissement/telecharger-les-documents',
     'raison': "Même préparation du téléchargement des documents par période ; dans le cabinet, la page ne montre que les dossiers où les rôles du compte l'ouvrent et les clients qui l'accordent (equipe-du-cabinet.md:43, ecrans.md)."},
    {'bouton': 'Données personnelles (menu de l’espace du cabinet)', 'partie': 'societe/donnees-personnelles',
     'raison': "Les données personnelles du cabinet sont celles de sa société ; la page se montre dans l'espace du cabinet à son propriétaire (tableau-de-bord.md:91)."},
    {'bouton': 'Abonnement (menu de l’espace du cabinet)', 'partie': 'societe/abonnement',
     'raison': "L'abonnement d'un cabinet suit sa formule comme celui de toute société (cabinets.md:97) ; la page se montre dans l'espace du cabinet à son propriétaire."},
    {'bouton': 'Assistance de PILIQI (menu de l’espace du cabinet)', 'partie': 'societe/assistance',
     'raison': "Même page d'assistance que celle de la société (N25.2, N25.19), au propriétaire du cabinet."},
    {'bouton': 'Veille et mises à jour (menu de l’espace du cabinet, et le lien « Règles fiscales 2027.4 » au pied du menu)', 'partie': 'commun/veille-et-mises-a-jour',
     'raison': "Même page des versions des règles fiscales dans tous les espaces (E3.4, F3.10 à F3.13, N3.9) ; ses règles sont au fichier commun commun/versions-des-regles-fiscales."},
    {'bouton': 'Ouvrir l’administration de la société (bloc « Votre société » de l’accueil)', 'partie': 'societe/tableau-de-bord',
     'raison': "Mène à l'espace de la société du cabinet, dans le même onglet (tableau-de-bord.md:90)."},
]

ecrans_out = []
for e in ecrans_anciens:
    a = e['ancienne']
    if a in coupees or not cibles.get(a):
        ecrans_out.append({'chemin': e['chemin'], 'partie': aff_e[e['chemin']]})
regles_out = []
for l in lignes_cab:
    if l['partie_etude'] in coupees:
        regles_out.append({'id': l['id'], 'partie': aff_l[l['id']]})

REMARQUES = [
    "Une partie par bouton : chaque entrée du menu de l'espace du cabinet et chaque onglet du dossier ; deux boutons qui ouvrent les mêmes données forment une partie (« Messagerie » et l'onglet « Échanges » ; le menu « Juridique » et l'onglet « Juridique » ; « Nouveau dossier » et la page « Mise en place » ; « Fiche » et « Fiche du dossier » ; « Mission » et « Lettre de mission »). Les étapes de la mise en place qui ouvrent des données à elles sont des parties : « Vérifier l’identité » (cabinet/identification-du-client), « Préparer le bilan d’ouverture » (cabinet/bilan-d-ouverture), « Inviter le client » (cabinet/inviter-le-client) ; l'étape « Lettre de mission » ouvre cabinet/mission ; « Mandats et accès » se coche sur la page « Mise en place » ; l'étape « Banque » n'a pas de bouton.",
    "Charges et TVA : l'ancienne partie cabinet/charges-et-tva (50 écrans, aucune règle) n'a aucune suite dans l'espace du cabinet ; ses 50 écrans sont réaffectés un à un dans « ecrans » à societe/charges (24) et societe/tva (26). Le groupe de la société peut ajouter cabinet/charges-et-tva à leur vient_de ; sinon la porte signalera « ancienne partie sans suite », sans écran perdu.",
    "Sous-puces : chaque sous-puce de niveau 4 ou plus suit sa ligne mère. Les blocs entiers du cabinet restent ensemble : equipe-du-cabinet.md:15-58 (commun/equipe-du-cabinet), :59-77 (commun/dossiers-du-cabinet), methodes-du-cabinet.md:15-37 et :56-61 (commun/methodes-du-cabinet), :38-55 (cabinet/controles), production-comptable-du-cabinet.md:15-22 et :23-25 (commun/comptabilite-du-dossier), echanges-cabinet-client.md:15-29 (cabinet/echanges), missions-du-cabinet.md:15-17, :43-45, :46-47.",
    "Chapeaux partagés avec d'autres groupes : cabinets.md:18 (ses sous-puces vont au cabinet, à societe/mon-cabinet, societe/expert-comptable-declare, societe/abonnement et commun/ecrans-et-gestes) et cabinet-hors-des-etablissements.md:15 (ses sous-puces vont au cabinet et à la société) gardent le partage de l'étude, bouton par bouton : un seul groupe ne peut pas les réunir sans prendre les lignes d'un autre. De même missions-du-cabinet.md:24 et :33 (société) sous :19 et :32 (cabinet), et les lignes du cabinet sous une mère d'un autre groupe : emails-audit-fichiers.md:34 et :44, facture-electronique.md:28, tableau-de-bord.md:50-51. La porte les signale ; voir « doutes ».",
    "Invitations : l'envoi (« Inviter le client », étape de la mise en place, ou « Inviter sur PILIQI » du dossier d'un client non lié), ses tables (invitations_cabinet, invitations_cabinet_etablissements) et ses règles (cabinets.md:44, :47-54, :96) vont à cabinet/inviter-le-client ; la liste des invitations envoyées, leur expiration et leur retrait (cabinets.md:43, :45-46) restent à cabinet/dossiers, qui les lit.",
    "Fin du lien : le bouton « Mettre fin au lien » est sur l'onglet « Fiche » ; la fenêtre et les pages du dossier au lien terminé vont à cabinet/fiche. Ses règles sont du côté de la société (cabinets.md:68-72) et dans commun/dossiers-du-cabinet (equipe-du-cabinet.md:72).",
    "Clôture : l'ancienne partie cabinet/cloture se partage par l'onglet actif de chaque écran : étapes de la clôture et visa du niveau 3 à cabinet/controles, remise du FEC à cabinet/ecritures, pages de l'onglet « Comptabilité » (Tenue dans PILIQI) à societe/ecritures ; ses règles (FEC d'un dossier, livrables) vont à commun/comptabilite-du-dossier, lues aussi par cabinet/conseil-et-is et cabinet/declaration.",
    "« Stock et occasions » : onglet retiré du dossier (R14.3-stock-et-occasions-retire, qui reste à cabinet/ventes-et-achats) ; aucune partie. Des barres de la maquette le montrent encore (14 + 12 + 2 + 1 + 1 pages).",
    "La barre « mir » (le dossier vu par le cabinet, côté société) et le sous-menu « Cabinet comptable » de la société sont de l'espace de la société.",
    "missions-du-cabinet.md:15 (ligne changée) reste à cabinet/mission, réaffectée explicitement puisque l'ancienne partie cabinet/mission est coupée ; elle règle la barre d'onglets de chaque dossier selon ses missions.",
    "Écrans du cabinet qui montrent une page de la société (N24.2 moyen de paiement, N25.20 opposition) restent à cabinet/accueil, d'où l'« À faire » les ouvre.",
    "Banque : l'onglet reste au cabinet (relevés importés, règles du dossier, rapprochement, L57) ; son état « Tenue dans PILIQI » (R16.4-banque-tenue-dans-piliqi) montre la banque de la société sous le partage « banque en lecture seule » et reste ici comme état de l'onglet.",
    "Les identifiants societe/charges, societe/tva, societe/ecritures, societe/donnees-personnelles, societe/abonnement, societe/assistance, societe/tableau-de-bord et etablissement/telecharger-les-documents sont pris du libellé de leur bouton ; ils doivent être ceux des groupes de la société et de l'établissement.",
]

sortie = {
    'groupe': 'cabinet',
    'parties': PARTIES,
    'parties_d_autres_espaces': AUTRES,
    'communs_proposes': COMMUNS,
    'ecrans': ecrans_out,
    'regles': regles_out,
    'remarques': REMARQUES,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(sortie, f, ensure_ascii=False, indent=1)
    f.write('\n')

print('parties', len(PARTIES), 'communs', len(COMMUNS))
print('anciennes coupées', sorted(coupees))
print('écrans réaffectés', len(ecrans_out), 'lignes réaffectées', len(regles_out))
for p in PARTIES:
    ne = sum(1 for e in ecrans_anciens if aff_e[e['chemin']] == p['id'])
    nl = sum(1 for l in lignes_cab if aff_l[l['id']] == p['id'])
    print(f"  {p['id']:36} écrans {ne:3}  lignes {nl:3}  taille {taille(p['id']):6}  vient_de {p['vient_de']}")
for c in COMMUNS:
    print(f"  {c['id']:36} taille {c['taille_estimee']:6}  vient_de {c['vient_de']}")
for s in ('societe/charges', 'societe/tva', 'societe/ecritures'):
    print(' ', s, sum(1 for e in ecrans_anciens if aff_e[e['chemin']] == s))
