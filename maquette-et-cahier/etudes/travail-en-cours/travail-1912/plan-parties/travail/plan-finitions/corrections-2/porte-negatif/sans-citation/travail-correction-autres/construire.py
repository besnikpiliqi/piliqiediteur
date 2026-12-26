"""Construit decoupage/autres.json : acces, editeur, site public et fichiers communs (version corrigée après la
relecture adversariale).

Lit les relevés (lignes-regles.tsv, ecrans-par-partie.tsv), applique les décisions de découpage écrites ci-dessous,
liste chaque écran et chaque ligne des anciennes parties coupées, puis écrit le fichier. La sortie se choisit par le
premier argument (par défaut decoupage/autres.json).
"""
import csv
import json
import re
import sys
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
SORTIE = sys.argv[1] if len(sys.argv) > 1 else f'{P}/decoupage/autres.json'

lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
texte = {l['id']: l['texte'] for l in lignes}
ancienne_r = {l['id']: l['partie_etude'] for l in lignes}
ancienne_e = {e['chemin']: e['partie proposée'] for e in ecrans}
MIENNE = ('acces/', 'editeur/', 'site-public/', 'commun:', 'commun/')

# ---------------------------------------------------------------- communs utilisés par les parties
BASE = ['commun/isolation', 'commun/developpement-et-securite', 'commun/ecrans-et-gestes',
        'commun/vitesse-et-tables-de-totaux', 'commun/emails-audit-et-fichiers', 'commun/outillage',
        'commun/organisation']
ESP = 'commun/espace-de-l-editeur'
OUV = 'commun/ouvertures-de-l-editeur'
SPC = 'commun/site-public'
DFA = 'commun/double-authentification'
CGU = 'commun/conditions-generales'
CDV = 'commun/calcul-des-ventes'  # fichier commun du groupe de l'établissement, où commun/calculs se fond


def communs(*plus):
    return BASE + [c for c in plus if c not in BASE]


def communs_ed(*plus):
    """Chaque partie de l'espace de l'éditeur lit les règles de tout cet espace."""
    return communs(ESP, *plus)


def globs(*noms):
    """Les deux formes des en-têtes de règles : fichier dont le nom porte le mot, et dossier qui le porte."""
    corps = ','.join(noms)
    motif = '{' + corps + '}' if len(noms) > 1 else corps
    return [f'**/*{motif}*', f'**/*{motif}*/**']


def migrations(*tables):
    """La migration de création de chaque table : forme du code existant (« …_create_<table>_table.php ») et forme
    des consignes (« *_<table>.php »)."""
    sortie = []
    for t in tables:
        sortie += [f'database/migrations/*_create_{t}_table.php', f'database/migrations/*_{t}.php']
    return sortie


def entete(fichier):
    """Les chemins (paths) de l'en-tête d'un fichier de règles."""
    lignes_f = open(f'/home/user/piliqiediteur/.claude/rules/{fichier}', encoding='utf-8').read().split('\n')
    sortie = []
    for k, t in enumerate(lignes_f):
        if k == 0:
            continue
        if t.startswith('---'):
            break
        m = re.match(r'\s*- "(.*)"\s*$', t)
        if m:
            sortie.append(m.group(1))
    return sortie


def union(*listes):
    vu = []
    for l in listes:
        for x in l:
            if x not in vu:
                vu.append(x)
    return vu


SITE = [SPC, 'commun/developpement-et-securite', 'commun/ecrans-et-gestes', 'commun/outillage', 'commun/organisation']

# ---------------------------------------------------------------- parties
TOUS_COMPTES = ('propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, '
                'membres du cabinet')
OA = 'administrateur de l’éditeur, opérateur'

# Pages du site public (absentes du relevé des écrans) : chemin, partie. SP12 n'a pas de partie (décidé : ni page ni
# lien « État du service », outillage.md:79-80, L110, S264).
PAGES_SP = [
    ('en-cours/site-public/SP1-accueil.html', 'site-public/accueil'),
    ('en-cours/site-public/SP2-ce-que-fait-piliqi.html', 'site-public/ce-que-fait-piliqi'),
    ('en-cours/site-public/SP3-facture-electronique.html', 'site-public/facture-electronique'),
    ('en-cours/site-public/SP4-caisse-securisee.html', 'site-public/caisse-securisee'),
    ('en-cours/site-public/SP5-pour-votre-activite.html', 'site-public/pour-votre-activite'),
    ('en-cours/site-public/SP6-cabinets.html', 'site-public/cabinets'),
    ('en-cours/site-public/SP7-securite-et-donnees.html', 'site-public/securite-et-donnees'),
    ('en-cours/site-public/SP8-abonnements.html', 'site-public/abonnements'),
    ('en-cours/site-public/SP9-commencer.html', 'site-public/commencer'),
    ('en-cours/site-public/SP10-aide-et-contact.html', 'site-public/aide-et-contact'),
    ('en-cours/site-public/SP11-demonstration.html', 'site-public/demonstration'),
    ('en-cours/site-public/SP13-avec-votre-comptable.html', 'site-public/avec-votre-comptable'),
    ('en-cours/site-public/SP14-aide.html', 'site-public/aide'),
    ('en-cours/site-public/SP14-aide-page-introuvable.html', 'site-public/aide'),
    ('en-cours/site-public/SP14-aide-recherche-sans-reponse.html', 'site-public/aide'),
    ('en-cours/site-public/SP15-aide-emettre-les-factures-repetees.html', 'site-public/aide'),
    ('en-cours/site-public/SP16-aide-enregistrer-un-paiement-recu.html', 'site-public/aide'),
]
SP12 = 'en-cours/site-public/SP12-etat-du-service.html'


def page_texte(code, titre, chemin, propre):
    """Description d'une page de texte du site public."""
    return (f'Page publique {code} « {titre} » ({chemin}, absente du relevé des écrans) : texte seul, sans donnée ni '
            f'table, rédigé depuis cahier/9-site-public/ (idées de la page : en-cours/site-public/LISEZMOI.md) ; '
            f'{propre} Aucune ligne de règle à elle : ses règles sont dans commun/site-public (nouveau-piliqi.md:27, '
            f'37-40) et commun/outillage (outillage.md:74, phrase de Scaleway).')


parties = [
    # ------------------------------------------------------------ accès
    dict(id='acces/inscription', titre='Inscription d’une société', espace='acces',
         boutons=[
             dict(libelle='Inscrire ma société', sorte='page publique', comptes='visiteur (site public, page de connexion)'),
             dict(libelle='Lien d’inscription reçu par e-mail (/inscription/{jeton})', sorte='page hors menu',
                  comptes='futur propriétaire'),
             dict(libelle='Inscription close (page seule d’un compte d’une inscription close)', sorte='page hors menu',
                  comptes='propriétaire d’une inscription close'),
         ],
         description=('Demande du lien (SIREN, type d’activité, adresse et mot de passe du propriétaire, deux cases '
                      'des conditions générales et de la politique de confidentialité, anti-robot), refus d’après le '
                      'répertoire Sirene, lien valable 24 heures, page du lien (établissements, NIC, vente, '
                      'confirmation, courriers), création de la société et de son propriétaire, accusé de réception, '
                      'clôture de l’inscription et page « Inscription close » avec son menu du compte. Tables : '
                      'demandes_inscription, codes_confirmation ; crée societes, etablissements, users du propriétaire. '
                      'Les règles des conditions générales (comptes-et-equipe.md:21-25) sont dans '
                      'commun/conditions-generales ; leurs versions et leurs acceptations n’ont pas encore de table '
                      'dans cahier/2 (remarques, « Points ouverts — acces/inscription »). L’inscription par le lien '
                      'd’invitation d’un cabinet (comptes-et-equipe.md:30) est dans societe/cabinet-comptable, qui a '
                      'ses écrans N13.5 ; la saisie du code du courrier (K1–K6) est dans societe/verification. '
                      'E-mails : EM01 (lien), EM02 (accusé), EM07 (clôture).'),
         communs=communs('commun/conservation', 'commun/demandes-repetees', CGU),
         lots=['L09', 'L46', 'L48', 'L04']),
    dict(id='acces/connexion', titre='Connexion, double authentification et accès perdu', espace='acces',
         boutons=[
             dict(libelle='Se connecter', sorte='page publique', comptes=TOUS_COMPTES),
             dict(libelle='Mot de passe oublié', sorte='page hors menu', comptes='propriétaire, expert-comptable déclaré'),
             dict(libelle='Double authentification à la connexion (code, code de secours, appareil de confiance, '
                           'mise en service exigée)', sorte='étape', comptes=TOUS_COMPTES),
             dict(libelle='Premier mot de passe et nouveau mot de passe imposé', sorte='étape', comptes=TOUS_COMPTES),
             dict(libelle='Les conditions générales changent', sorte='étape', comptes='propriétaire'),
             dict(libelle='Confirmez avec la double authentification (geste sensible)', sorte='étape',
                  comptes=TOUS_COMPTES),
             dict(libelle='Déconnexion (menu du compte des trois espaces)', sorte='entrée de menu', comptes=TOUS_COMPTES),
         ],
         description=('Identifiant de 8 chiffres, connexion (adresse ou identifiant), essais manqués, sessions et leur '
                      'durée, « Rester connecté », écrans de la double authentification à la connexion (code, code de '
                      'secours, mise en service à la première connexion, rappel du secret professionnel d’un membre du '
                      'cabinet, code redemandé pour un geste sensible), premier mot de passe, mot de passe oublié, '
                      'accès perdu et redonné, alertes de sécurité (e-mails EM04, EM05, EM08 à EM10e), nouvelle version '
                      'des conditions générales acceptée à la connexion (C6), fin de session (C1). Tables : sessions, '
                      'doubles_authentifications, codes_de_secours, password_reset_tokens, identifiants (et les colonnes '
                      'de connexion de users). Les règles de la double authentification (connexion-et-securite.md:33-47) '
                      'sont dans commun/double-authentification, celles des conditions générales dans '
                      'commun/conditions-generales ; la connexion des opérateurs de l’éditeur est dans editeur/connexion, '
                      'la récupération de l’accès du propriétaire dans editeur/recuperations.'),
         communs=communs('commun/conservation', 'commun/demandes-repetees', DFA, CGU),
         lots=['L07', 'L04', 'L08', 'L87']),
    dict(id='acces/profil', titre='Votre profil', espace='acces',
         boutons=[
             dict(libelle='Votre profil', sorte='entrée de menu', comptes=TOUS_COMPTES + ' (menu du compte)'),
             dict(libelle='Vos appareils et connexions', sorte='sous-menu', comptes=TOUS_COMPTES),
             dict(libelle='Télécharger mes données', sorte='sous-menu', comptes=TOUS_COMPTES),
         ],
         description=('Nom, adresse e-mail (confirmation de la nouvelle adresse, e-mails EM03 et EM03b) et mot de '
                      'passe, gestion de la double authentification depuis le profil (P5 à P8, P13, P14, fenêtres N2 : '
                      'mise en service, changement d’application, nouveaux codes de secours, désactivation, dont les '
                      'règles sont dans commun/double-authentification), postes reconnus en lecture, appareils et '
                      'connexions, « Télécharger mes données » du compte. « Mes véhicules » et la page « Postes '
                      'reconnus » sont dans d’autres parties (parties_d_autres_espaces) ; le profil d’un opérateur de '
                      'l’éditeur est dans editeur/profil.'),
         communs=communs('commun/conservation', 'commun/demandes-repetees', DFA),
         lots=['L07', 'L80']),
    # ------------------------------------------------------------ éditeur
    dict(id='editeur/tableau-de-bord', titre='Tableau de bord de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Tableau de bord', sorte='entrée de menu', comptes=OA)],
         description=('Page d’arrivée de l’espace de l’éditeur : ce qui attend (gestes à approuver, procédures, '
                      'récupérations, ouvertures demandées, alertes), vue selon le rôle (N25.2). Aucune table à elle : '
                      'elle lit les tables des autres parties de l’éditeur, par la lecture permise de '
                      'administration-de-l-editeur.md:91 ; les règles de tout l’espace (l. 14, 18, 75, et la loi S167, '
                      'lois-a-relire.md:185, 187) sont dans commun/espace-de-l-editeur.'),
         communs=communs_ed(),
         lots=['L84']),
    dict(id='editeur/societes', titre='Sociétés, fiche d’une société et suspension par l’éditeur', espace='editeur',
         boutons=[
             dict(libelle='Sociétés', sorte='entrée de menu', comptes=OA),
             dict(libelle='Fiche d’une société (Établissements, Comptes, Abonnement, Ouvertures, Procédures, '
                           'Vérification)', sorte='sous-menu', comptes=OA),
             dict(libelle='Suspendre ou lever une suspension (société ou établissement)', sorte='page hors menu',
                  comptes=OA + ' (geste à deux)'),
             dict(libelle='Écrire une formule propre à une société', sorte='page hors menu', comptes=OA + ' (geste à deux)'),
         ],
         description=('Recherche des sociétés (SIREN, SIRET, dénomination, adresse du propriétaire), fiche d’une '
                      'société, de ses établissements, de ses comptes et de son abonnement (N25.4, N25.21) sans donnée '
                      'd’activité, mise en demeure, suspension et levée par l’éditeur (e-mails EM25.8 et EM25.9), '
                      'formule propre à une société. Table : suspensions_societe ; lectures permises des lignes 87-88. '
                      'Ce que montre la fiche hors d’une ouverture est dans commun/ouvertures-de-l-editeur (l. 46), '
                      'ce qu’elle montre de l’abonnement dans commun/espace-de-l-editeur (l. 97) ; les formulaires des '
                      'procédures ouverts depuis la fiche sont dans editeur/a-traiter.'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation', OUV),
         lots=['L84', 'L83']),
    dict(id='editeur/a-traiter', titre='À traiter : gestes à deux et procédures de l’éditeur', espace='editeur',
         boutons=[
             dict(libelle='À traiter', sorte='entrée de menu', comptes=OA),
             dict(libelle='Les procédures de l’éditeur (chaque formulaire de procédure)', sorte='sous-menu',
                  comptes=OA),
             dict(libelle='Geste à deux : préparer, approuver, refuser', sorte='page hors menu',
                  comptes=OA + ', compte limité à l’approbation'),
         ],
         description=('File « À traiter », gestes à deux personnes (liste, préparation, approbation, refus, échéance '
                      'de 24 heures), procédures à l’écran reprises des commandes editeur:* (clôture d’une '
                      'inscription, pièces, courriers, révocation, SIREN, SIRET, Ordre, fin d’exercice, cession, ticket '
                      'Z, territoire, référentiel) et leurs modèles (N25.6, N25.8, e-mails EM25.10). Tables : '
                      'gestes_a_deux, actions_traitees_editeur. Les règles des gestes à deux (l. 30-35) et des '
                      'procédures à l’écran (l. 61-66), qui valent pour plusieurs parties, sont dans '
                      'commun/espace-de-l-editeur ; la partie tient la lecture permise de la l. 89.'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation', CDV, OUV),
         lots=['L84', 'L107']),
    dict(id='editeur/recuperations', titre='Récupération de l’accès du propriétaire et transfert forcé',
         espace='editeur',
         boutons=[
             dict(libelle='Récupérations', sorte='entrée de menu', comptes=OA),
             dict(libelle='Plus de code : les étapes de la récupération (côté propriétaire)', sorte='page hors menu',
                  comptes='propriétaire'),
             dict(libelle='Je m’oppose (page d’opposition)', sorte='page hors menu',
                  comptes='propriétaire, administrateur de tous les établissements'),
         ],
         description=('Demande reçue depuis « Aide et contact » (le formulaire public E25.5 est dans '
                      'site-public/aide-et-contact, qui l’écrit par l’action de cette partie), pièces, courrier '
                      'recommandé et son code, opposition de sept jours, décision à deux, récupération ou transfert '
                      'forcé par invitation, e-mails EM25 à EM25.7. Tables : demandes_recuperation, '
                      'pieces_demande_recuperation, recuperations_propriete.'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation'),
         lots=['L84']),
    dict(id='editeur/ouvertures', titre='Ouvertures : accès de l’éditeur aux données d’une société', espace='editeur',
         boutons=[
             dict(libelle='Ouvertures', sorte='entrée de menu', comptes=OA),
             dict(libelle='Lecture dans le cadre rouge', sorte='page hors menu', comptes=OA),
         ],
         description=('Ouverture demandée par le propriétaire, pour un incident ou une réquisition, prise, lecture '
                      'seule dans le cadre rouge, pages jamais lues, fin, réquisition cachée ; e-mails EM25.1 à EM25.3. '
                      'Tables : ouvertures_editeur, lectures_ouverture. Ses règles (administration-de-l-editeur.md:40-46 '
                      'et 90) sont dans commun/ouvertures-de-l-editeur, que lisent aussi editeur/societes, '
                      'editeur/a-traiter et la page « Assistance de PILIQI » de la société (societe/assistance).'),
         communs=communs_ed(OUV, 'commun/isolation-espace-de-la-societe', 'commun/demandes-repetees',
                            'commun/conservation'),
         lots=['L84']),
    dict(id='editeur/abonnements', titre='Abonnements et factures de PILIQI', espace='editeur',
         boutons=[dict(libelle='Abonnements', sorte='entrée de menu', comptes=OA)],
         description=('Vue du mois des abonnements, factures et avoirs de PILIQI (« Factures de PILIQI », N25.16), '
                      'virement reçu noté. Tables : factures_editeur, lignes_facture_editeur, paiements_factures_editeur, '
                      'series_factures_editeur, relances_factures_editeur (le reste des abonnements est dans les parties '
                      'de la société). Qui lit ces factures : administration-de-l-editeur.md:97, dans '
                      'commun/espace-de-l-editeur ; le prestataire d’encaissement de l’éditeur reste ouvert (Q24.4).'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation', CDV),
         lots=['L83', 'L84']),
    dict(id='editeur/attestations', titre='Attestations de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Attestations', sorte='entrée de menu', comptes=OA)],
         description=('Attestation par établissement et par version majeure, modèle signé par le représentant légal, '
                      'copie redonnée (N25.15). Tables : attestations_editeur, modeles_attestation_editeur.'),
         communs=communs_ed('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/violations-et-demandes', titre='Violations et demandes transmises', espace='editeur',
         boutons=[dict(libelle='Violations et demandes', sorte='entrée de menu', comptes=OA)],
         description=('Registre des violations de l’éditeur, fiche d’une violation, demandes des personnes '
                      'transmises à une société, avec le formulaire de la procédure « Transmettre une demande d’une '
                      'personne » (N25.8 et N25.17, même geste). Tables : violations_editeur, demandes_personnes. Les '
                      'règles du registre et de la transmission (administration-de-l-editeur.md:65-66) sont dans '
                      'commun/espace-de-l-editeur, avec leur ligne mère « Procédures à l’écran » ; la partie tient la '
                      'l. 98.'),
         communs=communs_ed('commun/conservation', 'commun/demandes-repetees'),
         lots=['L80', 'L84', 'L82']),
    dict(id='editeur/journal-de-l-editeur', titre='Journal de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Journal de l’éditeur', sorte='entrée de menu', comptes=OA)],
         description=('Journal chaîné de chaque acte, durées de conservation, vérification de chaque nuit (N25.12). '
                      'Tables : journal_editeur, tetes_journal_editeur. Les tables du site et les tâches de la nuit de '
                      'l’éditeur (l. 92, 94) sont dans commun/espace-de-l-editeur.'),
         communs=communs_ed('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/operateurs', titre='Opérateurs de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Opérateurs', sorte='entrée de menu', comptes='administrateur de l’éditeur')],
         description=('Comptes d’opérateurs et leurs rôles, invitation de 24 heures (e-mail EM25.12), changement de '
                      'rôle, désactivation, revue trimestrielle, second facteur perdu, adresses IP autorisées, trop de '
                      'gestes graves (N25.14). Table : operateurs_editeur. Les règles des opérateurs (bloc '
                      'administration-de-l-editeur.md:20-29) et de la sécurité de l’espace (l. 72-73) sont dans '
                      'commun/espace-de-l-editeur ; la connexion et la session de l’opérateur sont dans '
                      'editeur/connexion, son profil dans editeur/profil.'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation'),
         lots=['L84', 'L87']),
    dict(id='editeur/connexion', titre='Connexion de l’opérateur', espace='editeur',
         boutons=[
             dict(libelle='Connexion de l’opérateur (sous-domaine de l’éditeur)', sorte='page hors menu',
                  comptes=OA + ', compte limité à l’approbation'),
             dict(libelle='Déconnexion (menu du compte de l’opérateur)', sorte='entrée de menu', comptes=OA),
         ],
         description=('Connexion par identifiant, mot de passe et code de l’application ou clé de sécurité, première '
                      'connexion depuis l’invitation (engagement et avis de journalisation), échec, compte suspendu, '
                      'mot de passe à changer, trop d’essais, session expirée (N25.1), déconnexion (F26.21). Tables : '
                      'sessions_editeur, cles_securite_editeur. Ses règles (administration-de-l-editeur.md:21, 23-26) '
                      'sont dans commun/espace-de-l-editeur, avec le bloc « Opérateurs ».'),
         communs=communs_ed('commun/demandes-repetees', 'commun/conservation'),
         lots=['L84', 'L87']),
    dict(id='editeur/profil', titre='Votre profil (opérateur de l’éditeur)', espace='editeur',
         boutons=[dict(libelle='Votre profil (menu du compte de l’opérateur)', sorte='entrée de menu', comptes=OA)],
         description=('Le profil du compte connecté d’un opérateur ou d’un administrateur de l’éditeur (N26.21-profil), '
                      'sous l’en-tête et le menu de l’espace de l’éditeur. Aucune table à elle : il lit '
                      'operateurs_editeur (editeur/operateurs) et cles_securite_editeur (editeur/connexion) ; ses règles '
                      'sont dans commun/espace-de-l-editeur.'),
         communs=communs_ed('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/journaux-du-systeme', titre='Journaux du système', espace='editeur',
         boutons=[dict(libelle='Journaux du système', sorte='entrée de menu', comptes='administrateur de l’éditeur')],
         description=('Journaux du système, sans donnée personnelle, effacés un an après leur écriture ; page refusée '
                      'à un opérateur simple (N25.13). Table : journaux_systeme. Ses règles (bloc « Statistiques et '
                      'journaux du système », administration-de-l-editeur.md:68-71) sont dans commun/espace-de-l-editeur.'),
         communs=communs_ed('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/statistiques', titre='Statistiques de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Statistiques', sorte='entrée de menu', comptes='administrateur de l’éditeur')],
         description=('Nombres des jours affichés, lus sur totaux_ventes_jour et l’index des états, jamais par société '
                      'ni un montant, « moins de 10 » sous 10 ; page refusée à un opérateur simple (N25.18). Tient la '
                      'lecture permise de la l. 93 ; le bloc « Statistiques et journaux du système » (l. 68-71) est '
                      'dans commun/espace-de-l-editeur.'),
         communs=communs_ed(),
         lots=['L84', 'L91']),
    dict(id='editeur/maintenances', titre='Maintenances', espace='editeur',
         boutons=[
             dict(libelle='Maintenances', sorte='entrée de menu', comptes='administrateur de l’éditeur'),
             dict(libelle='Bandeau d’une maintenance annoncée et page « PILIQI est en maintenance »', sorte='sans bouton',
                  comptes=TOUS_COMPTES + ', visiteurs des pages de connexion'),
         ],
         description=('Annonce (48 heures avant, jamais en journée ouvrée), annulation, intervention urgente, bandeau '
                      'dans les trois espaces et sur les pages de connexion, page pendant la maintenance. Table : '
                      'maintenances.'),
         communs=communs_ed('commun/demandes-repetees'),
         lots=['L84', 'L87']),
    # ------------------------------------------------------------ site public : une partie par page
    dict(id='site-public/accueil', titre='Accueil', espace='site-public',
         boutons=[dict(libelle='Accueil (logo PILIQI)', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP1', 'Accueil', 'en-cours/site-public/SP1-accueil.html',
                                'la phrase de la loi s’y lit en haut (nouveau-piliqi.md:38), avec le fil de PILIQI, les '
                                'prix des quatre formules et les liens vers les autres pages.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/ce-que-fait-piliqi', titre='Ce que fait PILIQI', espace='site-public',
         boutons=[dict(libelle='Ce que fait PILIQI', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP2', 'Ce que fait PILIQI', 'en-cours/site-public/SP2-ce-que-fait-piliqi.html',
                                'elle s’ouvre sur la phrase de la loi et présente chaque fonction reliée aux autres '
                                '(nouveau-piliqi.md:38-39).'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/facture-electronique', titre='Facture électronique', espace='site-public',
         boutons=[dict(libelle='Facture électronique', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP3', 'Facture électronique', 'en-cours/site-public/SP3-facture-electronique.html',
                                'chaque phrase reste vraie selon facture-electronique.md.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/caisse-securisee', titre='Caisse sécurisée', espace='site-public',
         boutons=[dict(libelle='Caisse sécurisée', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP4', 'Caisse sécurisée', 'en-cours/site-public/SP4-caisse-securisee.html',
                                'chaque phrase reste vraie selon caisse-et-clotures.md.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/pour-votre-activite', titre='Pour votre activité', espace='site-public',
         boutons=[dict(libelle='Pour votre activité', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP5', 'Pour votre activité', 'en-cours/site-public/SP5-pour-votre-activite.html',
                                'une seule page, huit sections de métier, sans fonction écartée (nouveau-piliqi.md:41).'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/cabinets', titre='Cabinets d’expertise comptable', espace='site-public',
         boutons=[dict(libelle='Cabinets d’expertise comptable', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP6', 'Cabinets d’expertise comptable', 'en-cours/site-public/SP6-cabinets.html',
                                'chaque phrase reste vraie selon cabinets.md.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/securite-et-donnees', titre='Sécurité et données', espace='site-public',
         boutons=[dict(libelle='Sécurité et données', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP7', 'Sécurité et données', 'en-cours/site-public/SP7-securite-et-donnees.html',
                                'la carte « Après une panne » dit la reprise (outillage.md:78) sans le lien « État du '
                                'service » que l’image montre encore (outillage.md:79-80, L110).'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/commencer', titre='Commencer', espace='site-public',
         boutons=[dict(libelle='Commencer', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP9', 'Commencer', 'en-cours/site-public/SP9-commencer.html',
                                'elle mène à « Inscrire ma société » (acces/inscription) et à la démonstration.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/avec-votre-comptable', titre='Avec votre comptable', espace='site-public',
         boutons=[dict(libelle='Avec votre comptable', sorte='page publique', comptes='visiteur')],
         description=page_texte('SP13', 'Avec votre comptable', 'en-cours/site-public/SP13-avec-votre-comptable.html',
                                'chaque phrase reste vraie selon cabinets.md et cabinet-hors-des-etablissements.md.'),
         communs=SITE, lots=['L110', 'L88']),
    dict(id='site-public/abonnements', titre='Abonnements', espace='site-public',
         boutons=[dict(libelle='Abonnements', sorte='page publique', comptes='visiteur')],
         description=('Page SP8 (en-cours/site-public/SP8-abonnements.html, absente du relevé des écrans) : les '
                      'formules publiques, en vigueur et à venir, lues dans formules_abonnement, jamais une formule '
                      'propre à une société (abonnements.md:95), avec le calculateur « Quelle formule pour vous ? », '
                      'd’affichage seul.'),
         communs=SITE + ['commun/vitesse-et-tables-de-totaux'],
         lots=['L110', 'L83']),
    dict(id='site-public/aide-et-contact', titre='Aide et contact', espace='site-public',
         boutons=[
             dict(libelle='Aide et contact (pied du site public, lien « Aide » des pages de connexion et des e-mails)',
                  sorte='page publique', comptes='visiteur, ' + TOUS_COMPTES),
             dict(libelle='Aide et contact (menu du compte des trois espaces, nouvel onglet ; chaque « Contacter '
                           'l’éditeur »)', sorte='entrée de menu', comptes=TOUS_COMPTES),
             dict(libelle='Faire la demande (formulaire de la récupération ou du transfert)', sorte='page hors menu',
                  comptes='visiteur, propriétaire, représentant légal'),
         ],
         description=('Page publique « Aide et contact » (SP10 : en-cours/site-public/SP10-aide-et-contact.html, absente '
                      'du relevé ; N13 ; E21.5 « Exercer mes droits » ; E25.5-aide-et-contact-demande), adresse e-mail et '
                      'adresse postale de l’éditeur, sans formulaire sur la page ; N13-aide-et-contact-recuperation est '
                      'la même page, sans formulaire, ouverte avec l’objet « Récupération de l’accès du propriétaire ». '
                      'Le formulaire de la demande de récupération ou de transfert est la page à part '
                      'E25.5-aide-et-contact-formulaire, ouverte par « Faire la demande » : il écrit '
                      'demandes_recuperation et pieces_demande_recuperation par l’action de editeur/recuperations. '
                      '« Écrire à l’éditeur » du menu du compte est dans commun/menu-du-compte ; les pages d’aide, dans '
                      'site-public/aide.'),
         communs=SITE + ['commun/emails-audit-et-fichiers', 'commun/isolation', 'commun/conservation'],
         lots=['L108', 'L84']),
    dict(id='site-public/aide', titre='L’aide, geste par geste', espace='site-public',
         boutons=[
             dict(libelle='L’aide, geste par geste (page « Aide et contact »)', sorte='page publique',
                  comptes='visiteur, ' + TOUS_COMPTES),
             dict(libelle='En savoir plus (bulle d’un écran, nouvel onglet)', sorte='page publique',
                  comptes=TOUS_COMPTES),
         ],
         description=('Pages publiques de l’aide, une par geste, rangées comme les menus, avec leur sommaire et leur '
                      'recherche faite dans le navigateur, sans appel au serveur ni traceur : SP14 (sommaire, recherche '
                      'sans réponse, page introuvable), SP15 « Émettre les factures répétées », SP16 « Enregistrer un '
                      'paiement reçu » (en-cours/site-public/SP14-aide.html, SP14-aide-recherche-sans-reponse.html, '
                      'SP14-aide-page-introuvable.html, SP15-aide-emettre-les-factures-repetees.html, '
                      'SP16-aide-enregistrer-un-paiement-recu.html, absentes du relevé des écrans). Aucune table. Ses '
                      'règles (ecrans.md:42-43) sont dans commun/ecrans-et-gestes, sous-points de ecrans.md:24.'),
         communs=SITE,
         lots=['L108']),
    dict(id='site-public/demonstration', titre='Démonstration publique', espace='site-public',
         boutons=[
             dict(libelle='Essayer la démonstration', sorte='page publique', comptes='visiteur'),
             dict(libelle='Démonstration (pied du site public)', sorte='page publique', comptes='visiteur'),
         ],
         description=('La maquette servie en fichier statique sur son propre domaine, données fictives fixes, rien '
                      'envoyé ni gardé, sans l’espace de l’éditeur, et la page SP11 qui la présente '
                      '(en-cours/site-public/SP11-demonstration.html, absente du relevé des écrans) ; L01 retire '
                      'l’ancien site de démonstration (demonstration.md:19).'),
         communs=[SPC, 'commun/organisation', 'commun/outillage', 'commun/ecrans-et-gestes'],
         lots=['L88', 'L80', 'L01', 'L84']),
    dict(id='site-public/mentions-legales', titre='Mentions légales', espace='site-public',
         boutons=[dict(libelle='Mentions légales', sorte='page publique',
                       comptes='visiteur, ' + TOUS_COMPTES + ' (menu du compte, Informations légales)')],
         description='Page des mentions légales (N9), loi n° 2004-575 (lois-a-relire.md:189, 191).',
         communs=SITE,
         lots=['L110', 'L88']),
    dict(id='site-public/politique-de-confidentialite', titre='Politique de confidentialité', espace='site-public',
         boutons=[dict(libelle='Politique de confidentialité', sorte='page publique',
                       comptes='visiteur, ' + TOUS_COMPTES + ' (menu du compte, Informations légales)')],
         description='Politique de confidentialité de l’éditeur (N10, E21.6), délégué à la protection des données.',
         communs=SITE,
         lots=['L110', 'L80']),
    dict(id='site-public/conditions-generales', titre='Conditions générales d’utilisation', espace='site-public',
         boutons=[
             dict(libelle='Conditions générales', sorte='page publique',
                  comptes='visiteur, ' + TOUS_COMPTES + ' (menu du compte, Informations légales)'),
             dict(libelle='Télécharger (PDF) d’une version des conditions générales', sorte='page hors menu',
                  comptes='visiteur, propriétaire'),
         ],
         description=('Texte des conditions générales (N11) et aperçu du PDF de chaque version (N24.9, N2b) ; partie '
                      '« Abonnement » des conditions (abonnements-formules.md:53). Versions et acceptations : '
                      'commun/conditions-generales (comptes-et-equipe.md:21-25).'),
         communs=SITE + [CGU],
         lots=['L110', 'L83', 'L09']),
    dict(id='site-public/cookies-et-traceurs', titre='Cookies et traceurs', espace='site-public',
         boutons=[dict(libelle='Cookies et traceurs', sorte='page publique', comptes='visiteur, ' + TOUS_COMPTES)],
         description='Page « Cookies et traceurs » (N12) : les seuls témoins exemptés de consentement.',
         communs=SITE,
         lots=['L110']),
    dict(id='site-public/sous-traitance', titre='Contrat de sous-traitance et sous-traitants de PILIQI',
         espace='site-public',
         boutons=[dict(libelle='Contrat de sous-traitance et sous-traitants de PILIQI', sorte='page publique',
                       comptes='visiteur, propriétaire')],
         description=('Pages publiques du contrat de sous-traitance (annexe des conditions générales) et de la liste '
                      'des sous-traitants ultérieurs, changement annoncé (N21.10). Table : sous_traitants_ulterieurs.'),
         communs=SITE,
         lots=['L80', 'L110']),
    # ------------------------------------------------------------ cadre commun des trois espaces
    dict(id='commun/menu-du-compte', titre='Menu du compte', espace='commun',
         boutons=[
             dict(libelle='Bouton du compte (initiales, nom et rôle) dans l’en-tête', sorte='sous-menu',
                  comptes=TOUS_COMPTES + ', opérateurs de l’éditeur'),
             dict(libelle='Informations légales', sorte='sous-menu', comptes=TOUS_COMPTES),
             dict(libelle='Écrire à l’éditeur', sorte='entrée de menu', comptes=TOUS_COMPTES),
             dict(libelle='Thème clair ou sombre', sorte='sans bouton', comptes=TOUS_COMPTES + ', ' + OA),
         ],
         description=('Le menu du compte des trois espaces et de l’espace de l’éditeur (E14.1, E26.1, E26.2, F26.20, '
                      'N26.2, N26.8, N26.21, R26.1) : changement d’espace, d’établissement, profil, « Aide et contact » '
                      '(site-public/aide-et-contact, nouvel onglet), informations légales, « Écrire à l’éditeur » '
                      '(messagerie de l’appareil vers l’adresse de « Aide et contact », sujet réduit au nom de la '
                      'société, sans appel au serveur, absente du menu de l’éditeur), thème, déconnexion. Règles : '
                      'ecrans.md:74-79, dans commun/ecrans-et-gestes ; chaque entrée mène à sa partie.'),
         communs=communs(),
         lots=['L06', 'L07', 'L108']),
    dict(id='commun/cloche', titre='Cloche et cartes de notification', espace='commun',
         boutons=[dict(libelle='Notifications (cloche de l’en-tête)', sorte='sous-menu',
                       comptes=TOUS_COMPTES + ', opérateurs de l’éditeur')],
         description=('La cloche des trois espaces et de l’espace de l’éditeur, ses cartes (N26.2, N26.5, N26.8, '
                      'N26.20, N26.21, R26.2). Règles : ecrans.md:48-54, dans commun/ecrans-et-gestes. Table : '
                      'notifications.'),
         communs=communs('commun/conservation'),
         lots=['L08', 'L06']),
    dict(id='commun/recherche', titre='Recherche Ctrl K', espace='commun',
         boutons=[dict(libelle='Rechercher · Ctrl K', sorte='sous-menu',
                       comptes=TOUS_COMPTES + ', opérateurs de l’éditeur')],
         description=('La palette Ctrl K des trois espaces et de l’espace de l’éditeur (E26.11, N26.2, N26.8, '
                      'N26.20, N26.21), qui ne propose que les pages du menu du compte connecté. Règles : ecrans.md:69-70, '
                      'dans commun/ecrans-et-gestes.'),
         communs=communs(),
         lots=['L06']),
    dict(id='commun/coquille-des-ecrans', titre='Coquille des écrans : menu de côté, pages du serveur, impression',
         espace='commun',
         boutons=[
             dict(libelle='Ouvrir le menu (menu de côté selon le rôle)', sorte='sous-menu',
                  comptes=TOUS_COMPTES + ', opérateurs de l’éditeur'),
             dict(libelle='Pages du serveur : page introuvable, erreur du serveur, trop de demandes, connexion perdue',
                  sorte='sans bouton', comptes='tous'),
             dict(libelle='Imprimer une fiche ou une liste', sorte='sans bouton', comptes=TOUS_COMPTES),
         ],
         description=('Les trois panneaux, leur menu de côté selon le rôle (menus de référence REF-1 à REF-14), '
                      'pages du serveur (N23.7, N26.1, N26.3, N26.4) et impression (N26.6). Règles : ecrans.md, dans '
                      'commun/ecrans-et-gestes (l. 30, 70-73, 80-87, 92-105).'),
         communs=communs(),
         lots=['L06']),
    dict(id='commun/veille-et-mises-a-jour', titre='Veille et mises à jour', espace='commun',
         boutons=[
             dict(libelle='Veille et mises à jour', sorte='entrée de menu', comptes='membres du cabinet'),
             dict(libelle='Règles fiscales (version) · Veille et mises à jour, au pied du menu', sorte='entrée de menu',
                  comptes='propriétaire, administrateurs, expert-comptable déclaré, membres du cabinet'),
         ],
         description=('Page des versions des règles fiscales (en vigueur, à venir, rétroactives), dossiers concernés, '
                      'documents à vérifier (E3.4, F3.10-13, N3.4, N3.9). Règles : commun/versions-des-regles-fiscales '
                      '(developpement.md:50-55) et ecrans.md:90-91 (commun/ecrans-et-gestes). Table : '
                      'versions_des_regles.'),
         communs=communs('commun/versions-des-regles-fiscales', 'commun/isolation-cabinets'),
         lots=['L06']),
]
# ---------------------------------------------------------------- chemins des parties
# Domaines prévus (cahier/5, § 2.4) : Tenancy porte aussi l'inscription, le journal d'audit et les notifications ;
# Editeur, Abonnements, Rgpd sont ajoutés par les lots ; Demonstration se retire en L01. Les contrôleurs et les vues
# des pages publiques et de la connexion, et app/Filament/Editeur, ne sont pas nommés par § 2.4 (remarques, « Points
# ouverts ») : leurs chemins sont ceux du code existant (app/Http/Controllers, resources/views/<sujet>) et de L84.
AUTH = ['app/Domain/Tenancy/**', 'app/Models/User.php', 'app/Filament/App/Pages/Auth/**']


def pub(page, classe):
    """Chemins d'une page de texte du site public."""
    return [f'resources/views/site-public/{page}*', f'app/Http/Controllers/SitePublic/{classe}*',
            f'tests/Feature/SitePublic/{classe}*', f'tests/Browser/SitePublic/{classe}*']


CHEMINS = {
    'acces/inscription': union(['app/Domain/Tenancy/**/*Inscription*', 'app/Integrations/Sirene/**', 'routes/web.php',
                                'tests/Feature/Inscription/**', 'tests/Browser/Inscription/**'],
                               globs('Inscription', 'DemandeInscription', 'CodeConfirmation', 'ConditionsGenerales',
                                     'TypeActivite', 'Sirene'),
                               migrations('demandes_inscription', 'codes_confirmation')),
    'acces/connexion': union(AUTH, ['app/Http/Controllers/Auth/**', 'tests/Feature/Connexion/**',
                                    'tests/Browser/Connexion/**'],
                             globs('Connexion', 'MotDePasse', 'Identifiant', 'Session', 'Authentification', 'Secours',
                                   'Appareil', 'AlerteSecurite'),
                             migrations('sessions', 'doubles_authentifications', 'codes_de_secours',
                                        'password_reset_tokens', 'identifiants')),
    'acces/profil': union(AUTH, ['tests/Feature/Profil/**', 'tests/Browser/Profil/**'],
                          globs('Profil', 'NouvelleAdresse', 'AppareilsEtConnexions', 'TelechargerMesDonnees')),
    'editeur/tableau-de-bord': ['app/Filament/Editeur/Pages/TableauDeBord*', 'tests/Feature/Editeur/TableauDeBord*',
                                'tests/Browser/Editeur/TableauDeBord*'],
    'editeur/societes': union(['app/Filament/Editeur/Resources/Societe*/**', 'tests/Feature/Editeur/Societes/**',
                               'tests/Browser/Editeur/Societes/**'],
                              globs('SuspensionSociete', 'SuspensionEtablissement', 'MiseEnDemeure', 'FormulePropre',
                                    'InterventionDeLEditeur'),
                              migrations('suspensions_societe')),
    'editeur/a-traiter': union(['app/Filament/Editeur/Pages/ATraiter*', 'app/Console/Commands/Editeur/**',
                                'tests/Feature/Editeur/Procedures/**', 'tests/Browser/Editeur/Procedures/**'],
                               globs('GesteADeux', 'ProcedureEditeur', 'ProcedureDeLEditeur', 'ActionTraitee',
                                     'ModeleProcedure'),
                               migrations('gestes_a_deux', 'actions_traitees_editeur')),
    'editeur/recuperations': union(['app/Filament/Editeur/Resources/Recuperation*/**',
                                    'tests/Feature/Editeur/Recuperations/**', 'tests/Browser/Editeur/Recuperations/**'],
                                   globs('DemandeRecuperation', 'RecuperationPropriete', 'PieceDemandeRecuperation',
                                         'Opposition'),
                                   migrations('demandes_recuperation', 'pieces_demande_recuperation',
                                              'recuperations_propriete')),
    'editeur/ouvertures': union(['app/Filament/Editeur/Resources/Ouverture*/**', 'tests/Feature/Editeur/Ouvertures/**',
                                 'tests/Browser/Editeur/Ouvertures/**'],
                                globs('OuvertureEditeur', 'LectureOuverture', 'CadreRouge'),
                                migrations('ouvertures_editeur', 'lectures_ouverture')),
    'editeur/abonnements': union(['app/Domain/Editeur/Facturation/**', 'app/Filament/Editeur/Resources/FactureEditeur*/**',
                                  'tests/Feature/Editeur/Abonnements/**', 'tests/Browser/Editeur/Abonnements/**'],
                                 globs('FactureEditeur', 'FacturesEditeur', 'AvoirEditeur', 'VirementRecu'),
                                 migrations('factures_editeur', 'lignes_facture_editeur', 'paiements_factures_editeur',
                                            'relances_factures_editeur', 'series_factures_editeur')),
    'editeur/attestations': union(['app/Filament/Editeur/Resources/Attestation*/**', 'tests/Feature/Editeur/Attestations/**',
                                   'tests/Browser/Editeur/Attestations/**'],
                                  globs('AttestationEditeur', 'ModeleAttestation'),
                                  migrations('attestations_editeur', 'modeles_attestation_editeur')),
    'editeur/violations-et-demandes': union(['app/Filament/Editeur/Resources/Violation*/**', 'app/Domain/Rgpd/**',
                                             'tests/Feature/Editeur/Violations/**', 'tests/Browser/Editeur/Violations/**'],
                                            globs('ViolationEditeur', 'DemandePersonne', 'Violation'),
                                            migrations('violations_editeur', 'demandes_personnes')),
    'editeur/journal-de-l-editeur': union(['app/Filament/Editeur/Pages/Journal*', 'tests/Feature/Editeur/Journal/**',
                                           'tests/Browser/Editeur/Journal/**'],
                                          globs('JournalEditeur', 'TeteJournalEditeur', 'TetesJournalEditeur'),
                                          migrations('journal_editeur', 'tetes_journal_editeur')),
    'editeur/operateurs': union(['app/Filament/Editeur/Resources/Operateur*/**', 'config/editeur.php',
                                 'tests/Feature/Editeur/Operateurs/**', 'tests/Browser/Editeur/Operateurs/**'],
                                globs('OperateurEditeur', 'RegistreDesOperateurs', 'AdresseIp', 'RevueDesComptes'),
                                migrations('operateurs_editeur')),
    'editeur/connexion': union(['app/Filament/Editeur/Pages/Auth/**', 'config/auth.php',
                                'tests/Feature/Editeur/Connexion/**', 'tests/Browser/Editeur/Connexion/**'],
                               globs('SessionEditeur', 'CleSecuriteEditeur', 'ConnexionEditeur'),
                               migrations('sessions_editeur', 'cles_securite_editeur')),
    'editeur/profil': ['app/Filament/Editeur/Pages/Profil*', 'tests/Feature/Editeur/Profil*',
                       'tests/Browser/Editeur/Profil*'],
    'editeur/journaux-du-systeme': union(['app/Filament/Editeur/Pages/JournauxDuSysteme*',
                                          'tests/Feature/Editeur/JournauxDuSysteme*', 'tests/Browser/Editeur/JournauxDuSysteme*'],
                                         globs('JournalSysteme', 'JournauxSysteme', 'JournauxDuSysteme'),
                                         migrations('journaux_systeme')),
    'editeur/statistiques': union(['app/Filament/Editeur/Pages/Statistiques*', 'tests/Feature/Editeur/Statistiques*',
                                   'tests/Browser/Editeur/Statistiques*'], globs('Statistique')),
    'editeur/maintenances': union(['app/Filament/Editeur/Resources/Maintenance*/**', 'app/Http/Middleware/*Maintenance*',
                                   'tests/Feature/Editeur/Maintenances/**', 'tests/Browser/Editeur/Maintenances/**'],
                                  globs('Maintenance'), migrations('maintenances')),
    'site-public/accueil': pub('accueil', 'Accueil'),
    'site-public/ce-que-fait-piliqi': pub('ce-que-fait-piliqi', 'CeQueFaitPiliqi'),
    'site-public/facture-electronique': pub('facture-electronique', 'FactureElectronique'),
    'site-public/caisse-securisee': pub('caisse-securisee', 'CaisseSecurisee'),
    'site-public/pour-votre-activite': pub('pour-votre-activite', 'PourVotreActivite'),
    'site-public/cabinets': pub('cabinets', 'Cabinets'),
    'site-public/securite-et-donnees': pub('securite-et-donnees', 'SecuriteEtDonnees'),
    'site-public/commencer': pub('commencer', 'Commencer'),
    'site-public/avec-votre-comptable': pub('avec-votre-comptable', 'AvecVotreComptable'),
    'site-public/abonnements': union(pub('abonnements', 'Abonnements'), globs('FormuleAbonnement', 'FormulesPubliques')),
    'site-public/aide-et-contact': union(pub('aide-et-contact', 'AideEtContact'),
                                         globs('AideEtContact', 'DemandeDeRecuperationPublique')),
    'site-public/aide': union(['resources/views/site-public/aide/**', 'app/Http/Controllers/SitePublic/Aide/**',
                               'tests/Feature/SitePublic/Aide/**', 'tests/Browser/SitePublic/Aide/**'],
                              globs('PageAide', 'PagesAide')),
    'site-public/demonstration': union(entete('demonstration.md'), ['tests/Browser/SitePublic/Demonstration*']),
    'site-public/mentions-legales': ['resources/views/site-public/mentions-legales*',
                                     'tests/Browser/SitePublic/MentionsLegales*'],
    'site-public/politique-de-confidentialite': ['resources/views/site-public/politique-de-confidentialite*',
                                                 'tests/Browser/SitePublic/PolitiqueDeConfidentialite*'],
    'site-public/conditions-generales': ['resources/views/site-public/conditions-generales*',
                                         'tests/Browser/SitePublic/ConditionsGenerales*'],
    'site-public/cookies-et-traceurs': ['resources/views/site-public/cookies-et-traceurs*',
                                        'tests/Browser/SitePublic/CookiesEtTraceurs*'],
    'site-public/sous-traitance': union(['resources/views/site-public/sous-traitance*', 'app/Domain/Rgpd/**',
                                         'tests/Browser/SitePublic/SousTraitance*'],
                                        globs('SousTraitant', 'SousTraitance'), migrations('sous_traitants_ulterieurs')),
    'commun/menu-du-compte': union(['app/Filament/Concerns/**', 'tests/Browser/MenuDuCompte/**'],
                                   globs('MenuDuCompte', 'EcrireALEditeur')),
    'commun/cloche': union(['app/Domain/Tenancy/**', 'app/Notifications/**', 'app/Filament/Concerns/**',
                            'tests/Feature/Notifications/**', 'tests/Browser/Cloche/**'], globs('Cloche', 'Notification'),
                           migrations('notifications')),
    'commun/recherche': union(['app/Domain/Recherche/**', 'app/Filament/Concerns/**', 'tests/Browser/Palette/**'],
                              globs('Palette', 'Recherche')),
    'commun/coquille-des-ecrans': union(['app/Providers/Filament/**', 'app/Filament/Concerns/**', 'resources/views/errors/**',
                                         'resources/css/**', 'bootstrap/app.php', 'tests/Browser/Coquille/**'],
                                        globs('Coquille', 'PageDuServeur', 'Impression')),
    'commun/veille-et-mises-a-jour': union(['app/Filament/**/Pages/Veille*', 'tests/Browser/Veille/**'],
                                           globs('VersionDesRegles', 'VersionsDesRegles', 'Veille'),
                                           migrations('versions_des_regles')),
}
for p in parties:
    p['paths'] = CHEMINS[p['id']]
IDS = [p['id'] for p in parties]
assert len(IDS) == len(set(IDS))
assert set(CHEMINS) == set(IDS), set(CHEMINS) ^ set(IDS)

# ---------------------------------------------------------------- fichiers communs
# Les communs de SANS_ENTETE gardent leurs seuls chemins : un en-tête de fichier de règles les chargerait pour tout un
# domaine (comptes, connexion, maquette) alors qu'ils ne portent qu'un sujet.
SANS_ENTETE = {OUV, SPC, DFA, CGU}
communs_proposes = [
    dict(id='commun/isolation', sujet='Isolation des sociétés et des établissements, lectures permises hors portée',
         vient_de=['commun:isolation'],
         paths=['app/Domain/Tenancy/**', 'app/Domain/Authorization/**', 'app/Models/**', 'app/Console/**',
                'app/Jobs/**', 'database/migrations/**', 'tests/Feature/Tenancy/**', 'tests/AuditIntegriteSql/**',
                '**/*{Scope,Isolation,Portee,Graphique,TableauDeBord}*']),
    dict(id='commun/isolation-cabinets', sujet='Lectures permises aux cabinets et entre cabinets et sociétés',
         vient_de=['commun:isolation-cabinets'],
         paths=['app/Domain/Cabinets/**', 'app/Domain/Tenancy/**', 'app/Filament/Cabinet/**', 'tests/Feature/Cabinets/**',
                'tests/Feature/Tenancy/**',
                '**/*{Cabinet,ExpertComptable,Dossier,Lien,Rattachement,Invitation,Scope,Isolation,Portee}*']),
    dict(id='commun/isolation-espace-de-la-societe', sujet='Lectures permises dans l’espace de la société',
         vient_de=['commun:isolation-espace-de-la-societe'],
         paths=['app/Filament/Societe/**', 'app/Filament/EspaceDeLaSociete.php', 'app/Domain/Tenancy/**',
                'app/Domain/Authorization/**', 'tests/Feature/Tenancy/**', '**/*{Scope,Isolation,Portee,Graphique,TableauDeBord}*']),
    dict(id='commun/developpement-et-securite', sujet='Développement : repartir de zéro, semis, types, sécurité de la base',
         vient_de=['commun:developpement-et-securite'],
         paths=['app/**', 'bootstrap/**', 'config/**', 'database/**', 'lang/**', 'resources/**', 'routes/**', 'tests/**']),
    dict(id='commun/demandes-repetees', sujet='Jeton unique lié au contenu de la demande et gestes qui le portent',
         vient_de=['commun:demandes-repetees'],
         paths=['app/Domain/Facturation/**', 'app/Domain/Editeur/**', 'tests/Feature/Facturation/**',
                '**/*{Jeton,Repet,Idempotence}*']),
    dict(id='commun/ecrans-et-gestes', sujet='Écrans et gestes : erreurs, alertes, menus, cloche, palette, pages du serveur, '
                                             'langue, accessibilité, version des règles au pied du menu',
         vient_de=['commun:ecrans-et-gestes', 'commun/ecrans-et-gestes', 'commun:versions-des-regles-fiscales'],
         paths=['app/Filament/**', 'resources/views/**', 'resources/css/**', 'public/css/**', 'tests/Browser/**']),
    dict(id='commun/versions-des-regles-fiscales', sujet='Versions des règles fiscales et seuils datés',
         vient_de=['commun:versions-des-regles-fiscales', 'commun/versions-des-regles-fiscales'],
         paths=['**/*{VersionDesRegles,VersionsDesRegles,Seuil,Taux,Bareme,Veille}*']),
    dict(id='commun/vitesse-et-tables-de-totaux', sujet='Vitesse : lectures de chaque écran, tables de totaux, index',
         vient_de=['commun:vitesse-et-tables-de-totaux'],
         paths=['app/**', 'database/**', 'resources/**', 'tests/**']),
    dict(id='commun/emails-audit-et-fichiers', sujet='E-mails, journal d’audit, exports, téléchargements, fichiers reçus',
         vient_de=['commun:emails-audit-et-fichiers', 'commun:outillage'],
         paths=['app/Domain/Fichiers/**', 'app/Integrations/Antivirus/**', 'app/Integrations/Courriel/**', '**/*Export*']),
    dict(id='commun/conservation', sujet='Conservation de dix ans et liste fermée des effacements',
         vient_de=['commun:conservation'],
         paths=['app/Domain/Rgpd/**', 'app/Console/**', 'app/Jobs/**', '**/*{Conservation,Effacement}*']),
    dict(id='commun/outillage', sujet='Outillage : paquets, versions, PostgreSQL, heures et fuseaux, tests, déploiement, '
                                      'hébergement, consignes de Laravel Boost',
         vient_de=['commun:outillage', 'site-public/presentation'],
         paths=['**/*.php', 'composer.json', 'composer.lock', 'package.json', 'phpunit.xml', 'phpstan.neon',
                'config/**', '.github/**', 'database/**', 'tests/**', 'routes/console.php', 'app/Domain/Calendrier/**',
                '**/*{Calendrier,Fuseau,Horodat,Planificat,Schedule,Naf}*']),
    dict(id='commun/organisation', sujet='Organisation du travail, nouveau PILIQI, lois à relire (sommaire)',
         vient_de=['commun:organisation'],
         paths=['.claude/feuille-de-route.md', '.github/**', 'notes/**', 'maquette-et-cahier/**']),
    dict(id=ESP, sujet='Espace de l’éditeur : décisions qui valent pour tout l’espace (accord préalable Q25.7, étape 13, '
                       'NIS 2 et S167), opérateurs et leur connexion, gestes à deux, procédures à l’écran, statistiques et '
                       'journaux du système, sécurité de l’espace, lectures permises communes (introduction, file « À '
                       'traiter », tables du site, tâches de la nuit, abonnement d’une société et « Factures de PILIQI »)',
         vient_de=['editeur/tableau-de-bord', 'editeur/operateurs', 'editeur/a-traiter', 'editeur/societes',
                   'editeur/journal-de-l-editeur', 'editeur/journaux-et-statistiques', 'editeur/violations-et-demandes',
                   'editeur/abonnements'],
         paths=[]),
    dict(id=OUV, sujet='Ouverture : l’accès de l’éditeur aux données d’une société, côté éditeur et côté propriétaire '
                       '(« Assistance de PILIQI »), ce que montre la fiche d’une société hors d’une ouverture, et sa '
                       'lecture permise (administration-de-l-editeur.md:40-46 et 90)',
         vient_de=['editeur/ouvertures'],
         paths=['app/Domain/Editeur/**', 'app/Filament/Editeur/**', 'app/Filament/Societe/**/*Assistance*',
                'tests/Feature/Editeur/Ouvertures/**', '**/*{OuvertureEditeur,LectureOuverture,CadreRouge,AssistanceDePiliqi}*',
                '**/*{OuvertureEditeur,LectureOuverture,CadreRouge,AssistanceDePiliqi}*/**']),
    dict(id=SPC, sujet='Site public : ce qu’il montre, la phrase de la loi, tout PILIQI présenté, aspect et comparaison '
                       '(nouveau-piliqi.md:27, 37-40)',
         vient_de=['site-public/presentation'],
         paths=['resources/views/site-public/**', 'app/Http/Controllers/SitePublic/**', 'tests/Feature/SitePublic/**',
                'tests/Browser/SitePublic/**', 'routes/web.php']),
    dict(id=DFA, sujet='Double authentification : application et codes de secours, mise en service, gestion depuis le '
                       'profil, gestes qui la redemandent (réglages fiscaux, compte de paiement des impôts, lettre de '
                       'mission, compte bancaire d’un fournisseur, Stripe, moyen de paiement de l’abonnement), clés '
                       'd’accès, appareil de confiance (connexion-et-securite.md:33-47)',
         vient_de=['acces/connexion'],
         paths=['app/Domain/Tenancy/**/*Authentification*', 'app/Filament/App/Pages/Auth/**', 'app/Models/User.php',
                'tests/Feature/Connexion/**', '**/*{DoubleAuthentification,Authentification,Secours,AppareilDeConfiance}*',
                '**/*{DoubleAuthentification,Authentification,Secours,AppareilDeConfiance}*/**']),
    dict(id=CGU, sujet='Conditions générales : lien sous la case, version et PDF, ajout seul et empreinte, acceptation '
                       'gardée, nouvelle version montrée à la connexion, cases avant le code du courrier '
                       '(comptes-et-equipe.md:21-25)',
         vient_de=['acces/inscription'],
         paths=['resources/views/site-public/conditions-generales*', 'tests/Browser/SitePublic/ConditionsGenerales*',
                '**/*ConditionsGenerales*', '**/*ConditionsGenerales*/**']),
]
CIDS = [c['id'] for c in communs_proposes]
assert not set(CIDS) & set(IDS)
assert len(CIDS) == len(set(CIDS))

# ---------------------------------------------------------------- vient_de des parties
PAGES_TEXTE = ['site-public/accueil', 'site-public/ce-que-fait-piliqi', 'site-public/facture-electronique',
               'site-public/caisse-securisee', 'site-public/pour-votre-activite', 'site-public/cabinets',
               'site-public/securite-et-donnees', 'site-public/commencer', 'site-public/avec-votre-comptable']
vient = {
    'acces/inscription': ['acces/inscription', 'acces/connexion', 'commun/ecrans-et-gestes'],
    'acces/connexion': ['acces/connexion', 'acces/profil'],
    'acces/profil': ['acces/profil'],
    'editeur/tableau-de-bord': ['editeur/tableau-de-bord'],
    'editeur/societes': ['editeur/societes'],
    'editeur/a-traiter': ['editeur/a-traiter', 'editeur/societes'],
    'editeur/recuperations': ['editeur/recuperations'],
    'editeur/ouvertures': ['editeur/ouvertures'],
    'editeur/abonnements': ['editeur/abonnements'],
    'editeur/attestations': ['editeur/attestations'],
    'editeur/violations-et-demandes': ['editeur/violations-et-demandes', 'editeur/societes'],
    'editeur/journal-de-l-editeur': ['editeur/journal-de-l-editeur'],
    'editeur/operateurs': ['editeur/operateurs'],
    'editeur/connexion': ['editeur/operateurs', 'acces/connexion', 'commun/ecrans-et-gestes'],
    'editeur/profil': ['editeur/operateurs', 'acces/profil'],
    'editeur/journaux-du-systeme': ['editeur/journaux-et-statistiques', 'editeur/tableau-de-bord'],
    'editeur/statistiques': ['editeur/journaux-et-statistiques', 'editeur/tableau-de-bord'],
    'editeur/maintenances': ['editeur/maintenances', 'commun/ecrans-et-gestes'],
    'site-public/abonnements': ['site-public/presentation'],
    'site-public/aide-et-contact': ['editeur/recuperations'],
    'site-public/aide': ['site-public/presentation'],
    'site-public/demonstration': ['site-public/demonstration'],
    'site-public/mentions-legales': ['site-public/pages-legales', 'editeur/recuperations'],
    'site-public/politique-de-confidentialite': ['site-public/pages-legales', 'editeur/recuperations'],
    'site-public/conditions-generales': ['site-public/pages-legales', 'editeur/recuperations', 'acces/profil'],
    'site-public/cookies-et-traceurs': ['editeur/recuperations'],
    'site-public/sous-traitance': ['site-public/pages-legales'],
    'commun/menu-du-compte': ['commun/ecrans-et-gestes'],
    'commun/cloche': ['commun/ecrans-et-gestes'],
    'commun/recherche': ['commun/ecrans-et-gestes'],
    'commun/coquille-des-ecrans': ['commun/ecrans-et-gestes'],
    'commun/veille-et-mises-a-jour': ['commun/versions-des-regles-fiscales'],
}
for pid in PAGES_TEXTE:
    vient[pid] = ['site-public/presentation']
assert set(vient) == set(IDS), set(vient) ^ set(IDS)

# ---------------------------------------------------------------- écrans : règles de rangement


def base(chemin):
    return chemin.rsplit('/', 1)[-1][:-5]


# écrans d'anciennes parties d'autres groupes, rangés ici (versions de la page publique « Aide et contact »)
ECRANS_EXPLICITES = {
    'en-cours/images-module-21/E21.5-n13-aide-et-contact-exercer-mes-droits.html': 'site-public/aide-et-contact',
    'en-cours/images-module-25/E25.5-aide-et-contact-demande.html': 'site-public/aide-et-contact',
    'en-cours/images-module-25/E25.5-aide-et-contact-formulaire.html': 'site-public/aide-et-contact',
}


def partie_ecran(chemin, anc):
    if chemin in ECRANS_EXPLICITES:
        return ECRANS_EXPLICITES[chemin]
    b = base(chemin)
    if anc == 'acces/connexion':
        if b in ('EM01-lien-inscription', 'EM07-inscription-close'):
            return 'acces/inscription'
        if b.startswith('N25.1-'):
            return 'editeur/connexion'
        return 'acces/connexion'
    if anc == 'acces/profil':
        if re.match(r'D[1-5]-2fa-', b) or b in (
                'N2-mise-service-double-authentification-membre-cabi',
                'N2-mise-service-double-authentification-membre-cabi-apres',
                'N2b-confirmation-code-secours-place-code-application',
                'N2b-resultat-geste-confirme-code-double-authentifica'):
            return 'acces/connexion'
        if b == 'N26.21-profil-operateur-editeur':
            return 'editeur/profil'
        if b == 'N2b-apercu-pdf-version-conditions-generales':
            return 'site-public/conditions-generales'
        return 'acces/profil'
    if anc == 'acces/inscription':
        return 'acces/inscription'
    if anc in ('editeur/tableau-de-bord', 'editeur/journaux-et-statistiques'):
        if b.startswith('N25.13-'):
            return 'editeur/journaux-du-systeme'
        if b.startswith('N25.18-'):
            return 'editeur/statistiques'
        return 'editeur/tableau-de-bord'
    if anc == 'editeur/societes':
        if b.startswith('N25.8-transmettre-une-demande'):
            return 'editeur/violations-et-demandes'
        if b.startswith(('N25.6-', 'N25.8-', 'EM25.10-')):
            return 'editeur/a-traiter'
        return 'editeur/societes'
    if anc == 'editeur/operateurs':
        return 'editeur/operateurs'
    if anc == 'editeur/recuperations':
        if b == 'N9-mentions-legales':
            return 'site-public/mentions-legales'
        if b == 'N10-politique-de-confidentialite':
            return 'site-public/politique-de-confidentialite'
        if b == 'N11-conditions-generales':
            return 'site-public/conditions-generales'
        if b == 'N12-cookies-et-traceurs':
            return 'site-public/cookies-et-traceurs'
        if b.startswith('N13-aide-et-contact'):
            return 'site-public/aide-et-contact'
        return 'editeur/recuperations'
    if anc == 'site-public/pages-legales':
        if b.startswith('E21.6-'):
            return 'site-public/politique-de-confidentialite'
        if b.startswith('N21.10-'):
            return 'site-public/sous-traitance'
        if b.startswith('N24.9-'):
            return 'site-public/conditions-generales'
    if anc == 'commun/versions-des-regles-fiscales':
        return 'commun/veille-et-mises-a-jour'
    if anc == 'commun/ecrans-et-gestes':
        if b == 'X1-inscription-close-menu-du-compte':
            return 'acces/inscription'
        if b == 'N26.2-maintenance-page-pendant':
            return 'editeur/maintenances'
        if b == 'F26.21-deconnexion-espace-de-l-editeur':
            return 'editeur/connexion'
        if re.match(r'(E14\.1-menu-du-compte|E26\.1-menu-du-compte|E26\.2-menu-du-compte|F26\.20-menu-du-compte|'
                    r'N26\.(2|8|21)-menu-compte-ouvert|R26\.1-menu-du-compte)', b):
            return 'commun/menu-du-compte'
        if re.match(r'(N26\.(2|8|20|21)-cloche-ouverte|N26\.5-carte-de-notification|R26\.2-carte-de-notification)', b):
            return 'commun/cloche'
        if re.match(r'(E26\.11-palette|N26\.(2|8|20|21)-palette-ctrl-k)', b):
            return 'commun/recherche'
        if re.match(r'(REF-\d+-menu|N23\.7-page-introuvable|N26\.1-erreur-du-serveur|N26\.3-trop-de-demandes|'
                    r'N26\.4-connexion-|N26\.6-impression)', b):
            return 'commun/coquille-des-ecrans'
    if anc.startswith('editeur/') and anc in IDS:
        return anc
    raise SystemExit(f'écran sans règle de rangement : {chemin} ({anc})')


# anciennes parties dont les écrans vont dans plusieurs nouvelles parties, ou qui sont nommées dans
# plusieurs vient_de : chaque écran et chaque ligne s'écrivent.
cibles_anc = defaultdict(set)
for pid, vs in vient.items():
    for v in vs:
        cibles_anc[v].add(pid)
for c in communs_proposes:
    for v in c['vient_de']:
        cibles_anc[v].add(c['id'])
cibles_anc_norm = defaultdict(set)
for v, s in cibles_anc.items():
    k = v.replace('commun/', 'commun:') if v.startswith('commun/') else v
    cibles_anc_norm[k] |= s
    cibles_anc_norm[v] |= s

ecrans_sortie = []
for e in ecrans:
    anc = e['partie proposée']
    if not anc.startswith(('acces/', 'editeur/', 'site-public/', 'commun/')) and e['chemin'] not in ECRANS_EXPLICITES:
        continue
    nouv = partie_ecran(e['chemin'], anc)
    coupee = len(cibles_anc_norm.get(anc, ())) > 1
    if coupee or nouv != anc:
        ecrans_sortie.append({'chemin': e['chemin'], 'partie': nouv})
assert {e['chemin'] for e in ecrans} >= set(ECRANS_EXPLICITES)

# ---------------------------------------------------------------- règles : rangement


def num(i):
    return int(i.rsplit(':', 1)[1])


def fich(i):
    return i.rsplit(':', 1)[0]


ADM = 'administration-de-l-editeur.md'

# Lignes rangées une à une (fichier, numéros) → partie ; elles passent avant le rangement par ancienne partie.
RANGEES = {}


def ranger(fichier, numeros, partie):
    for n in numeros:
        RANGEES[f'{fichier}:{n}'] = partie


# Espace de l'éditeur : introduction, étape 13, opérateurs et leur connexion, gestes à deux (avec l. 32, tenue
# jusqu'ici par societe/formules-et-fonctions), procédures à l'écran, statistiques et journaux du système, sécurité de
# l'espace, NIS 2, titre et introduction des lectures permises, lectures communes (l. 91, 92, 94, 97), loi S167.
ranger(ADM, [14, 18] + list(range(20, 36)) + list(range(61, 67)) + list(range(68, 74)) + [75, 83, 85, 91, 92, 94, 97],
       ESP)
ranger('lois-a-relire.md', [185, 187], ESP)
# Ouverture (bloc entier, avec l. 44 tenue jusqu'ici par societe/assistance) et sa lecture permise.
ranger(ADM, list(range(40, 47)) + [90], OUV)
ranger(ADM, [93], 'editeur/statistiques')
# Double authentification et conditions générales.
ranger('connexion-et-securite.md', range(33, 48), DFA)
ranger('comptes-et-equipe.md', range(21, 26), CGU)
# Inscription par le lien d'invitation d'un cabinet : avec ses écrans N13.5.
ranger('comptes-et-equipe.md', [30], 'societe/cabinet-comptable')
# Espace du cabinet et son « Accueil » : avec leur ligne mère cabinets.md:18, dans le fichier commun du groupe du
# cabinet (commun/cabinets-et-liens), qui les liste aussi, vers la même cible.
ranger('cabinets.md', [39, 40], 'commun/cabinets-et-liens')
# Site public.
ranger('nouveau-piliqi.md', [27, 37, 38, 39, 40], SPC)
ranger('abonnements.md', [95], 'site-public/abonnements')
ranger('outillage.md', [74], 'commun/outillage')
# Pages légales.
ranger('abonnements-formules.md', [53], 'site-public/conditions-generales')
ranger('donnees-personnelles.md', [37, 38, 39], 'site-public/sous-traitance')
ranger('donnees-personnelles.md', [52], 'site-public/politique-de-confidentialite')
ranger('lois-a-relire.md', [189, 191], 'site-public/mentions-legales')
# Lignes d'anciennes parties d'autres groupes rangées ici.
AUTRES_GROUPES = {f'{ADM}:32', f'{ADM}:44', 'comptes-et-equipe.md:30'}


def partie_ligne(i, anc):
    if i in RANGEES:
        return RANGEES[i]
    f, n = fich(i), num(i)
    if anc in ('acces/connexion', 'acces/profil', 'acces/inscription'):
        return anc
    if anc == 'editeur/journaux-et-statistiques':
        return 'editeur/statistiques'
    if anc == 'commun:calculs':
        return CDV
    if anc == 'commun:versions-des-regles-fiscales':
        if f == 'ecrans.md':
            return 'commun/ecrans-et-gestes'
        return 'commun/versions-des-regles-fiscales'
    if anc == 'commun:outillage':
        if f == 'emails-audit-fichiers.md' and n in (35, 36):
            return 'commun/emails-audit-et-fichiers'
        return 'commun/outillage'
    if anc.startswith('commun:'):
        return 'commun/' + anc.split(':', 1)[1]
    if anc in IDS:
        return anc
    raise SystemExit(f'ligne sans règle de rangement : {i} ({anc})')


def a_ranger(l):
    return l['partie_etude'].startswith(('acces/', 'editeur/', 'site-public/', 'commun:')) or l['id'] in AUTRES_GROUPES


regles_sortie = []
for l in lignes:
    anc = l['partie_etude']
    i = l['id']
    if not a_ranger(l):
        continue
    nouv = partie_ligne(i, anc)
    coupee = len(cibles_anc_norm.get(anc, ())) > 1
    changee = l['etat'] == 'changee'
    if coupee or nouv != anc.replace('commun:', 'commun/') or changee or i in AUTRES_GROUPES:
        regles_sortie.append({'id': i, 'partie': nouv})
for i in RANGEES:
    assert i in texte, f'ligne rangée inconnue : {i}'
    assert a_ranger({'partie_etude': ancienne_r[i], 'id': i}), f'ligne rangée hors du groupe : {i} ({ancienne_r[i]})'

# ---------------------------------------------------------------- tailles des fichiers communs
taille = Counter()
sources = defaultdict(Counter)
for l in lignes:
    if not a_ranger(l):
        continue
    p = partie_ligne(l['id'], l['partie_etude'])
    taille[p] += len(l['texte']) + 1
    sources[p][l['fichier']] += 1
ENTETE = 1500
for c in communs_proposes:
    c['taille_estimee'] = taille[c['id']] + ENTETE

# ---------------------------------------------------------------- chemins des fichiers communs
# Réunion des en-têtes des fichiers de règles qui leur donnent au moins trois lignes (jamais lois-a-relire.md, dont
# l'en-tête couvre tout le code), puis les chemins ajoutés ci-dessus ; chaque motif « **/*X* » reçoit aussi sa forme
# « **/*X*/** ». Les communs de SANS_ENTETE gardent leurs seuls chemins.


def deux_formes(liste):
    sortie = []
    for x in liste:
        if x not in sortie:
            sortie.append(x)
        if x.startswith('**/*') and x.endswith('*') and not x.endswith('/**') and x != '**/*':
            y = x + '/**'
            if y not in sortie:
                sortie.append(y)
    return sortie


for c in communs_proposes:
    entetes = []
    if c['id'] not in SANS_ENTETE:
        for f, nb in sorted(sources[c['id']].items(), key=lambda kv: -kv[1]):
            if nb < 3 or f == 'lois-a-relire.md':
                continue
            entetes += entete(f)
    c['paths'] = deux_formes(union(entetes, c['paths']))
    assert c['paths'], c['id']
for p in parties:
    p['paths'] = deux_formes(p['paths'])

# ---------------------------------------------------------------- parties d'autres espaces
autres = [
    dict(bouton='Mes véhicules (dans « Votre profil »)', partie='societe/charges',
         raison='Véhicules et trajets du compte : données des indemnités kilométriques (charges-et-tva.md), écrans '
                'N10.9-mes-vehicules* et N2b-fenetre-ajouter-vehicule* rangés dans societe/charges ; acces/profil n’en '
                'garde que l’entrée de « Télécharger mes données » (connexion-et-securite.md:60). Le bouton manque '
                'encore aux boutons de societe/charges : demande faite au groupe de la société (remarques).'),
    dict(bouton='Postes reconnus (lien du profil)', partie='etablissement/postes-reconnus',
         raison='La page « Postes reconnus » d’un établissement ; le profil ne les montre qu’en lecture.'),
    dict(bouton='Saisir le code du courrier (K1 à K6)', partie='societe/verification',
         raison='Validation de la société par le code du courrier recommandé, après l’inscription.'),
    dict(bouton='Lien d’invitation d’un cabinet (/invitation-cabinet/{jeton})', partie='societe/cabinet-comptable',
         raison='Écrans de l’invitation (N13.5) ; la règle de l’inscription par ce lien (comptes-et-equipe.md:30) y '
                'est rangée avec eux ; la création de la société passe par l’action de acces/inscription.'),
    dict(bouton='Mes établissements (menu du compte)', partie='etablissement/tableau-de-bord',
         raison='Passage au panneau d’un établissement.'),
    dict(bouton='Administration de la société (menu du compte)', partie='societe/tableau-de-bord',
         raison='Passage à l’espace de la société.'),
    dict(bouton='Espace du cabinet (menu du compte)', partie='cabinet/accueil',
         raison='Passage à l’espace du cabinet.'),
    dict(bouton='Aide et contact (menu du compte connecté)', partie='site-public/aide-et-contact',
         raison='ecrans.md:75 : ouvre la page publique dans un nouvel onglet.'),
    dict(bouton='Assistance de PILIQI (demande d’ouverture par le propriétaire)', partie='societe/assistance',
         raison='Côté société ; l’éditeur prend la demande dans editeur/ouvertures. Les règles de l’ouverture, dont '
                'administration-de-l-editeur.md:44 (ce que voit le propriétaire), sont dans '
                'commun/ouvertures-de-l-editeur, que societe/assistance doit nommer.'),
    dict(bouton='Cadre rouge d’une ouverture : Identité', partie='societe/identite',
         raison='Page de la société lue en lecture seule pendant une ouverture.'),
    dict(bouton='Cadre rouge d’une ouverture : Paramètres fiscaux', partie='societe/parametres-fiscaux',
         raison='Page de la société lue en lecture seule pendant une ouverture.'),
    dict(bouton='Cadre rouge d’une ouverture : Charges', partie='societe/charges',
         raison='Page de la société lue en lecture seule pendant une ouverture.'),
    dict(bouton='Cadre rouge d’une ouverture : TVA', partie='societe/tva',
         raison='Page de la société lue en lecture seule pendant une ouverture.'),
    dict(bouton='Cadre rouge d’une ouverture : Comptabilité', partie='societe/comptabilite',
         raison='Page de la société lue en lecture seule pendant une ouverture.'),
]

pages_sp = ' ; '.join(f'{c} → {p}' for c, p in PAGES_SP)
remarques = [
    'Parties de cadre en espace « commun » (commun/menu-du-compte, commun/cloche, commun/recherche, '
    'commun/coquille-des-ecrans, commun/veille-et-mises-a-jour) : ce sont des parties à bouton, distinctes des fichiers '
    'communs de règles ; leurs règles restent dans commun/ecrans-et-gestes et commun/versions-des-regles-fiscales, '
    'parce que les lignes 25 à 105 de ecrans.md sont des sous-points de la ligne 24 (« Écrans : … »). Une partie de '
    'cadre ne fait que mener : chaque entrée d’un menu ou chaque carte mène à la partie de sa page.',
    'Site public : une partie par page, comme le veulent les consignes. Les pages ne sont pas dans le relevé des écrans '
    '(ecrans-par-partie.tsv) ; chaque partie nomme sa page dans sa description, et voici la liste à lire par '
    'outils/appliquer_decoupage.py, au même format que « ecrans » (chemin → partie) : pages_du_site_public : '
    + pages_sp + '. SP12 (' + SP12 + ') n’a pas de partie : décidé, sans page ni lien « État du service » '
    '(outillage.md:79-80, L110, S264) ; le code suit la règle, l’image de SP12 et les liens « État du service » des '
    'pieds et de la carte « Après une panne » de SP7 ne se codent pas.',
    'Parties vides attendues : site-public/accueil, ce-que-fait-piliqi, facture-electronique, caisse-securisee, '
    'pour-votre-activite, cabinets, securite-et-donnees, commencer, avec-votre-comptable et site-public/aide n’ont ni '
    'ligne de règle (leurs règles sont dans commun/site-public, commun/outillage et commun/ecrans-et-gestes) ni écran '
    'du relevé (leurs pages sont dans la liste pages_du_site_public ci-dessus) : appliquer_decoupage.py les signalera '
    '« partie vide » tant qu’il ne lit pas cette liste. Demande à l’architecte : faire lire la liste à l’outil, ou '
    'accepter ces dix parties. Aucune ligne n’y est rangée pour cacher le signalement.',
    'Fichiers communs : 17 (13 avant, moins commun/calculs, plus commun/espace-de-l-editeur, '
    'commun/ouvertures-de-l-editeur, commun/site-public, commun/double-authentification et commun/conditions-generales). '
    'commun/espace-de-l-editeur est nommé par les 15 parties editeur/* ; commun/site-public par les 18 parties '
    'site-public/* ; commun/ouvertures-de-l-editeur par editeur/ouvertures, editeur/societes et editeur/a-traiter ; '
    'commun/double-authentification par acces/connexion et acces/profil ; commun/conditions-generales par '
    'acces/inscription, acces/connexion et site-public/conditions-generales. Tailles estimées (lignes + 1 500 caractères '
    'd’en-tête) toutes sous 40 000 (voir taille_estimee).',
    'commun/calculs se fond dans commun/calcul-des-ventes (groupe de l’établissement) : ses 13 lignes (prix-et-tva.md:15, '
    '17, 18, 144-147, qui rejoignent leur ligne mère prix-et-tva.md:22 ; lois-a-relire.md:44, 46-50, lois du lot L16) '
    'sont rangées dans « regles » vers commun/calcul-des-ventes. Demandes : au groupe de l’établissement, ajouter '
    '« commun:calculs » au vient_de de commun/calcul-des-ventes (sans quoi l’outil dit « ancienne partie sans suite : '
    'commun:calculs ») et vérifier sa taille (environ 35 300 caractères avec ces 13 lignes et l’en-tête, d’après '
    'l’essai de appliquer_decoupage.py sur les quatre fichiers) ; aux groupes de l’établissement (18 parties le citent '
    'encore), de la société (4) et du cabinet (4), remplacer « commun/calculs » par « commun/calcul-des-ventes » '
    'dans les communs de leurs parties : l’outil ne contrôle pas les communs nommés, un oubli resterait muet. Ici, '
    'editeur/a-traiter et editeur/abonnements nomment déjà commun/calcul-des-ventes.',
    'Parentes-titres (demande à l’architecte : que le contrôle des sous-puces de appliquer_decoupage.py accepte une '
    'sous-puce séparée de sa mère quand la mère est dans cette liste). Ce sont des lignes « Nom du thème : règle », '
    'tête d’un thème ou d’un sous-thème, dont les sous-puces forment des blocs qui se lisent seuls : '
    'comptes-et-equipe.md:16 (Comptes et équipe) et :19 (Inscription d’une société ; ses sous-puces :21-25 vont dans '
    'commun/conditions-generales et :30 dans societe/cabinet-comptable) ; inscription-et-verification.md:18 '
    '(Vérification de la société) et :64 (Type d’activité) ; connexion-et-securite.md:20 (« Connexion : », titre seul ; '
    ':33-47 vont dans commun/double-authentification) et :68 (Premier mot de passe : ses sous-puces :75-78 portent sur '
    'les postes reconnus, rangées par le groupe de l’établissement) ; outillage.md:23 (Outillage) ; '
    'emails-audit-fichiers.md:14 (E-mails) et :77 (Exports, mère de :81) ; achats-et-stock.md:21 (Achats et stock) ; '
    'caisse-et-clotures.md:16 (Caisse et clôtures) ; catalogue.md:18 (Clients, produits, fournisseurs). Ni '
    'prix-et-tva.md:22 ni cabinets.md:18 n’y sont plus nécessaires : les sous-puces prix-et-tva.md:144-147 rejoignent '
    'leur mère dans commun/calcul-des-ventes, et cabinets.md:39-40 la leur dans commun/cabinets-et-liens.',
    'Demandes au groupe de la société : (1) retirer de societe/assistance le bouton « Aide et contact (menu du compte) » '
    '(la page publique est site-public/aide-et-contact ; « Écrire à l’éditeur » est dans commun/menu-du-compte) ; '
    'societe/assistance garde ses deux boutons « Assistance de PILIQI » ; ses trois écrans E21.5 et E25.5 sont rangés '
    'ici, dans site-public/aide-et-contact, par « ecrans » ; (2) nommer commun/ouvertures-de-l-editeur dans '
    'societe/assistance (administration-de-l-editeur.md:44, ce que voit le propriétaire, y est rangée) ; (3) ajouter à '
    'societe/charges le bouton {"libelle": "Mes véhicules (dans « Votre profil »)", "sorte": "onglet", "comptes": "comptes '
    'qui saisissent des indemnités kilométriques"} ; (4) dans parties_d_autres_espaces, remplacer la cible du bouton '
    '« Règles fiscales [version] · Veille et mises à jour (pied du menu) » par « commun/veille-et-mises-a-jour » (la '
    'partie du bouton ; commun/versions-des-regles-fiscales est le fichier commun de ses règles, qu’elle nomme) ; (5) '
    'nommer commun/double-authentification dans les parties des réglages fiscaux (connexion-et-securite.md:40), du '
    'compte de paiement des impôts (:41), du compte bancaire d’un fournisseur (:42), du compte Stripe de la société '
    '(:43), de l’abonnement (:44) et de la lettre de mission signée du côté du client (:41, societe/cabinet-comptable), et '
    'commun/conditions-generales dans societe/abonnement (version acceptée et son '
    'PDF, comptes-et-equipe.md:23) et societe/verification (cases avant le code du courrier, :25) ; (6) prendre '
    'comptes-et-equipe.md:30 (inscription par le lien d’invitation d’un cabinet), rangée ici dans '
    'societe/cabinet-comptable, avec ses écrans N13.5.',
    'cabinets.md:39-40 (l’espace du cabinet et son « Accueil »), lignes de l’ancien commun:ecrans-et-gestes, vont avec '
    'leur ligne mère cabinets.md:18 dans commun/cabinets-et-liens, fichier commun du groupe du cabinet, qui les liste '
    'dans ses « regles » ; elles sont aussi listées ici, vers la même cible, parce que l’ancien '
    'commun:ecrans-et-gestes est coupé et que chacune de ses lignes doit être réaffectée (deux réaffectations vers la '
    'même partie ne font pas de conflit).',
    'Demandes au groupe du cabinet : garder cabinets.md:39-40 vers commun/cabinets-et-liens (la même cible qu’ici) ; '
    'nommer commun/double-authentification là où un geste du cabinet la redemande (signature d’une lettre de mission '
    'et d’une attestation, connexion-et-securite.md:41 ; mise en service et rappel du secret professionnel d’un membre, '
    ':34-35).',
    'Demandes au groupe de l’établissement : nommer commun/double-authentification dans la partie du compte Stripe d’un '
    'établissement (connexion-et-securite.md:43) et, s’il la tient, dans celle du compte bancaire d’un fournisseur '
    '(:42) ; commun/calculs, voir plus haut.',
    'Chemins des migrations : chaque table de partie a ses deux formes, « database/migrations/*_create_<table>_table.php » '
    '(nom des migrations du code existant, par exemple 2026_10_02_100002_create_identifiants_table.php) et '
    '« database/migrations/*_<table>.php » (forme des consignes, qui ne trouve pas ces noms). Demande à l’architecte : '
    'garder la première forme dans les consignes.',
    'Points ouverts — acces/inscription : comptes-et-equipe.md:23 (commun/conditions-generales) veut que chaque version '
    'des conditions générales s’enregistre en ajout seul, avec son PDF et son empreinte SHA-256, et que chaque '
    'acceptation garde la version, l’instant, la société et la personne, mais cahier/2 n’a aucune table pour cela (seule '
    'abonnements.version_conditions existe), et aucun écran de l’éditeur ne publie une nouvelle version. Recommandation '
    '(option a) : deux tables nouvelles de acces/inscription (versions_conditions_generales, '
    'acceptations_conditions_generales), et la publication d’une version par une procédure de l’éditeur, dans '
    'editeur/a-traiter, à dessiner et à faire accepter par l’éditeur.',
    'Points ouverts — chemins (toutes les parties du groupe) : cahier/5 § 2.4 ne dit pas où vont les contrôleurs et les '
    'vues des pages publiques et de la connexion ; le code existant les met dans app/Http/Controllers/ et '
    'resources/views/<sujet>/. Recommandation (option a) : app/Http/Controllers/SitePublic/, app/Http/Controllers/Auth/ '
    'et resources/views/site-public/, à ajouter à § 2.4. De même, app/Filament/Editeur/ (panneau de la garde editeur, '
    '§ 2.6, L84, en-tête de administration-de-l-editeur.md) manque à § 2.4, qui ne nomme que App, Societe, Cabinet et '
    'Concerns : à y ajouter.',
    'Points ouverts — editeur/abonnements : le prestataire d’encaissement de l’éditeur est encore ouvert (Q24.4) ; aucun '
    'dossier app/Integrations/ ne lui est donné avant la réponse (§ 2.4 ne connaît que Sirene, Rne, Vies, Pdp, Antivirus, '
    'Courriel, EnvoiRecommande et Ordre).',
    'Points ouverts — site-public/demonstration : l’endroit d’où la maquette publiée est servie (domaine et hébergeur, '
    'S117, « Attend le choix de l’éditeur » de L88) ; la partie garde les chemins de l’en-tête de demonstration.md '
    '(**/*{Demonstration,Demo}*), qui couvrent l’ancien site de démonstration que L01 retire (demonstration.md:19) et '
    'les tests de L88, et les tests en navigateur de SP11.',
    'site-public/aide-et-contact : ecrans.md:75 dit la page « Aide et contact » « sans formulaire » ; le formulaire de la '
    'demande de récupération ou de transfert est une page à part (E25.5-aide-et-contact-formulaire), ouverte par '
    '« Faire la demande », comme le dit l’annotation de E25.5-aide-et-contact-demande (« Cette page n’a pas de '
    'formulaire » reste vraie) : pas de contradiction, la partie décrit les deux pages.',
    'Éditeur : administration-de-l-editeur.md:97 va dans commun/espace-de-l-editeur, pas dans editeur/societes : sa '
    'première phrase dit ce que la fiche d’une société montre de son abonnement (editeur/societes, N25.4 et N25.21), sa '
    'seconde qui lit « Factures de PILIQI » (editeur/abonnements) ; une ligne ne se coupe pas. La page « Factures de '
    'PILIQI », absente du menu de l’éditeur, est l’écran « Abonnements et factures » de editeur/abonnements.',
    'Éditeur : « Opérateurs », la connexion de l’opérateur et son profil, qui ouvrent des données différentes, sont trois '
    'parties (editeur/operateurs, editeur/connexion, editeur/profil) ; le bloc « Opérateurs » '
    '(administration-de-l-editeur.md:20-29), qui vaut pour les trois et pour tout l’espace (rôles, gestes graves), est '
    'entier dans commun/espace-de-l-editeur, comme les blocs « Gestes à deux personnes » (l. 30-35), « Procédures à '
    'l’écran » (l. 61-66), « Statistiques et journaux du système » (l. 68-71) et « Sécurité de l’espace » (l. 72-73) ; '
    'chaque écran de l’ancienne partie editeur/operateurs est listé dans « ecrans ».',
    'commun/ecrans-et-gestes perd cabinets.md:39-40 (environ 1 250 caractères), parties dans commun/cabinets-et-liens ; ecrans.md fait à lui seul 36 461 '
    'caractères : s’il dépassait 40 000 à l’assemblage, la coupe revient à l’orchestrateur. commun/outillage porte '
    '« **/*.php » pour que les consignes de Laravel Boost (laravel-boost/laravel-boost.md:7-139) se lisent pour tout '
    'fichier PHP ; il garde outillage.md:74 (phrase de Scaleway du site public, sous-puce de outillage.md:23), que les '
    'parties du site public lisent.',
    'Les 9 lignes « changee » de commun:organisation (nouveau-piliqi.md:30, 31, 34 ; organisation-du-travail.md:23, 50, '
    '52, 53, 54, 55) sont relues : elles restent dans commun/organisation et sont listées dans « regles ».',
]

# ---------------------------------------------------------------- sortie
for p in parties:
    p['vient_de'] = vient[p['id']]
ordre = ['id', 'titre', 'espace', 'boutons', 'vient_de', 'description', 'paths', 'communs', 'lots']
sortie = {
    'groupe': 'autres',
    'parties': [{k: p[k] for k in ordre} for p in parties],
    'parties_d_autres_espaces': autres,
    'communs_proposes': [{k: c[k] for k in ('id', 'sujet', 'vient_de', 'paths', 'taille_estimee')}
                         for c in communs_proposes],
    'ecrans': ecrans_sortie,
    'regles': regles_sortie,
    'remarques': remarques,
}
with open(SORTIE, 'w', encoding='utf-8') as f:
    json.dump(sortie, f, ensure_ascii=False, indent=2)
    f.write('\n')
print('parties', len(parties), 'communs', len(communs_proposes), 'écrans', len(ecrans_sortie), 'lignes',
      len(regles_sortie))
for c in communs_proposes:
    print(c['id'], c['taille_estimee'])
