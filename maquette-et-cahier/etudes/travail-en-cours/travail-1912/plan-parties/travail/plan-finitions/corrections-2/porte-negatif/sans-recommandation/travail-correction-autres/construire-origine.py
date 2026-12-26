"""Construit decoupage/autres.json : acces, editeur, site public et fichiers communs.

Lit les relevés (lignes-regles.tsv, ecrans-par-partie.tsv), applique les décisions
de découpage écrites ci-dessous, liste chaque écran et chaque ligne des anciennes
parties coupées, puis écrit le fichier.
"""
import csv
import json
import re
from collections import Counter, defaultdict

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
H = '/tmp/claude-0/s/776445562285/scratchpad/historique/parties'
SORTIE = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail-correction-autres/origine.json'

lignes = list(csv.DictReader(open(f'{P}/donnees/lignes-regles.tsv', encoding='utf-8'), delimiter='\t'))
ecrans = list(csv.DictReader(open(f'{H}/ecrans-par-partie.tsv', encoding='utf-8'), delimiter='\t'))
texte = {l['id']: l['texte'] for l in lignes}
ancienne_r = {l['id']: l['partie_etude'] for l in lignes}
ancienne_e = {e['chemin']: e['partie proposée'] for e in ecrans}

MES_ANCIENNES = sorted({p for p in list(ancienne_r.values()) + list(ancienne_e.values())
                        if p.startswith(('acces/', 'editeur/', 'site-public/', 'commun:', 'commun/'))})

# ---------------------------------------------------------------- communs utilisés par les parties
BASE = ['commun/isolation', 'commun/developpement-et-securite', 'commun/ecrans-et-gestes',
        'commun/vitesse-et-tables-de-totaux', 'commun/emails-audit-et-fichiers', 'commun/outillage',
        'commun/organisation']


def communs(*plus):
    return BASE + [c for c in plus if c not in BASE]


def globs(*noms):
    """Les deux formes des en-têtes de règles : fichier dont le nom porte le mot, et dossier qui le porte."""
    corps = ','.join(noms)
    motif = '{' + corps + '}' if len(noms) > 1 else corps
    return [f'**/*{motif}*', f'**/*{motif}*/**']


def entete(fichier):
    """Les chemins (paths) de l'en-tête d'un fichier de règles."""
    lignes_f = open(f'/home/user/piliqiediteur/.claude/rules/{fichier}', encoding='utf-8').read().split('\n')
    sortie, dedans = [], False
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


SITE = ['commun/developpement-et-securite', 'commun/ecrans-et-gestes', 'commun/outillage', 'commun/organisation']

# ---------------------------------------------------------------- parties
TOUS_COMPTES = ('propriétaire, administrateur, responsable, vendeur, observateur, expert-comptable déclaré, '
                'membres du cabinet')
OA = 'administrateur de l’éditeur, opérateur'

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
                      'demandes_inscription, codes_confirmation, versions et acceptations des conditions générales '
                      '(comptes-et-equipe.md, bloc « Conditions générales ») ; crée societes, etablissements, users '
                      'du propriétaire. La saisie du code du courrier (K1–K6) est dans societe/verification ; le '
                      'contrôle Sirene de chaque établissement et le courrier recommandé, dans la partie de la '
                      'vérification de la société. E-mails : EM01 (lien), EM02 (accusé), EM07 (clôture).'),
         communs=communs('commun/conservation', 'commun/demandes-repetees'),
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
                      'durée, « Rester connecté », double authentification (TOTP, dix codes de secours, mise en '
                      'service à la première connexion, rappel du secret professionnel d’un membre du cabinet, code '
                      'redemandé pour les gestes sensibles, appareil de confiance), « Plus de code », premier mot de '
                      'passe, mot de passe oublié, accès perdu et redonné, alertes de sécurité (e-mails EM04, EM05, '
                      'EM08 à EM10e), nouvelle version des conditions générales acceptée à la connexion (C6 ; sa '
                      'règle est dans acces/inscription, comptes-et-equipe.md:24), fin de session (C1). Tables : '
                      'users (identifiant, mot de passe), sessions, password_reset_tokens, doubles_authentifications, '
                      'codes_de_secours. La connexion des opérateurs de l’éditeur est dans editeur/operateurs ; la '
                      'récupération de l’accès du propriétaire, dans editeur/recuperations.'),
         communs=communs('commun/conservation', 'commun/demandes-repetees'),
         lots=['L07', 'L04', 'L08', 'L87']),
    dict(id='acces/profil', titre='Votre profil', espace='acces',
         boutons=[
             dict(libelle='Votre profil', sorte='entrée de menu', comptes=TOUS_COMPTES + ' (menu du compte)'),
             dict(libelle='Vos appareils et connexions', sorte='sous-menu', comptes=TOUS_COMPTES),
             dict(libelle='Télécharger mes données', sorte='sous-menu', comptes=TOUS_COMPTES),
         ],
         description=('Nom, adresse e-mail (confirmation de la nouvelle adresse, e-mails EM03 et EM03b) et mot de '
                      'passe, double authentification gérée depuis le profil (mise en service, changement '
                      'd’application, nouveaux codes de secours, désactivation), postes reconnus en lecture, appareils '
                      'et connexions, « Télécharger mes données » du compte. « Mes véhicules » et la page « Postes '
                      'reconnus » sont dans d’autres parties (parties_d_autres_espaces). Le profil d’un opérateur de '
                      'l’éditeur est dans editeur/operateurs. Il lit aussi le bloc « Connexion » de acces/connexion '
                      '(connexion-et-securite.md:20-52), qui règle la double authentification.'),
         communs=communs('commun/conservation', 'commun/demandes-repetees'),
         lots=['L07', 'L80']),
    # ------------------------------------------------------------ éditeur
    dict(id='editeur/tableau-de-bord', titre='Tableau de bord de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Tableau de bord', sorte='entrée de menu', comptes=OA)],
         description=('Page d’arrivée de l’espace de l’éditeur : ce qui attend (gestes à approuver, procédures, '
                      'récupérations, ouvertures demandées, alertes), vue selon le rôle. Porte aussi l’introduction '
                      'du thème (administration-de-l-editeur.md:14, questions Q25.7 et Q25.10 ouvertes, qui valent '
                      'pour tout l’espace), l’étape 13 de la feuille de route (l. 18), NIS 2 (l. 75) et S167 '
                      '(lois-a-relire.md:185, 187). Aucune table à elle : elle lit les tables des autres parties de '
                      'l’éditeur.'),
         communs=communs(),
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
                      'société, de ses établissements et de ses comptes sans donnée d’activité, mise en demeure, '
                      'suspension et levée par l’éditeur (e-mails EM25.8 et EM25.9), formule propre à une société. '
                      'Tables : suspensions_societe (et les lectures permises hors portée des lignes 83-88). Les '
                      'formulaires des procédures ouverts depuis la fiche sont dans editeur/a-traiter.'),
         communs=communs('commun/demandes-repetees', 'commun/conservation'),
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
                      'Z, territoire, référentiel) et leurs modèles ; règles du registre des violations et de la '
                      'transmission d’une demande d’une personne (l. 65-66, sous-points de « Procédures à l’écran »), '
                      'lues aussi par editeur/violations-et-demandes, qui a le formulaire de la transmission. '
                      'Tables : gestes_a_deux, actions_traitees_editeur. E-mails EM25.10. Tient aussi la ligne '
                      'administration-de-l-editeur.md:32 (formule propre, sous-point des gestes à deux).'),
         communs=communs('commun/demandes-repetees', 'commun/conservation', 'commun/calculs'),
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
         description=('Demande reçue depuis « Aide et contact » (le formulaire public est dans '
                      'site-public/aide-et-contact), pièces, courrier recommandé et son code, opposition de sept jours, '
                      'décision à deux, récupération ou transfert forcé par invitation, e-mails EM25 à EM25.7. Tables : '
                      'demandes_recuperation, pieces_demande_recuperation, recuperations_propriete.'),
         communs=communs('commun/demandes-repetees', 'commun/conservation'),
         lots=['L84']),
    dict(id='editeur/ouvertures', titre='Ouvertures : accès de l’éditeur aux données d’une société', espace='editeur',
         boutons=[
             dict(libelle='Ouvertures', sorte='entrée de menu', comptes=OA),
             dict(libelle='Lecture dans le cadre rouge', sorte='page hors menu', comptes=OA),
         ],
         description=('Ouverture demandée par le propriétaire, pour un incident ou une réquisition, prise, lecture '
                      'seule dans le cadre rouge, pages jamais lues, fin, réquisition cachée ; e-mails EM25.1 à EM25.3. '
                      'Tables : ouvertures_editeur, lectures_ouverture. Tient la ligne administration-de-l-editeur.md:44 '
                      '(ce que voit le propriétaire dans « Assistance de PILIQI »), sous-point de la règle de '
                      'l’ouverture : la page « Assistance de PILIQI » de la société la lit ici.'),
         communs=communs('commun/isolation-espace-de-la-societe', 'commun/demandes-repetees', 'commun/conservation'),
         lots=['L84']),
    dict(id='editeur/abonnements', titre='Abonnements et factures de PILIQI', espace='editeur',
         boutons=[dict(libelle='Abonnements', sorte='entrée de menu', comptes=OA)],
         description=('Vue du mois des abonnements, factures et avoirs de PILIQI, virement reçu noté. Tables : '
                      'factures_editeur, lignes_facture_editeur, paiements_factures_editeur, series_factures_editeur, '
                      'relances_factures_editeur (le reste des abonnements est dans les parties de la société).'),
         communs=communs('commun/demandes-repetees', 'commun/conservation', 'commun/calculs'),
         lots=['L83', 'L84']),
    dict(id='editeur/attestations', titre='Attestations de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Attestations', sorte='entrée de menu', comptes=OA)],
         description=('Attestation par établissement et par version majeure, modèle signé par le représentant légal, '
                      'copie redonnée. Tables : attestations_editeur, modeles_attestation_editeur.'),
         communs=communs('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/violations-et-demandes', titre='Violations et demandes transmises', espace='editeur',
         boutons=[dict(libelle='Violations et demandes', sorte='entrée de menu', comptes=OA)],
         description=('Registre des violations de l’éditeur, fiche d’une violation, demandes des personnes '
                      'transmises à une société, avec le formulaire de la procédure « Transmettre une demande d’une '
                      'personne » (N25.8 et N25.17, même geste). Tables : violations_editeur, demandes_personnes. Les règles du '
                      'registre et de la transmission tenues à l’écran (administration-de-l-editeur.md:65-66) sont '
                      'dans editeur/a-traiter, avec leur ligne mère « Procédures à l’écran ».'),
         communs=communs('commun/conservation', 'commun/demandes-repetees'),
         lots=['L80', 'L84', 'L82']),
    dict(id='editeur/journal-de-l-editeur', titre='Journal de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Journal de l’éditeur', sorte='entrée de menu', comptes=OA)],
         description=('Journal chaîné de chaque acte, durées de conservation, vérification de chaque nuit, tâches '
                      'de la nuit de l’éditeur. Tables : journal_editeur, tetes_journal_editeur.'),
         communs=communs('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/operateurs', titre='Opérateurs de l’éditeur, leur connexion et leur profil', espace='editeur',
         boutons=[
             dict(libelle='Opérateurs', sorte='entrée de menu', comptes='administrateur de l’éditeur'),
             dict(libelle='Connexion de l’opérateur (sous-domaine de l’éditeur)', sorte='page hors menu',
                  comptes=OA + ', compte limité à l’approbation'),
             dict(libelle='Votre profil (menu du compte de l’opérateur)', sorte='entrée de menu', comptes=OA),
             dict(libelle='Déconnexion', sorte='entrée de menu', comptes=OA),
         ],
         description=('Comptes d’opérateurs (table, garde, sous-domaine et cookie à part), rôles, invitation de 24 '
                      'heures et première connexion, connexion par mot de passe et application ou clé de sécurité, '
                      'sessions de 15 minutes et 8 heures, revue trimestrielle, second facteur perdu, commande du '
                      'serveur, adresses IP autorisées, sécurité de l’espace, compte Stripe de la plateforme. Le bloc '
                      '« Opérateurs » (l. 20-29) reste entier : la connexion n’en est pas séparée. Tables : '
                      'operateurs_editeur, cles_securite_editeur, sessions_editeur. E-mail EM25.12.'),
         communs=communs('commun/demandes-repetees', 'commun/conservation'),
         lots=['L84', 'L87']),
    dict(id='editeur/journaux-du-systeme', titre='Journaux du système', espace='editeur',
         boutons=[dict(libelle='Journaux du système', sorte='entrée de menu', comptes='administrateur de l’éditeur')],
         description=('Journaux du système, sans donnée personnelle, effacés un an après leur écriture ; page refusée '
                      'à un opérateur simple. Table : journaux_systeme. Ses règles (administration-de-l-editeur.md:70-71) '
                      'sont dans editeur/statistiques, avec leur ligne mère (l. 68), qui ne se coupe pas.'),
         communs=communs('commun/conservation'),
         lots=['L84']),
    dict(id='editeur/statistiques', titre='Statistiques de l’éditeur', espace='editeur',
         boutons=[dict(libelle='Statistiques', sorte='entrée de menu', comptes='administrateur de l’éditeur')],
         description=('Nombres des jours affichés, lus sur totaux_ventes_jour et l’index des états, jamais par société '
                      'ni un montant, « moins de 10 » sous 10 ; page refusée à un opérateur simple. Tient le bloc '
                      '« Statistiques et journaux du système » (l. 68-71), dont les l. 70-71 valent aussi pour '
                      'editeur/journaux-du-systeme, et la l. 93.'),
         communs=communs(),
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
         communs=communs('commun/demandes-repetees'),
         lots=['L84', 'L87']),
    # ------------------------------------------------------------ site public
    dict(id='site-public/presentation', titre='Pages de présentation du site public', espace='site-public',
         boutons=[
             dict(libelle='Accueil (logo PILIQI)', sorte='page publique', comptes='visiteur'),
             dict(libelle='Ce que fait PILIQI', sorte='page publique', comptes='visiteur'),
             dict(libelle='Pour votre activité', sorte='page publique', comptes='visiteur'),
             dict(libelle='Facture électronique', sorte='page publique', comptes='visiteur'),
             dict(libelle='Caisse sécurisée', sorte='page publique', comptes='visiteur'),
             dict(libelle='Cabinets', sorte='page publique', comptes='visiteur'),
             dict(libelle='Sécurité et données', sorte='page publique', comptes='visiteur'),
             dict(libelle='Avec votre comptable', sorte='page publique', comptes='visiteur'),
             dict(libelle='Commencer', sorte='page publique', comptes='visiteur'),
         ],
         description=('Pages de texte du site public, même vue et aucune donnée (une partie pour toutes) : images '
                      'SP1 à SP7, SP9 et SP13 de maquette-et-cahier/en-cours/site-public/ (absentes du relevé des '
                      'écrans). En-tête et pied communs à tout le site public. La phrase « Vos données et leurs '
                      'sauvegardes sont hébergées en France, chez Scaleway. » est dans commun/outillage '
                      '(outillage.md:74, avec sa ligne mère). Texte rédigé depuis cahier/9-site-public/.'),
         communs=SITE,
         lots=['L110', 'L88']),
    dict(id='site-public/abonnements', titre='Page publique des abonnements', espace='site-public',
         boutons=[dict(libelle='Abonnements', sorte='page publique', comptes='visiteur')],
         description=('Image SP8 (absente du relevé des écrans) : les formules publiques, en vigueur et à venir, '
                      'lues dans formules_abonnement, jamais une formule propre à une société.'),
         communs=SITE + ['commun/vitesse-et-tables-de-totaux'],
         lots=['L110', 'L83']),
    dict(id='site-public/aide-et-contact', titre='Aide et contact, aide geste par geste', espace='site-public',
         boutons=[
             dict(libelle='Aide et contact (pied du site public, lien « Aide » des pages de connexion et des e-mails)',
                  sorte='page publique', comptes='visiteur, ' + TOUS_COMPTES),
             dict(libelle='L’aide, geste par geste', sorte='page publique', comptes='visiteur, ' + TOUS_COMPTES),
         ],
         description=('Page publique « Aide et contact » (N13, SP10), dont le formulaire de la demande de '
                      'récupération de l’accès (N13-aide-et-contact-recuperation), qui écrit demandes_recuperation '
                      'et pieces_demande_recuperation de editeur/recuperations ; pages d’aide SP14 à SP16 (absentes du '
                      'relevé des écrans), recherche faite dans le navigateur. « Aide et contact » et « Écrire à '
                      'l’éditeur » du menu du compte connecté sont dans la partie de l’assistance de la société.'),
         communs=SITE + ['commun/emails-audit-et-fichiers', 'commun/isolation', 'commun/conservation'],
         lots=['L108', 'L84']),
    dict(id='site-public/demonstration', titre='Démonstration publique', espace='site-public',
         boutons=[
             dict(libelle='Essayer la démonstration', sorte='page publique', comptes='visiteur'),
             dict(libelle='Démonstration (pied du site public)', sorte='page publique', comptes='visiteur'),
         ],
         description=('La maquette servie en fichier statique sur son propre domaine, données fictives fixes, rien '
                      'envoyé ni gardé, sans l’espace de l’éditeur ; image SP11 (absente du relevé des écrans).'),
         communs=['commun/organisation', 'commun/outillage', 'commun/ecrans-et-gestes'],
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
                      '« Abonnement » des conditions. Versions et acceptations : comptes-et-equipe.md, bloc « Conditions '
                      'générales », dans acces/inscription.'),
         communs=SITE,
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
             dict(libelle='Thème clair ou sombre', sorte='sans bouton', comptes=TOUS_COMPTES),
         ],
         description=('Le menu du compte des trois espaces et de l’espace de l’éditeur (E14.1, E26.1, E26.2, F26.20, '
                      'N26.2, N26.8, N26.21, R26.1) : changement d’espace, d’établissement, profil, informations '
                      'légales, thème, déconnexion. Règles : ecrans.md:74-79, dans commun/ecrans-et-gestes ; chaque '
                      'entrée mène à sa partie.'),
         communs=communs(),
         lots=['L06', 'L07']),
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
# Editeur, Abonnements, Rgpd sont ajoutés par les lots ; Demonstration se retire en L01.
AUTH = ['app/Domain/Tenancy/**', 'app/Models/User.php', 'app/Filament/App/Pages/Auth/**']
ED = ['app/Domain/Editeur/**', 'app/Filament/Editeur/**', 'tests/Feature/Editeur/**', 'tests/Browser/Editeur/**']
PUB = ['resources/views/site-public/**', 'app/Http/Controllers/SitePublic/**', 'tests/Feature/SitePublic/**',
       'tests/Browser/SitePublic/**']
CHEMINS = {
    'acces/inscription': union(['app/Domain/Tenancy/**', 'app/Integrations/Sirene/**', 'app/Http/Controllers/Inscription/**',
                                'routes/web.php', 'tests/Feature/Tenancy/**', 'tests/Feature/Inscription/**',
                                'tests/Browser/Inscription/**'],
                               globs('Inscription', 'DemandeInscription', 'CodeConfirmation', 'ConditionsGenerales',
                                     'TypeActivite', 'Sirene')),
    'acces/connexion': union(AUTH, ['app/Http/Controllers/Auth/**', 'tests/Feature/Connexion/**',
                                    'tests/Browser/Connexion/**'],
                             globs('Connexion', 'MotDePasse', 'Identifiant', 'Session', 'Authentification', 'Secours',
                                   'Appareil', 'AlerteSecurite')),
    'acces/profil': union(AUTH, ['tests/Feature/Profil/**', 'tests/Browser/Profil/**'],
                          globs('Profil', 'NouvelleAdresse', 'AppareilsEtConnexions', 'TelechargerMesDonnees')),
    'editeur/tableau-de-bord': union(['app/Filament/Editeur/Pages/TableauDeBord*', 'tests/Feature/Editeur/TableauDeBord*',
                                      'tests/Browser/Editeur/TableauDeBord*']),
    'editeur/societes': union(['app/Filament/Editeur/Resources/Societe*/**', 'tests/Feature/Editeur/Societes/**',
                               'tests/Browser/Editeur/Societes/**'],
                              globs('SuspensionSociete', 'SuspensionEtablissement', 'MiseEnDemeure', 'FormulePropre',
                                    'InterventionDeLEditeur')),
    'editeur/a-traiter': union(['app/Filament/Editeur/Pages/ATraiter*', 'app/Console/Commands/Editeur/**',
                                'tests/Feature/Editeur/Procedures/**', 'tests/Browser/Editeur/Procedures/**'],
                               globs('GesteADeux', 'ProcedureEditeur', 'ActionTraitee', 'ModeleProcedure')),
    'editeur/recuperations': union(['app/Filament/Editeur/Resources/Recuperation*/**',
                                    'tests/Feature/Editeur/Recuperations/**', 'tests/Browser/Editeur/Recuperations/**'],
                                   globs('DemandeRecuperation', 'RecuperationPropriete', 'PieceDemandeRecuperation',
                                         'Opposition')),
    'editeur/ouvertures': union(['app/Filament/Editeur/Resources/Ouverture*/**', 'tests/Feature/Editeur/Ouvertures/**',
                                 'tests/Browser/Editeur/Ouvertures/**'],
                                globs('OuvertureEditeur', 'LectureOuverture', 'CadreRouge')),
    'editeur/abonnements': union(['app/Domain/Editeur/Facturation/**', 'app/Integrations/EncaissementEditeur/**',
                                  'app/Filament/Editeur/Resources/FactureEditeur*/**', 'tests/Feature/Editeur/Abonnements/**',
                                  'tests/Browser/Editeur/Abonnements/**'],
                                 globs('FactureEditeur', 'FacturesEditeur', 'AvoirEditeur', 'VirementRecu')),
    'editeur/attestations': union(['app/Filament/Editeur/Resources/Attestation*/**', 'tests/Feature/Editeur/Attestations/**',
                                   'tests/Browser/Editeur/Attestations/**'],
                                  globs('AttestationEditeur', 'ModeleAttestation')),
    'editeur/violations-et-demandes': union(['app/Filament/Editeur/Resources/Violation*/**', 'app/Domain/Rgpd/**',
                                             'tests/Feature/Editeur/Violations/**', 'tests/Browser/Editeur/Violations/**'],
                                            globs('ViolationEditeur', 'DemandePersonne', 'Violation')),
    'editeur/journal-de-l-editeur': union(['app/Filament/Editeur/Pages/Journal*', 'tests/Feature/Editeur/Journal/**',
                                           'tests/Browser/Editeur/Journal/**'],
                                          globs('JournalEditeur', 'TeteJournalEditeur', 'TetesJournalEditeur')),
    'editeur/operateurs': union(['app/Filament/Editeur/Resources/Operateur*/**', 'app/Filament/Editeur/Pages/Auth/**',
                                 'app/Http/Controllers/Editeur/**', 'config/editeur.php', 'config/auth.php',
                                 'tests/Feature/Editeur/Operateurs/**', 'tests/Browser/Editeur/Operateurs/**'],
                                globs('OperateurEditeur', 'SessionEditeur', 'CleSecuriteEditeur', 'AdresseIp')),
    'editeur/journaux-du-systeme': union(['app/Filament/Editeur/Pages/JournauxDuSysteme*',
                                          'tests/Feature/Editeur/JournauxDuSysteme*', 'tests/Browser/Editeur/JournauxDuSysteme*'],
                                         globs('JournalSysteme', 'JournauxSysteme', 'JournauxDuSysteme')),
    'editeur/statistiques': union(['app/Filament/Editeur/Pages/Statistiques*', 'tests/Feature/Editeur/Statistiques*',
                                   'tests/Browser/Editeur/Statistiques*'], globs('Statistique')),
    'editeur/maintenances': union(['app/Filament/Editeur/Resources/Maintenance*/**', 'app/Http/Middleware/*Maintenance*',
                                   'tests/Feature/Editeur/Maintenances/**', 'tests/Browser/Editeur/Maintenances/**'],
                                  globs('Maintenance')),
    'site-public/presentation': union(PUB, ['routes/web.php']),
    'site-public/abonnements': union(['resources/views/site-public/abonnements*',
                                      'app/Http/Controllers/SitePublic/Abonnements*', 'tests/Feature/SitePublic/Abonnements*',
                                      'tests/Browser/SitePublic/Abonnements*'], globs('FormuleAbonnement', 'FormulesPubliques')),
    'site-public/aide-et-contact': union(['resources/views/site-public/aide/**', 'app/Http/Controllers/SitePublic/Aide*',
                                          'tests/Feature/SitePublic/Aide*', 'tests/Browser/SitePublic/Aide*'],
                                         globs('AideEtContact', 'PageAide', 'EcrireALEditeur')),
    'site-public/demonstration': union(entete('demonstration.md'), ['maquette-et-cahier/maquette/**']),
    'site-public/mentions-legales': ['resources/views/site-public/mentions-legales*',
                                     'tests/Browser/SitePublic/MentionsLegales*'],
    'site-public/politique-de-confidentialite': ['resources/views/site-public/politique-de-confidentialite*',
                                                 'tests/Browser/SitePublic/PolitiqueDeConfidentialite*'],
    'site-public/conditions-generales': union(['resources/views/site-public/conditions-generales*',
                                               'tests/Browser/SitePublic/ConditionsGenerales*'], globs('ConditionsGenerales')),
    'site-public/cookies-et-traceurs': ['resources/views/site-public/cookies-et-traceurs*',
                                        'tests/Browser/SitePublic/CookiesEtTraceurs*'],
    'site-public/sous-traitance': union(['resources/views/site-public/sous-traitance*', 'app/Domain/Rgpd/**',
                                         'tests/Browser/SitePublic/SousTraitance*'],
                                        globs('SousTraitant', 'SousTraitance')),
    'commun/menu-du-compte': union(['app/Filament/Concerns/**', 'tests/Browser/MenuDuCompte/**'], globs('MenuDuCompte')),
    'commun/cloche': union(['app/Domain/Tenancy/**', 'app/Notifications/**', 'app/Filament/Concerns/**',
                            'tests/Feature/Notifications/**', 'tests/Browser/Cloche/**'], globs('Cloche', 'Notification')),
    'commun/recherche': union(['app/Domain/Recherche/**', 'app/Filament/Concerns/**', 'tests/Browser/Palette/**'],
                              globs('Palette', 'Recherche')),
    'commun/coquille-des-ecrans': union(['app/Providers/Filament/**', 'app/Filament/Concerns/**', 'resources/views/errors/**',
                                         'resources/css/**', 'bootstrap/app.php', 'tests/Browser/Coquille/**'],
                                        globs('Coquille', 'PageDuServeur', 'Impression')),
    'commun/veille-et-mises-a-jour': union(['app/Filament/**/Pages/Veille*', 'database/migrations/*versions_des_regles*',
                                            'tests/Browser/Veille/**'],
                                           globs('VersionDesRegles', 'VersionsDesRegles', 'Veille')),
}
for p in parties:
    p['paths'] = CHEMINS[p['id']]
IDS = [p['id'] for p in parties]
assert len(IDS) == len(set(IDS))

# ---------------------------------------------------------------- fichiers communs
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
    dict(id='commun/calculs', sujet='Calcul des montants : sommes enregistrées, arrondis, lois des taux',
         vient_de=['commun:calculs'],
         paths=['app/Domain/Tva/**']),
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
]
CIDS = [c['id'] for c in communs_proposes]
assert not set(CIDS) & set(IDS)

# ---------------------------------------------------------------- vient_de des parties
vient = {
    'acces/inscription': ['acces/inscription', 'acces/connexion', 'commun/ecrans-et-gestes'],
    'acces/connexion': ['acces/connexion', 'acces/profil'],
    'acces/profil': ['acces/profil'],
    'editeur/tableau-de-bord': ['editeur/tableau-de-bord'],
    'editeur/societes': ['editeur/societes'],
    'editeur/a-traiter': ['editeur/a-traiter', 'editeur/societes', 'editeur/operateurs', 'editeur/violations-et-demandes'],
    'editeur/recuperations': ['editeur/recuperations'],
    'editeur/ouvertures': ['editeur/ouvertures'],
    'editeur/abonnements': ['editeur/abonnements'],
    'editeur/attestations': ['editeur/attestations'],
    'editeur/violations-et-demandes': ['editeur/violations-et-demandes', 'editeur/societes'],
    'editeur/journal-de-l-editeur': ['editeur/journal-de-l-editeur'],
    'editeur/operateurs': ['editeur/operateurs', 'acces/connexion', 'acces/profil', 'commun/ecrans-et-gestes'],
    'editeur/journaux-du-systeme': ['editeur/journaux-et-statistiques', 'editeur/tableau-de-bord'],
    'editeur/statistiques': ['editeur/journaux-et-statistiques', 'editeur/tableau-de-bord'],
    'editeur/maintenances': ['editeur/maintenances', 'commun/ecrans-et-gestes'],
    'site-public/presentation': ['site-public/presentation'],
    'site-public/abonnements': ['site-public/presentation'],
    'site-public/aide-et-contact': ['editeur/recuperations'],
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
assert set(vient) == set(IDS), set(vient) ^ set(IDS)

# ---------------------------------------------------------------- écrans : règles de rangement


def base(chemin):
    return chemin.rsplit('/', 1)[-1][:-5]


def partie_ecran(chemin, anc):
    b = base(chemin)
    if anc == 'acces/connexion':
        if b in ('EM01-lien-inscription', 'EM07-inscription-close'):
            return 'acces/inscription'
        if b.startswith('N25.1-'):
            return 'editeur/operateurs'
        return 'acces/connexion'
    if anc == 'acces/profil':
        if re.match(r'D[1-5]-2fa-', b) or b in (
                'N2-mise-service-double-authentification-membre-cabi',
                'N2-mise-service-double-authentification-membre-cabi-apres',
                'N2b-confirmation-code-secours-place-code-application',
                'N2b-resultat-geste-confirme-code-double-authentifica'):
            return 'acces/connexion'
        if b == 'N26.21-profil-operateur-editeur':
            return 'editeur/operateurs'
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
            return 'editeur/operateurs'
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
    if not anc.startswith(('acces/', 'editeur/', 'site-public/', 'commun/')):
        continue
    nouv = partie_ecran(e['chemin'], anc)
    coupee = len(cibles_anc_norm.get(anc, ())) > 1
    if coupee or nouv != anc:
        ecrans_sortie.append({'chemin': e['chemin'], 'partie': nouv})

# ---------------------------------------------------------------- règles : rangement


def num(i):
    return int(i.rsplit(':', 1)[1])


def fich(i):
    return i.rsplit(':', 1)[0]


ADM = 'administration-de-l-editeur.md'


def partie_ligne(i, anc):
    f, n = fich(i), num(i)
    if anc == 'acces/connexion':
        return 'acces/connexion'
    if anc == 'acces/profil':
        return 'acces/profil'
    if anc == 'acces/inscription':
        return 'acces/inscription'
    if anc == 'editeur/operateurs':
        if f == ADM and n in (30, 31, 33, 34, 35):
            return 'editeur/a-traiter'
        return 'editeur/operateurs'
    if anc == 'editeur/journaux-et-statistiques':
        return 'editeur/statistiques'
    if anc == 'editeur/violations-et-demandes':
        if f == ADM and n in (65, 66):
            return 'editeur/a-traiter'
        return 'editeur/violations-et-demandes'
    if anc == 'societe/formules-et-fonctions' and i == f'{ADM}:32':
        return 'editeur/a-traiter'
    if anc == 'societe/assistance' and i == f'{ADM}:44':
        return 'editeur/ouvertures'
    if anc == 'site-public/pages-legales':
        if i == 'abonnements-formules.md:53':
            return 'site-public/conditions-generales'
        if f == 'donnees-personnelles.md' and n in (37, 38, 39):
            return 'site-public/sous-traitance'
        if i == 'donnees-personnelles.md:52':
            return 'site-public/politique-de-confidentialite'
        if f == 'lois-a-relire.md' and n in (189, 191):
            return 'site-public/mentions-legales'
    if anc == 'site-public/presentation':
        if i == 'abonnements.md:95':
            return 'site-public/abonnements'
        if i == 'outillage.md:74':
            return 'commun/outillage'
        if f == 'nouveau-piliqi.md' and n in (27, 37, 38, 39, 40):
            return 'site-public/presentation'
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


regles_sortie = []
for l in lignes:
    anc = l['partie_etude']
    i = l['id']
    if not (anc.startswith(('acces/', 'editeur/', 'site-public/', 'commun:')) or i in (f'{ADM}:32', f'{ADM}:44')):
        continue
    nouv = partie_ligne(i, anc)
    coupee = len(cibles_anc_norm.get(anc, ())) > 1
    changee = l['etat'] == 'changee'
    if coupee or nouv != anc.replace('commun:', 'commun/') or changee:
        regles_sortie.append({'id': i, 'partie': nouv})

# ---------------------------------------------------------------- tailles des fichiers communs
taille = Counter()
for l in lignes:
    anc = l['partie_etude']
    if anc.startswith(('acces/', 'editeur/', 'site-public/', 'commun:')):
        p = partie_ligne(l['id'], anc)
    elif l['id'] in (f'{ADM}:32', f'{ADM}:44'):
        p = partie_ligne(l['id'], anc)
    else:
        continue
    taille[p] += len(l['texte']) + 1
ENTETE = 1500
for c in communs_proposes:
    c['taille_estimee'] = taille[c['id']] + ENTETE

# ---------------------------------------------------------------- chemins des fichiers communs
# Réunion des en-têtes des fichiers de règles qui leur donnent au moins trois lignes (lois-a-relire.md seulement pour
# commun/calculs, dont les lois des taux viennent de lui), puis les chemins ajoutés ci-dessus ; chaque motif
# « **/*X* » reçoit aussi sa forme « **/*X*/** ».
sources = defaultdict(Counter)
for l in lignes:
    anc = l['partie_etude']
    if anc.startswith(('acces/', 'editeur/', 'site-public/', 'commun:')) or l['id'] in (f'{ADM}:32', f'{ADM}:44'):
        sources[partie_ligne(l['id'], anc)][l['fichier']] += 1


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
    for f, nb in sorted(sources[c['id']].items(), key=lambda kv: -kv[1]):
        if nb < 3:
            continue
        if f == 'lois-a-relire.md' and c['id'] != 'commun/calculs':
            continue
        entetes += entete(f)
    c['paths'] = deux_formes(union(entetes, c['paths']))
for p in parties:
    p['paths'] = deux_formes(p['paths'])

# ---------------------------------------------------------------- parties d'autres espaces
autres = [
    dict(bouton='Mes véhicules (dans « Votre profil »)', partie='societe/charges',
         raison='À confirmer par le groupe de la société. Véhicules et trajets du compte : données des indemnités '
                'kilométriques (charges-et-tva.md) ; '
                'acces/profil n’en garde que l’entrée de « Télécharger mes données » (connexion-et-securite.md:60).'),
    dict(bouton='Postes reconnus (lien du profil)', partie='etablissement/postes-reconnus',
         raison='La page « Postes reconnus » d’un établissement ; le profil ne les montre qu’en lecture.'),
    dict(bouton='Saisir le code du courrier (K1 à K6)', partie='societe/verification',
         raison='Validation de la société par le code du courrier recommandé, après l’inscription.'),
    dict(bouton='Lien d’invitation d’un cabinet (/invitation-cabinet/{jeton})', partie='societe/cabinet-comptable',
         raison='Écrans de l’invitation (N13.5) ; la règle de l’inscription par ce lien (comptes-et-equipe.md:30) '
                'reste dans acces/inscription.'),
    dict(bouton='Mes établissements (menu du compte)', partie='etablissement/tableau-de-bord',
         raison='Passage au panneau d’un établissement.'),
    dict(bouton='Administration de la société (menu du compte)', partie='societe/tableau-de-bord',
         raison='Passage à l’espace de la société.'),
    dict(bouton='Espace du cabinet (menu du compte)', partie='cabinet/accueil',
         raison='Passage à l’espace du cabinet.'),
    dict(bouton='Aide et contact, Écrire à l’éditeur (menu du compte connecté)', partie='societe/assistance',
         raison='Pages E21.5 et E25.5 de l’espace connecté ; la page publique « Aide et contact » est '
                'site-public/aide-et-contact (L108 décrit les deux).'),
    dict(bouton='Assistance de PILIQI (demande d’ouverture par le propriétaire)', partie='societe/assistance',
         raison='Côté société ; l’éditeur prend la demande dans editeur/ouvertures, qui tient la ligne '
                'administration-de-l-editeur.md:44.'),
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

remarques = [
    'Parties de cadre en espace « commun » (commun/menu-du-compte, commun/cloche, commun/recherche, '
    'commun/coquille-des-ecrans, commun/veille-et-mises-a-jour) : ce sont des parties à bouton, distinctes des fichiers '
    'communs de règles ; leurs règles restent dans commun/ecrans-et-gestes et commun/versions-des-regles-fiscales, '
    'parce que les lignes 25 à 105 de ecrans.md sont toutes des sous-points de la ligne 24 (« Écrans : … ») et ne se '
    'séparent pas d’elle.',
    'Site public : les pages de texte sans donnée (SP1 à SP7, SP9, SP13) forment une seule partie, site-public/presentation '
    '(même vue, aucune donnée, et une partie par page serait vide : ces images ne sont pas dans le relevé des écrans). '
    'Ont chacune leur partie les pages qui ont des données ou des règles à elles : abonnements, aide et contact (avec '
    'l’aide SP14 à SP16), démonstration, mentions légales, politique de confidentialité, conditions générales, cookies '
    'et traceurs, sous-traitance. « État du service » (SP12) n’a pas de partie : outillage.md:79-80 refuse cette page et '
    'son lien ; l’image est à retirer du site public.',
    'Aucun fichier commun nouveau : la ligne outillage.md:74 (phrase de Scaleway du site public) retourne dans '
    'commun/outillage, avec sa ligne mère (outillage.md:23) ; les lignes emails-audit-fichiers.md:35-36 (boîte de test '
    'des e-mails) vont dans commun/emails-audit-et-fichiers, avec leur ligne mère (emails-audit-fichiers.md:14) ; '
    'ecrans.md:90-91 vont dans commun/ecrans-et-gestes, avec ecrans.md:24.',
    'Les 13 fichiers communs gardent leurs noms ; vient_de « commun/<nom> » vaut aussi pour « commun:<nom> » des lignes. '
    'Tailles estimées (lignes + 1 500 caractères d’en-tête) toutes sous 40 000 ; commun/ecrans-et-gestes est le plus '
    'proche (voir sa taille) et ne se coupe pas : toutes ses lignes de ecrans.md sont des sous-points de la ligne 24. '
    'Le fichier ecrans.md fait à lui seul 36 461 caractères : s’il dépassait 40 000 à l’assemblage, la coupe revient à '
    'l’orchestrateur.',
    'commun/outillage porte « **/*.php » pour que les consignes de Laravel Boost (laravel-boost/laravel-boost.md:7-139) '
    'se lisent pour tout fichier PHP.',
    'Éditeur : la connexion, la première connexion, la session et le profil d’un opérateur sont dans editeur/operateurs, '
    'parce que leurs règles (administration-de-l-editeur.md:23-26) sont des sous-points de « Opérateurs » (l. 20) et '
    'portent sur les mêmes tables (operateurs_editeur, sessions_editeur, cles_securite_editeur).',
    'Éditeur : « Journaux du système » et « Statistiques », deux boutons aux données différentes, ont chacun leur '
    'partie ; leurs règles forment un seul bloc (l. 68-71), rangé entier dans editeur/statistiques, que '
    'editeur/journaux-du-systeme lit (l. 70-71).',
    'Éditeur : « Sécurité de l’espace » (administration-de-l-editeur.md:72-73 : sous-domaine, adresses IP, politique '
    'de contenu, gestes graves par heure, alertes, compte Stripe de la plateforme), dans editeur/operateurs, vaut pour '
    'chaque partie de l’éditeur, comme la ligne 14 : chaque partie de l’éditeur doit les lire.',
    'Site public : nouveau-piliqi.md:27 et 37-40 (ce que montre le site public, son aspect, la loi), dans '
    'site-public/presentation, valent pour chaque partie site-public/* : chacune doit les lire.',
    'Trou du plan de la base : comptes-et-equipe.md:23 veut que chaque version des conditions générales s’enregistre en '
    'ajout seul, avec son PDF et son empreinte SHA-256, et que chaque acceptation garde la version, mais cahier/2 n’a '
    'aucune table pour cela (seule abonnements.version_conditions existe). acces/inscription doit les ajouter (par '
    'exemple versions_conditions_generales et acceptations_conditions_generales), à faire accepter par l’éditeur.',
    '« Veille et mises à jour » : le groupe du cabinet la renvoie à commun/veille-et-mises-a-jour (cette partie), le '
    'groupe de la société à commun/versions-des-regles-fiscales (le fichier commun de ses règles) : la page est la '
    'partie commun/veille-et-mises-a-jour.',
    'Éditeur : les gestes à deux (l. 30-35, dont 32 tenue jusqu’ici par societe/formules-et-fonctions) et tous les '
    'formulaires des procédures (N25.8, modèles N25.6, e-mails EM25.10) vont dans editeur/a-traiter, d’où ils s’ouvrent ; '
    'les lignes 65-66 (registre des violations, transmission d’une demande) y vont aussi, sous-points de « Procédures à '
    'l’écran » (l. 61). La ligne 44 (ce que voit le propriétaire d’une ouverture) va dans editeur/ouvertures avec sa '
    'mère (l. 40).',
    'Éditeur : la ligne 97 nomme une page « Factures de PILIQI » qui n’est pas dans le menu de l’éditeur ; la partie '
    'editeur/abonnements (« Abonnements », écran « Abonnements et factures ») la porte.',
    'Éditeur : la ligne 14 (questions Q25.7 et Q25.10 ouvertes) est dans editeur/tableau-de-bord mais vaut pour tout '
    'l’espace de l’éditeur : chaque partie de l’éditeur doit la lire.',
    'Accès : comptes-et-equipe.md:24 (nouvelle version des conditions générales montrée à la connexion) reste dans '
    'acces/inscription avec sa mère (l. 21) ; acces/connexion, qui a les écrans C6, la lit là.',
    'Sous-points dont la ligne mère est dans la partie d’un autre groupe (déjà ainsi dans l’ancienne étude ; la mère est '
    'la première puce du thème, qui ne s’en sépare pas sans couper tout le fichier) : comptes-et-equipe.md:19-31 '
    '(acces/inscription) sous la l. 16 (comptes de la société) ; inscription-et-verification.md:19-23 et 47-50 '
    '(acces/inscription) sous la l. 18 (vérification de la société) ; comptes-et-equipe.md:94 '
    '(commun/emails-audit-et-fichiers) sous la l. 16 ; achats-et-stock.md:66 (commun/vitesse-et-tables-de-totaux) sous '
    'la l. 21 ; cabinets.md:39-40 (commun/ecrans-et-gestes) sous la l. 18, qui iraient mieux dans l’accueil du '
    'cabinet ; caisse-et-clotures.md:111 (commun/conservation) sous la l. 16 ; catalogue.md:69 '
    '(commun/ecrans-et-gestes) sous la l. 18 ; prix-et-tva.md:144-147 (commun/calculs) sous la l. 22. En sens inverse, '
    'des lignes d’autres groupes ont leur mère ici : connexion-et-securite.md:75-76 (postes reconnus) sous la l. 68 '
    '(acces/connexion) ; inscription-et-verification.md:74 sous la l. 64 (acces/inscription) ; '
    'emails-audit-fichiers.md:18-20, 28, 34 et 81 sous les l. 14 et 77 (commun/emails-audit-et-fichiers) ; '
    'outillage.md:76-77 sous la l. 23 (commun/outillage). Le contrôle des sous-puces de appliquer_decoupage.py les '
    'signalera : à trancher par l’orchestrateur (mère prise pour un titre de thème, ou ligne recopiée).',
    'Les 9 lignes « changee » de commun:organisation (nouveau-piliqi.md:30, 31, 34 ; organisation-du-travail.md:23, '
    '50, 52, 53, 54, 55) sont relues : elles restent dans commun/organisation et sont listées dans « regles ».',
    'commun/calculs (13 lignes, environ 2 900 caractères de règles) pourrait se fondre dans commun/calcul-des-ventes du '
    'groupe établissement : prix-et-tva.md:144-147 y rejoindraient leur ligne mère (l. 22), lois-a-relire.md:44-50 sont '
    'les lois du lot L16 « Calcul des ventes » et prix-et-tva.md:15-18 la façon de travailler de ce même fichier ; '
    'gardé ici tant que l’orchestrateur ne l’a pas décidé.',
    'Une partie de cadre (menu du compte, cloche, recherche) ne fait que mener : chaque entrée d’un menu ou chaque carte '
    'mène à la partie de sa page.',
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
print('anciennes parties vues :', MES_ANCIENNES)
