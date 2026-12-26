"""Génère parties/2/decisions.json à partir de l'inventaire et de la table de décisions ci-dessous.

Lancer :  python3 -I parties/2/outils/generer.py        (depuis moteur/)
Écrit seulement parties/2/decisions.json et parties/2/outils/_non_decides.txt.
"""
import collections
import json
import os
import re

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/2'
inv = json.load(open(RACINE + '/inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}


def norm(s):
    return re.sub(r'\s+', ' ', s or '').strip()


def P(cible, raison, **kw):
    d = {'decision': 'page', 'cible': cible, 'raison': raison}
    d.update(kw)
    return d


def H(cible, raison):
    return {'decision': 'hors', 'cible_hors': cible, 'raison': raison}


def A(ecran, raison):
    return {'decision': 'a_dessiner', 'ecran': ecran, 'raison': raison}


def AFF(raison):
    return {'decision': 'affichage', 'raison': raison}


def SELF(page, raison):
    return P(page, raison)


# ------------------------------------------------------------------ comptes (initiales)
def acct(page):
    c = PAGES[page]['compte'] or ''
    for k, v in (('CF C. Ferrand', 'CF'), ('EG É. Garnier', 'EG'), ('LF L. Fontaine Administrateur', 'LFA'),
                 ('LF L. Fontaine Propriétaire', 'LFP'), ('MV M. Vasseur', 'MV'), ('SH S. Haddad', 'SH'),
                 ('JL J. Lambert', 'JL'), ('JM J. Morel', 'JM'), ('SM S. Marchetti', 'SM'),
                 ('MJ M. Joseph', 'MJ'), ('LG L. Garnier', 'LG')):
        if c.startswith(k):
            return v
    return ''


# ------------------------------------------------------------------ pied de page public et en-tête public
PIED = {
    'mentions légales': H('2b:N9-mentions-legales', 'pied de page public : page « Mentions légales » dessinée en partie 2b'),
    'politique de confidentialité': H('2b:N10-politique-de-confidentialite', 'pied de page public : page dessinée en partie 2b'),
    'conditions générales d’utilisation': H('2b:N11-conditions-generales', 'pied de page public : page dessinée en partie 2b'),
    'aide': H('2b:N13-aide-et-contact', 'pied de page public : « Aide et contact » dessiné en partie 2b'),
    'p piliqi': P('C1-connexion', 'logo de l’en-tête public : la page d’accueil publique est la connexion'),
    'se connecter': P('C1-connexion', 'lien « Se connecter » de l’en-tête public : la page de connexion'),
}

# ------------------------------------------------------------------ étapes
A2 = {'A2-inscription-siren', 'A2-inscription-cabinet', 'A2-siren-pris', 'A2-siren-inconnu', 'A2-siren-ferme',
      'A2-cabinet-code', 'A2-repertoire-indisponible', 'A2-diffusion-partielle', 'A2-siren-invalide'}
A3 = {'A3-inscription-proprietaire', 'A3-inscription-erreurs', 'A3-inscription-adresse-exemple',
      'A3-inscription-champs-obligatoires'}

# menu : cibles « hors » par compte
TDB = {
    'CF': ('11:E11.5-accueil-de-la-societe', 'tableau de bord d’une société : dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)'),
    'EG': ('24:N24.11-premieres-etapes-votre-formule', 'tableau de bord du même compte (É. Garnier), dessiné en partie 24'),
    'LFA': ('24:E24.6-a-faire-vue-de-l-administrateur', 'tableau de bord du même compte (L. Fontaine, administrateur), partie 24'),
    'LFP': ('09:E9.8-a-faire-de-la-societe', 'tableau de bord de la même société (Mobile Express), dessiné en partie 9 pour le précédent propriétaire'),
    'MV': ('24:E24.8-premieres-etapes-rien-n-est-facture', 'société qui attend encore son code : son accueil est la liste des premières étapes, dessinée en partie 24 pour un autre compte (É. Garnier)'),
    'SH': ('09:E9.8-a-faire-de-la-societe', 'tableau de bord du même compte (S. Haddad), partie 9'),
    'JL': ('24:E24.8-premieres-etapes-rien-n-est-facture', 'société qui attend encore son code : son accueil est la liste des premières étapes, dessinée en partie 24 pour un autre compte (É. Garnier)'),
    'JM': ('24:E24.2-societe-suspendue-pour-impaye-proprietaire', 'tableau de bord du même compte (J. Morel, société suspendue), partie 24'),
    'SM': ('14:N14.3-bonjour-expert-comptable', 'accueil de l’expert-comptable, partie 14'),
}


def menu_decision(page, e):
    a = acct(page)
    lib = norm(e['libelle']).lower()
    if lib == 'comptes':
        return H('09:E9.10-comptes-autorisations-facture-electronique',
                 'écran « Comptes » : dessiné en partie 9 pour S. Haddad ; aucune page de la partie 2 ne le montre pour ce compte')
    if lib == 'vérification':
        if a == 'EG':
            return P('V2-verification-attente', 'même compte (É. Garnier) : la vérification de sa société, courrier parti (état normal avant la saisie du code)')
        if a == 'SH':
            return H('09:E9.15-verification-connexion-a-la-plateforme', 'écran « Vérification » du même compte (S. Haddad), dessiné en partie 9')
        if a == 'JL':
            return H('2c:VS2-verification-invitation-cabinet', 'écran « Vérification » du même compte (J. Lambert), dessiné en partie 2c')
        return H('24:E24.1-verification-validee-abonnement-proprietaire',
                 'écran « Vérification » d’une société validée : dessiné en partie 24 pour un autre compte (aucune page de cette partie ne le montre pour ce compte)')
    if lib == 'justificatifs':
        return A('Écran « Justificatifs » de l’expert-comptable déclaré (S. Marchetti)',
                 'aucune page d’aucune partie n’est un écran « Justificatifs » (« Pièces », partie 16, est une autre entrée du même menu) ; les règles disent que l’expert-comptable déclaré lit les justificatifs déposés (cabinet-hors-des-etablissements.md l. 38, isolation-cabinets.md l. 28)')
    # tableau de bord, en-tête de société
    if a == 'EG':
        return P('V1-premieres-etapes', 'même compte (É. Garnier) : l’accueil de la société est la liste des premières étapes')
    cible, raison = TDB[a]
    return H(cible, raison)


# ------------------------------------------------------------------ la table
def decide(page, e):  # noqa: C901
    z = e['zone']
    lib = norm(e['libelle'])
    k = lib.lower()
    i = e['i']
    a = acct(page)
    if z == 'menu':
        return menu_decision(page, e)

    # ---- affichage
    if k in ('afficher le mot de passe',):
        return AFF('œil du champ du mot de passe : change seulement l’affichage')
    if z == 'fenetre' and k in ('copier', 'imprimer', 'télécharger'):
        return AFF('geste de la fenêtre des codes de secours qui ne change pas l’écran (presse-papiers, impression ou fichier)')

    # ---- pied et en-tête publics
    if k in PIED and not (page.startswith('C') and k == 'se connecter'):
        return dict(PIED[k])

    # ---- inscription : type
    if page == 'A1-inscription-type' and k == 'continuer':
        return P('A1-inscription-type-refus', 'aucun type choisi : le refus « Choisissez le type d’activité de votre société. »')
    if page == 'A1-inscription-type-choisi' and k == 'continuer':
        return P('A2-inscription-siren', 'le type est choisi : l’étape 2, le SIREN lu au répertoire')
    if page == 'A1-inscription-type-refus' and k == 'continuer':
        return SELF(page, 'toujours aucun type choisi : le même refus')
    if page in ('A2-inscription-siren', 'A2-inscription-cabinet', 'A2-diffusion-partielle') and k == 'continuer':
        return P('A3-inscription-proprietaire', 'étape 3 : le propriétaire', **({'au_plus_proche': True} if page != 'A2-inscription-siren' else {}))
    if page in A2 and k == 'lire au répertoire sirene':
        return SELF(page, 'la lecture au répertoire est ce que montre la page : elle reste affichée avec le même résultat')
    if page in A2 and k == 'retour':
        return P('A1-inscription-type-choisi', 'étape précédente : le type choisi', **({'au_plus_proche': True} if page == 'A2-inscription-cabinet' else {}))
    if page in A3 and k == 'retour':
        return P('A2-inscription-siren', 'étape précédente : le SIREN lu au répertoire')
    if page == 'A3-inscription-proprietaire' and k == 'recevoir le lien d’inscription':
        return P('A4-inscription-envoyee', 'les saisies sont bonnes : « Vérifiez vos e-mails »')
    if page in A3 and k == 'recevoir le lien d’inscription':
        return SELF(page, 'la saisie est refusée comme dessiné : l’écran reste avec ses refus')
    if page == 'A2-siren-pris' and k == 'saisir le code du courrier':
        return P('K1-code-saisie', 'le SIREN est pris : on peut saisir le code du courrier')
    if page == 'A2-siren-pris' and k == 'contacter l’éditeur':
        return H('2b:N13-aide-et-contact', 'page publique « Aide et contact », dessinée en partie 2b')
    if page == 'A4-inscription-envoyee' and k == 'recommencez la demande':
        return P('A3-inscription-proprietaire', 'recommencer la demande : l’étape 3 de l’inscription')

    # ---- lien d'inscription
    if page == 'L1-lien-etablissements' and k == 'saisir un nic':
        return P('L1-lien-nic-refuse', 'le champ du NIC saisi à la main, dessiné avec ses refus (page proche : L1-lien-diffusion-partielle pour une autre société)', au_plus_proche=True)
    if page in ('L1-lien-etablissements', 'L1-lien-diffusion-partielle', 'L1-lien-avertissement') and k == 'continuer':
        return P('L2-lien-vente', 'étape 5 : « Je vends moi-même ici »')
    if page in ('L1-lien-nic-refuse', 'L1-lien-code-refuse', 'L1-lien-aucun-etablissement') and k == 'continuer':
        return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')
    if page == 'L2-lien-vente' and k == 'continuer':
        return P('L3-lien-confirmation', 'étape 6 : la confirmation')
    if page == 'L2-lien-vente-mot-de-passe' and k == 'continuer':
        return SELF(page, 'le mot de passe est refusé : le refus reste affiché')
    if page in ('L2-lien-vente', 'L2-lien-vente-mot-de-passe') and k == 'retour':
        return P('L1-lien-etablissements', 'étape précédente : les établissements')
    if page.startswith('L3-lien') and k == 'retour':
        return P('L2-lien-vente', 'étape précédente : « Je vends moi-même ici »')
    if page.startswith('L3-lien') and k == 'modifier':
        # 1 propriétaire, 2 établissements, 3 votre vente
        if i == 1:
            return P('A3-inscription-proprietaire', 'modifier le propriétaire : la saisie de l’étape 3 (même société, même adresse)')
        if i == 2:
            return P('L1-lien-etablissements', 'modifier les établissements : l’étape 4')
        return P('L2-lien-vente', 'modifier la vente : l’étape 5')
    if page == 'L3-lien-confirmation' and k == 'confirmer et envoyer le courrier recommandé':
        return P('V1-premieres-etapes', 'la société est créée : là où mène le lien, les premières étapes du propriétaire (Brasserie du Quai)')
    if page in ('L3-lien-case-non-cochee', 'L3-lien-trop-de-courriers') and k == 'confirmer et envoyer le courrier recommandé':
        return SELF(page, 'la confirmation est refusée comme dessiné : l’écran reste avec son refus')
    if page == 'L4-lien-invalide':
        if k == 'recommencer l’inscription':
            return P('A1-inscription-type', 'recommencer : la première étape de l’inscription')
        if k == 'me connecter':
            return P('C1-connexion', 'la page de connexion')
        if k == 'saisir le code du courrier':
            return P('K1-code-saisie', 'la page publique de saisie du code du courrier')

    # ---- code du courrier
    if page.startswith('K') and k == 'valider':
        if page == 'K1-code-saisie':
            return P('V3-verification-valide', 'le bon code (Brasserie du Quai, SIREN 006 371 298) : la société est validée')
        if page == 'K6-code-procedure-editeur':
            return SELF(page, 'la page porte déjà le résultat : « Le code est reconnu : l’éditeur poursuit la procédure et vous contacte. » ; le bon code ne connecte personne')
        return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')
    if page.startswith('K') and k == 'me connecter pour demander un nouveau courrier':
        return P('C1-connexion', 'on se connecte d’abord : la page de connexion')

    # ---- vérification de la société
    if page.startswith('V') and k == 'saisir le code':
        return P('K1-code-saisie', 'saisie du code dans l’application : la page du code du courrier (Brasserie du Quai)')
    if page.startswith('V') and k == 'valider':
        if page == 'V2-verification-attente':
            return P('V3-verification-valide', 'le bon code : la société est validée (même compte, même société)')
        return P('V3-verification-valide', 'le bon code : la société est validée (même écran dessiné pour É. Garnier, autre compte d’exemple)')
    if page == 'V2-verification-attente' and k == 'revérifier auprès de l’insee':
        return SELF(page, 'la revérification relit le répertoire : l’état reste « courrier parti » tant que rien ne change')
    if page in ('V4-verification-expire-bientot',) and k == 'demander un nouveau courrier':
        return P('V5-nouveau-courrier', 'même compte (J. Lambert) : la fenêtre de confirmation')
    if page == 'V5-nouveau-courrier' and k == 'demander un nouveau courrier':
        return SELF(page, 'la fenêtre est déjà ouverte sur cette page')
    if page == 'V5-nouveau-courrier' and k == 'envoyer un nouveau courrier':
        return P('V6-courrier-epuise', 'après l’envoi, plus aucun nouveau courrier possible : même écran dessiné pour M. Vasseur (autre compte d’exemple)')
    if page in ('V6-courrier-epuise', 'V8-piece-deposee') and k == 'déposer des pièces pour l’éditeur':
        return P('V7-depot-de-pieces', 'même compte (M. Vasseur) : la fenêtre de dépôt')
    if page == 'V7-depot-de-pieces' and k == 'déposer des pièces pour l’éditeur':
        return SELF(page, 'la fenêtre est déjà ouverte sur cette page')
    if page == 'V7-depot-de-pieces' and k == 'déposer la pièce':
        return P('V8-piece-deposee', 'même compte (M. Vasseur) : la pièce est déposée')

    # ---- connexion
    if page.startswith('C') and k == 'mot de passe oublié ?':
        return P('M1-mot-de-passe-oublie', 'la demande du lien du nouveau mot de passe')
    if page.startswith('C') and k == 'inscrire ma société':
        return P('A1-inscription-type', 'la première étape de l’inscription')
    if page.startswith('C') and k == 'se connecter':
        if page == 'C1-connexion-proprietaire':
            return P('D1-2fa-code', 'le propriétaire C. Ferrand a la double authentification en service : le code de l’application')
        if page == 'C1-connexion':
            return P('C2-connexion-erreur', 'le mot de passe n’est pas saisi : « Identifiant, adresse ou mot de passe incorrect. »')
        return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')

    # ---- double authentification
    if page.startswith('D') and k == 'vérifier':
        if page == 'D2-2fa-code-faux':
            return SELF(page, 'le code reste refusé tant qu’il n’est pas corrigé')
        return H('11:E11.5-accueil-de-la-societe', 'le code est bon : on arrive sur le tableau de bord de la société, dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)')
    if page.startswith('D') and k == 'utiliser un code de secours':
        return P('D3-2fa-secours', 'la saisie d’un code de secours')
    if page == 'D1-2fa-code' and k == 'annuler la connexion':
        return P('C1-connexion', 'on abandonne : la page de connexion')
    if page == 'D3-2fa-secours' and k == 'revenir au code de l’application':
        return P('D1-2fa-code', 'le code de l’application (même compte)')
    if page == 'D3-2fa-secours' and k == 'je n’ai plus de code':
        return H('2b:D6-2fa-plus-de-code-proprietaire', 'écran « vous n’avez plus de code » du propriétaire, dessiné en partie 2b')
    if page == 'D5-2fa-obligatoire' and k == 'activer la double authentification':
        return A('Mise en service de la double authentification d’un membre du cabinet (fenêtre du profil)',
                 'le profil et sa fenêtre sont dessinés pour une société (C. Ferrand), jamais pour un compte du cabinet : un lien de contenu ne passe pas du cabinet à la société')
    if page == 'D5-2fa-obligatoire' and k == 'me déconnecter':
        return P('C1-connexion', 'on se déconnecte : la page de connexion')

    # ---- mot de passe
    if page == 'M1-mot-de-passe-oublie' and k == 'envoyer le lien':
        return P('M1-lien-envoye', 'le message neutre « lien envoyé »')
    if k == 'retour à la connexion':
        return P('C1-connexion', 'la page de connexion')
    if page == 'M1-lien-envoye' and k == 'redemandez un lien':
        return P('M1-lien-attente', 'une nouvelle demande tout de suite : « Veuillez patienter avant de réessayer. »')
    if page == 'M2-lien-invalide' and k == 'redemander un lien':
        return P('M1-mot-de-passe-oublie', 'la demande d’un nouveau lien')
    if page == 'M2-nouveau-mot-de-passe' and k == 'choisir mon mot de passe':
        return P('M2-mot-de-passe-enregistre', 'le mot de passe est enregistré')
    if page == 'M2-nouveau-mot-de-passe-refus' and k == 'choisir mon mot de passe':
        return SELF(page, 'le refus dessiné reste affiché tant que le mot de passe n’est pas corrigé')
    if page in ('M2-mot-de-passe-enregistre', 'M3-expert-comptable-identifiant', 'P11-adresse-confirmee', 'P12-adresse-expert-confirmee') and k == 'me connecter':
        return P('C1-connexion', 'la page de connexion')
    if page == 'P11-adresse-connexion-requise' and k == 'me connecter':
        return P('P11-adresse-confirmee', 'une fois connecté, le lien se suit de nouveau : la nouvelle adresse est confirmée')
    if page == 'M3-expert-comptable-lien' and k == 'choisir mon mot de passe':
        return P('M3-expert-comptable-identifiant', 'le mot de passe est choisi : la page montre l’identifiant à noter')
    if page == 'M4-premier-mot-de-passe' and k == 'choisir mon mot de passe':
        return H('11:E11.1-tableau-de-bord-de-lyon', 'le mot de passe est choisi : le responsable arrive sur son tableau de bord de Lyon (même compte, partie 11)')
    if page == 'M4-mot-de-passe-refus' and k == 'choisir mon mot de passe':
        return SELF(page, 'le refus dessiné reste affiché tant que le mot de passe n’est pas corrigé')
    if page == 'M4-premier-mot-de-passe' and k == 'me déconnecter':
        return P('C1-connexion', 'on se déconnecte : la page de connexion')

    # ---- inscription close, suspendue, résiliée
    if page == 'X1-inscription-close':
        if k == 'télécharger mes données':
            return H('2b:P16-profil-telecharger-mes-donnees', 'téléchargement de ses données : écran dessiné en partie 2b (autre compte)')
        if k == 'votre profil':
            return P('P3-profil-inscription-close', 'le profil d’une inscription close, dessiné pour C. Ferrand (même écran, autre compte d’exemple)')
        if k == 'déconnexion':
            return P('C1-connexion', 'la page de connexion')
    if page == 'S1-societe-suspendue' and k == 'contacter l’éditeur':
        return H('25:E25.5-aide-et-contact-formulaire', 'formulaire d’une demande à l’éditeur, partie 25')
    if page == 'S2-societe-resiliee' and k == 'télécharger les documents':
        return H('09:E9.13-telecharger-les-documents-societe', 'téléchargement des documents par période : écran dessiné en partie 9 (autre compte)')

    # ---- profil (propriétaire, membre, expert-comptable)
    if page.startswith('P') and k == 'enregistrer' and z == 'contenu':
        return SELF(page, 'l’enregistrement se fait sur place : le profil reste affiché (la notification « Profil enregistré » est celle de P3-profil-adresse-lien-envoye)')
    if page.startswith('P') and k == 'changer d’adresse':
        return P('P3-profil-changer-adresse', 'la fenêtre « Changer d’adresse de connexion »')
    if page == 'P10-profil-expert-comptable' and k in ('changer le mot de passe', 'mettre en service'):
        if k == 'changer le mot de passe':
            return A('Fenêtre « Changer le mot de passe » de l’expert-comptable déclaré (S. Marchetti)',
                     'la fenêtre est dessinée pour le propriétaire (P4) ; le compte de l’expert-comptable est du côté du cabinet : un lien de contenu ne passe pas à un compte de société')
        return A('Fenêtre « Mettre en service la double authentification » de l’expert-comptable déclaré (S. Marchetti)',
                 'la fenêtre est dessinée pour le propriétaire (P5) ; le compte de l’expert-comptable est du côté du cabinet : un lien de contenu ne passe pas à un compte de société')
    if page.startswith('P') and z == 'contenu' and k == 'changer le mot de passe':
        if page == 'P3-profil-inscription-close':
            return SELF(page, 'une inscription close : le refus de PILIQI reste affiché')
        return P('P4-profil-mot-de-passe', 'la fenêtre « Changer le mot de passe »' + (' (même écran dessiné pour C. Ferrand, autre compte d’exemple)' if a != 'CF' else ''))
    if page.startswith('P') and k == 'mettre en service':
        return P('P5-profil-2fa-activer', 'la fenêtre « Mettre en service la double authentification »' + (' (même écran dessiné pour C. Ferrand, autre compte d’exemple)' if a != 'CF' else ''))
    if page == 'P4-profil-mot-de-passe' and z == 'fenetre' and k == 'changer le mot de passe':
        return P('P1-profil-proprietaire', 'le mot de passe est changé : le profil du propriétaire')
    if page == 'P3-profil-changer-adresse' and k == 'envoyer le lien':
        return P('P3-profil-adresse-lien-envoye', 'le lien part à la nouvelle adresse : « Profil enregistré »')
    if page == 'P2-profil-adresse-en-attente' and k == 'renvoyer le lien':
        return P('P3-profil-adresse-lien-envoye', 'le lien est renvoyé : « le lien est parti »')
    if page == 'P3-profil-adresse-lien-envoye' and k == 'renvoyer le lien':
        return SELF(page, 'le lien est renvoyé : la même notification')
    if k == 'annuler le changement':
        return P('P1-profil-proprietaire', 'le changement d’adresse est annulé : le profil sans adresse en attente')
    if page == 'P5-profil-2fa-activer' and k == 'activer':
        return P('P6-profil-codes-de-secours', 'la double authentification est en service : les dix codes de secours, montrés une seule fois')
    if page.startswith('P') and k == 'voir mes codes de secours':
        return P('P6-profil-codes-de-secours', 'la fenêtre des codes de secours')
    if page.startswith('P') and z == 'contenu' and k == 'désactiver':
        return P('P8-profil-2fa-desactiver', 'la fenêtre « Désactiver la double authentification »')
    if page.startswith('P') and z == 'contenu' and k == 'retirer':
        return A('Profil après le retrait d’un appareil de confiance (la ligne disparaît de la liste)',
                 'aucune page ne montre la liste après le retrait d’un appareil de confiance')
    if page == 'P6-profil-codes-de-secours' and k == 'terminer':
        return P('P7-profil-2fa-en-service', 'les codes sont gardés : le profil avec la double authentification en service')
    if page == 'P8-profil-2fa-desactiver' and z == 'fenetre' and k == 'désactiver':
        return P('P1-profil-proprietaire', 'la double authentification est désactivée : le profil « non activée »')

    # ---- transmission
    if page.startswith('T') and k == 'refuser la proposition':
        if page == 'T2-transmission-refus' and z == 'fenetre':
            return H('24:E24.6-a-faire-vue-de-l-administrateur', 'la proposition est refusée, rien ne change : l’administrateur retrouve son espace, tableau de bord du même compte (L. Fontaine), partie 24')
        if page == 'T2-transmission-refus':
            return SELF(page, 'la fenêtre de refus est déjà ouverte sur cette page')
        return P('T2-transmission-refus', 'la fenêtre de refus')
    if page.startswith('T') and k == 'accepter la propriété':
        if page == 'T5-transmission-mot-de-passe':
            return SELF(page, 'le mot de passe est refusé : le refus reste affiché')
        return P('T3-transmission-acceptee', 'la propriété est acceptée (même personne, devenue propriétaire : autre compte d’exemple du même côté)')
    if page == 'T3-transmission-acceptee' and k == 'voir les établissements':
        return H('1:A-etablissements', 'liste des établissements d’une société : dessinée en partie 1 (autre compte)')
    if page == 'T4-transmission-expiree' and k == 'retour à mon espace':
        return H('24:E24.6-a-faire-vue-de-l-administrateur', 'tableau de bord du même compte (L. Fontaine, administrateur), partie 24')
    if page.startswith('T8') and z == 'fenetre' and k in ('fermer', 'annuler'):
        return H('09:E9.10-comptes-autorisations-facture-electronique', 'la page sous la fenêtre est « Comptes », dessinée en partie 9 pour S. Haddad (même compte)')
    if page == 'T8-transmission-proposer' and k == 'envoyer la proposition':
        return P('T9-transmission-en-attente', 'la proposition part : elle est en attente')
    if page == 'T8-transmission-proposer-refus' and k == 'envoyer la proposition':
        return SELF(page, 'le compte choisi ne peut pas la recevoir : le refus reste affiché')
    if page == 'T9-transmission-en-attente' and k == 'annuler la transmission':
        return P('T8-transmission-proposer', 'la proposition est annulée : plus de proposition, on peut en refaire une', au_plus_proche=True)
    if page == 'T9-transmission-en-attente' and k == 'renvoyer le lien':
        return SELF(page, 'le lien est renvoyé : la proposition reste en attente')
    return None


# ------------------------------------------------------------------ assemblage
def cle_decision(d):
    return json.dumps({k: v for k, v in d.items() if k != 'raison'}, sort_keys=True, ensure_ascii=False)


def main():
    par_cle = collections.defaultdict(list)
    non = []
    for p in inv['pages']:
        for e in p['elements']:
            if e['decision']['etat'] != 'a_decider':
                continue
            d = decide(p['page'], e)
            if d is None:
                non.append((p['page'], e['i'], e['libelle']))
                continue
            par_cle[e['cle']].append((p['page'], e, d))
    regles, elements = [], []
    for cle, lst in par_cle.items():
        c = collections.Counter(cle_decision(d) for _, _, d in lst)
        defaut, n = c.most_common(1)[0]
        if len(c) == 1 and not cle.startswith('menu|'):
            d = lst[0][2]
            r = dict(d)
            r['cle'] = cle
            regles.append(r)
            continue
        if n >= 3 and not cle.startswith('menu|'):
            d0 = next(d for _, _, d in lst if cle_decision(d) == defaut)
            r = dict(d0)
            r['cle'] = cle
            regles.append(r)
            for pg, e, d in lst:
                if cle_decision(d) != defaut:
                    x = dict(d)
                    x.update({'page': pg, 'index': e['i'], 'libelle': e['libelle']})
                    elements.append(x)
            continue
        for pg, e, d in lst:
            x = dict(d)
            x.update({'page': pg, 'index': e['i'], 'libelle': e['libelle']})
            elements.append(x)
    commencer = 'A1-inscription-type-choisi'
    out = {'partie': '2', 'commencer': commencer, 'regles': regles, 'elements': elements}
    with open(RACINE + '/decisions.json', 'w', encoding='utf8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(RACINE + '/outils/_non_decides.txt', 'w', encoding='utf8') as f:
        for x in non:
            f.write('%s #%s %s\n' % x)
    print('règles', len(regles), 'éléments', len(elements), 'non décidés', len(non))


if __name__ == '__main__':
    main()
