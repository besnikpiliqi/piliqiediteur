"""Génère parties/2b/decisions.json à partir de l'inventaire et de la table de décisions ci-dessous.

Lancer :  python3 -I parties/2b/outils/generer.py        (depuis moteur/)
Écrit seulement parties/2b/decisions.json et parties/2b/outils/_non_decides.txt.
"""
import collections
import json
import re

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/2b'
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


def acct(page):
    c = PAGES[page]['compte'] or ''
    for k, v in (('CF C. Ferrand', 'CF'), ('EG É. Garnier', 'EG'), ('MV M. Vasseur', 'MV'), ('SH S. Haddad', 'SH'),
                 ('JL J. Lambert', 'JL'), ('SM S. Marchetti', 'SM'), ('MJ M. Joseph', 'MJ'), ('NP N. Perret', 'NP')):
        if c.startswith(k):
            return v
    return ''


PDF_ACTUEL = 'Aperçu du PDF des conditions générales (version du 03/12/2027)'
PDF_ACCEPTEE = 'Aperçu du PDF de la version acceptée des conditions générales (01/09/2027)'
PDF_VERSION = 'Aperçu du PDF d’une version des conditions générales'
RAISON_PDF = 'aucune page d’aucune partie ne montre l’aperçu du PDF des conditions générales ; les conditions elles-mêmes sont à la page N11'

PIED = {
    'mentions légales': P('N9-mentions-legales', 'pied de page public : « Mentions légales »'),
    'politique de confidentialité': P('N10-politique-de-confidentialite', 'pied de page public : « Politique de confidentialité »'),
    'conditions générales d’utilisation': P('N11-conditions-generales', 'pied de page public : « Conditions générales d’utilisation »'),
    'aide': P('N13-aide-et-contact', 'pied de page public : « Aide et contact »'),
    'p piliqi': P('C1-connexion-v2', 'logo de l’en-tête public : la page d’accueil publique est la connexion'),
    'se connecter': P('C1-connexion-v2', 'lien « Se connecter » de l’en-tête public : la page de connexion'),
    'aide et contact': P('N13-aide-et-contact', 'lien « Aide et contact » : la page publique'),
    'cookies et traceurs': P('N12-cookies-et-traceurs', 'la page « Cookies et traceurs »'),
}

TDB = {
    'CF': ('11:E11.5-accueil-de-la-societe', 'tableau de bord d’une société : dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)'),
    'EG': ('24:N24.11-premieres-etapes-votre-formule', 'tableau de bord du même compte (É. Garnier), dessiné en partie 24'),
    'MV': ('2:V1-premieres-etapes', 'société qui attend encore son code : son accueil est la liste des premières étapes, dessinée en partie 2 pour un autre compte (É. Garnier)'),
    'SH': ('09:E9.8-a-faire-de-la-societe', 'tableau de bord du même compte (S. Haddad), partie 9'),
    'JL': ('2:V1-premieres-etapes', 'société qui attend encore son code : son accueil est la liste des premières étapes, dessinée en partie 2 pour un autre compte (É. Garnier)'),
    'SM': ('14:N14.3-bonjour-expert-comptable', 'accueil de l’expert-comptable, partie 14'),
    'NP': ('2:V1-premieres-etapes', 'société qui attend encore son code : son accueil est la liste des premières étapes, dessinée en partie 2 pour un autre compte (É. Garnier)'),
}


def menu_decision(page, e):
    a = acct(page)
    lib = norm(e['libelle']).lower()
    if lib == 'comptes':
        return H('09:E9.10-comptes-autorisations-facture-electronique',
                 'écran « Comptes » : dessiné en partie 9 pour S. Haddad ; aucune page de la partie 2b ne le montre pour ce compte')
    if lib == 'vérification':
        if a == 'SH':
            return H('09:E9.15-verification-connexion-a-la-plateforme', 'écran « Vérification » du même compte (S. Haddad), dessiné en partie 9')
        if a == 'JL':
            return H('2c:VS2-verification-invitation-cabinet', 'écran « Vérification » du même compte (J. Lambert), dessiné en partie 2c')
        return H('24:E24.1-verification-validee-abonnement-proprietaire',
                 'écran « Vérification » d’une société validée : dessiné en partie 24 pour un autre compte (aucune page de cette partie ne le montre pour ce compte)')
    if lib == 'justificatifs':
        return A('Écran « Justificatifs » de l’expert-comptable déclaré (S. Marchetti)',
                 'aucune page d’aucune partie n’est un écran « Justificatifs » (« Pièces », partie 16, est une autre entrée du même menu) ; les règles disent que l’expert-comptable déclaré lit les justificatifs déposés (cabinet-hors-des-etablissements.md l. 38, isolation-cabinets.md l. 28)')
    cible, raison = TDB[a]
    return H(cible, raison)


# gestes communs des pages « Profil » (CF, MJ, SM) : cible selon le compte
def profil(page, e):  # noqa: C901
    z = e['zone']
    k = norm(e['libelle']).lower()
    a = acct(page)
    autre = ' (même écran dessiné pour C. Ferrand, autre compte d’exemple)' if a == 'MJ' else ''
    sm = a == 'SM'
    if k == 'enregistrer' and z == 'contenu':
        return SELF(page, 'l’enregistrement se fait sur place : le profil reste affiché')
    if k == 'changer d’adresse':
        return H('2:P3-profil-changer-adresse', 'fenêtre « Changer d’adresse de connexion » : dessinée en partie 2 (pas en 2b)')
    if k == 'changer le mot de passe' and z == 'contenu':
        if sm:
            return A('Fenêtre « Changer le mot de passe » de l’expert-comptable déclaré (S. Marchetti)',
                     'la fenêtre est dessinée pour le propriétaire (P4) ; le compte de l’expert-comptable est du côté du cabinet : un lien de contenu ne passe pas à un compte de société')
        return P('P4-profil-mot-de-passe-v2', 'la fenêtre « Changer le mot de passe »' + autre)
    if k == 'mettre en service':
        if sm:
            return A('Fenêtre « Mettre en service la double authentification » de l’expert-comptable déclaré (S. Marchetti)',
                     'la fenêtre est dessinée pour le propriétaire (P5) ; le compte de l’expert-comptable est du côté du cabinet : un lien de contenu ne passe pas à un compte de société')
        return P('P5-profil-2fa-activer-v2', 'la fenêtre « Mettre en service la double authentification »' + autre)
    if k == 'générer de nouveaux codes' and z == 'contenu':
        return P('P14-profil-nouveaux-codes-etape-1', 'étape 1 des nouveaux codes de secours : confirmer son identité' + autre)
    if k == 'changer d’application' and z == 'contenu':
        return P('P13-profil-changer-application', 'la fenêtre « Changer d’application d’authentification »' + autre)
    if k == 'retirer' and z == 'contenu':
        return A('Profil après le retrait d’un appareil de confiance (la ligne disparaît)',
                 'aucune page ne montre la liste des appareils de confiance après un retrait')
    if k == 'désactiver' and z == 'contenu':
        if page == 'P8-profil-2fa-desactiver-v2':
            return SELF(page, 'la fenêtre « Désactiver » est déjà ouverte sur cette page')
        return P('P8-profil-2fa-desactiver-v2', 'la fenêtre « Désactiver la double authentification » du responsable')
    if k == 'télécharger mes données':
        if sm:
            return A('Fenêtre « Télécharger mes données » de l’expert-comptable déclaré (S. Marchetti)',
                     'la fenêtre est dessinée pour le propriétaire (P16) ; le compte de l’expert-comptable est du côté du cabinet : un lien de contenu ne passe pas à un compte de société')
        return P('P16-profil-telecharger-mes-donnees', 'la fenêtre « Télécharger mes données »' + autre)
    return None


def decide(page, e):  # noqa: C901
    z = e['zone']
    lib = norm(e['libelle'])
    k = lib.lower()
    i = e['i']
    a = acct(page)
    if z == 'menu':
        return menu_decision(page, e)

    if k == 'afficher le mot de passe':
        return AFF('œil du champ du mot de passe : change seulement l’affichage')
    if z == 'fenetre' and k in ('copier', 'imprimer', 'télécharger'):
        return AFF('geste de la fenêtre qui ne change pas l’écran (presse-papiers, impression ou fichier)')

    # ---- pieds, en-tête public, PDF des conditions
    if k == 'télécharger (pdf)':
        if page == 'P1-profil-proprietaire-v2':
            return A(PDF_ACCEPTEE, RAISON_PDF)
        if page == 'C6-conditions-changent' or page == 'C6-conditions-changent-acceptees':
            return A(PDF_ACTUEL, RAISON_PDF)
        return A(PDF_ACTUEL, RAISON_PDF)
    if k == 'version acceptée (pdf)':
        return A(PDF_ACCEPTEE, RAISON_PDF)
    if k == 'pdf' and page == 'N11-conditions-generales':
        return A(PDF_VERSION, RAISON_PDF)
    if k in PIED and not (page.startswith('C') and k == 'se connecter'):
        if k == 'aide et contact' and page in ('K5-code-validation-impossible-v2',):
            return P('N13-aide-et-contact-recuperation', 'validation impossible : la page « Aide et contact » de la récupération de l’accès')
        return dict(PIED[k])
    if k == 'versions précédentes':
        return AFF('les versions précédentes sont déjà listées plus bas sur la même page')

    # ---- inscription (v2)
    if page == 'A2-diffusion-partielle-v2':
        if k == 'lire au répertoire sirene':
            return SELF(page, 'la lecture au répertoire est ce que montre la page')
        if k == 'retour':
            return H('2:A1-inscription-type-choisi', 'étape précédente (le type choisi) : dessinée en partie 2')
        if k == 'continuer':
            return P('A3-inscription-proprietaire-v2', 'étape 3 : le propriétaire (v2)')
    if page.startswith('A3-inscription') and k == 'retour':
        return H('2:A2-inscription-siren', 'étape précédente (le SIREN lu au répertoire) : dessinée en partie 2')
    if page == 'A3-inscription-proprietaire-v2' and k == 'recevoir le lien d’inscription':
        return H('2:A4-inscription-envoyee', 'les saisies sont bonnes : « Vérifiez vos e-mails », dessiné en partie 2')

    # ---- lien d'inscription
    if page.startswith('L1-lien') and k == 'continuer':
        return H('2:L2-lien-vente', 'étape 5 : « Je vends moi-même ici », dessinée en partie 2')
    if page == 'L3-lien-adresse-introuvable':
        if k == 'modifier':
            if i == 1:
                return H('2:A3-inscription-proprietaire', 'modifier le propriétaire : étape 3, dessinée en partie 2')
            if i == 2:
                return H('2:L1-lien-etablissements', 'modifier les établissements : étape 4, dessinée en partie 2')
            return H('2:L2-lien-vente', 'modifier la vente : étape 5, dessinée en partie 2')
        if k == 'confirmer':
            return SELF(page, 'le courrier reste impossible : le même refus')
        if k == 'retour':
            return H('2:L2-lien-vente', 'étape précédente : « Je vends moi-même ici », dessinée en partie 2')

    # ---- code du courrier (v2)
    if page.startswith('K') and k == 'valider':
        if page == 'K1-code-saisie-v2':
            return H('2:V3-verification-valide', 'le bon code : la société est validée (écran dessiné en partie 2)')
        return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')
    if page.startswith('K') and k == 'me connecter pour demander un nouveau courrier':
        return P('C1-connexion-v2', 'on se connecte d’abord : la page de connexion (v2)')

    # ---- vérification de la société
    if page == 'V1-premieres-etapes-v2':
        if k == 'saisir le code':
            return P('K1-code-saisie-v2', 'la saisie du code du courrier (v2)')
        if k == 'mettre en service':
            return P('P5-profil-2fa-activer-v2', 'la fenêtre « Mettre en service la double authentification » (même écran dessiné pour C. Ferrand, autre compte d’exemple)')
    if page.startswith('V') and k == 'valider':
        return H('2:V3-verification-valide', 'le bon code : la société est validée (écran dessiné en partie 2 pour É. Garnier)')
    if page.startswith('V2') and k == 'revérifier auprès de l’insee':
        return SELF(page, 'la revérification relit le répertoire : l’état reste le même tant que rien ne change')
    if page == 'V2-verification-courrier-impossible' and k == 'déposer des pièces pour l’éditeur':
        return P('V7-depot-de-pieces-v2', 'la fenêtre de dépôt (même écran dessiné pour M. Vasseur, autre compte d’exemple)')
    if page in ('V5-nouveau-courrier-v2', 'V5-nouveau-courrier-diffusion-partielle'):
        if k == 'demander un nouveau courrier':
            return SELF(page, 'la fenêtre est déjà ouverte sur cette page')
        if k in ('fermer', 'annuler'):
            if page == 'V5-nouveau-courrier-diffusion-partielle':
                return P('V2-verification-attente-diffusion-partielle', 'la page sous la fenêtre : la vérification de la même société (N. Perret)')
            return H('2:V4-verification-expire-bientot', 'la page sous la fenêtre : la vérification de la même société (J. Lambert), dessinée en partie 2')
        if k == 'envoyer un nouveau courrier':
            return H('2:V6-courrier-epuise', 'après l’envoi, plus aucun nouveau courrier possible : écran dessiné en partie 2 pour M. Vasseur')
    if page == 'V7-depot-de-pieces-v2':
        if k == 'déposer des pièces pour l’éditeur':
            return SELF(page, 'la fenêtre est déjà ouverte sur cette page')
        if k in ('fermer', 'annuler'):
            return H('2:V6-courrier-epuise', 'la page sous la fenêtre : la vérification de la même société (M. Vasseur), dessinée en partie 2')
        if k == 'déposer la pièce':
            return H('2:V8-piece-deposee', 'la pièce est déposée : écran dessiné en partie 2 (même compte)')

    # ---- connexion (v2)
    if page.startswith('C') and k == 'mot de passe oublié ?':
        return P('M1-mot-de-passe-oublie-v2', 'la demande du lien du nouveau mot de passe (v2)')
    if page.startswith('C') and k == 'inscrire ma société':
        return H('2:A1-inscription-type', 'première étape de l’inscription : dessinée en partie 2')
    if page.startswith('C') and k == 'se connecter':
        if page == 'C1-connexion-proprietaire-v2':
            return P('D1-2fa-code-v2', 'le propriétaire C. Ferrand a la double authentification en service : le code de l’application (v2)')
        if page in ('C1-connexion-v2', 'C1-connexion-session-terminee'):
            return P('C2-connexion-erreur-v2', 'le mot de passe n’est pas saisi : « Identifiant, adresse ou mot de passe incorrect. »')
        return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')
    if page.startswith('C6') and k == 'lire la nouvelle version':
        return P('N11-conditions-generales', 'la page publique des conditions générales (version en vigueur)')
    if page.startswith('C6') and k in ('plus tard', 'accepter et continuer'):
        return H('11:E11.5-accueil-de-la-societe', 'on poursuit vers le tableau de bord de la société, dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)')

    # ---- double authentification (v2)
    if page.startswith('D') and k == 'vérifier':
        return H('11:E11.5-accueil-de-la-societe', 'le code est bon : on arrive sur le tableau de bord de la société, dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)')
    if page.startswith('D') and k == 'utiliser un code de secours':
        if page == 'D7-2fa-attente-application':
            return P('D7-2fa-attente-secours', 'la saisie d’un code de secours, avec la même attente')
        return P('D3-2fa-secours-v2', 'la saisie d’un code de secours (v2)')
    if page.startswith('D') and k == 'annuler la connexion':
        return P('C1-connexion-v2', 'on abandonne : la page de connexion (v2)')
    if page.startswith('D') and k == 'revenir au code de l’application':
        if page == 'D7-2fa-attente-secours':
            return P('D7-2fa-attente-application', 'le code de l’application, avec la même attente')
        return P('D1-2fa-code-v2', 'le code de l’application (v2)')
    if page.startswith('D') and k == 'je n’ai plus de code':
        return P('D6-2fa-plus-de-code-proprietaire', 'l’écran « vous n’avez plus de code » du propriétaire (C. Ferrand)')
    if page == 'D6-2fa-plus-de-code-proprietaire' and k == 'écrire à l’éditeur':
        return P('N13-aide-et-contact-recuperation', 'la page « Aide et contact » de la récupération de l’accès')
    if page == 'D5-2fa-obligatoire-v2' and k == 'activer la double authentification':
        return P('P5-profil-2fa-activer-v2', 'la fenêtre « Mettre en service la double authentification » du même compte (C. Ferrand)')
    if page == 'D5-2fa-obligatoire-v2' and k == 'me déconnecter':
        return P('C1-connexion-v2', 'on se déconnecte : la page de connexion (v2)')

    # ---- mot de passe (v2)
    if page == 'M1-mot-de-passe-oublie-v2':
        if k == 'envoyer le lien':
            return P('M1-lien-envoye-v2', 'le message neutre « lien envoyé » (v2)')
        if k == 'retour à la connexion':
            return P('C1-connexion-v2', 'la page de connexion (v2)')
    if page == 'M1-lien-envoye-v2' and k == 'redemandez un lien':
        return H('2:M1-lien-attente', 'une nouvelle demande tout de suite : « Veuillez patienter avant de réessayer. », dessiné en partie 2')
    if page in ('M2-mot-de-passe-enregistre-expert-comptable', 'M2-mot-de-passe-enregistre-v2', 'P11-adresse-confirmee-v2') and k == 'me connecter':
        return P('C1-connexion-v2', 'la page de connexion (v2)')
    if page == 'M2-nouveau-mot-de-passe-v2' and k == 'choisir mon mot de passe':
        return P('M2-mot-de-passe-enregistre-v2', 'le mot de passe est enregistré (v2)')
    if page == 'M2-nouveau-mot-de-passe-refus-v2' and k == 'choisir mon mot de passe':
        return SELF(page, 'le refus dessiné reste affiché tant que le mot de passe n’est pas corrigé')
    if page == 'M3-expert-comptable-lien-v2' and k == 'choisir mon mot de passe':
        return H('2:M3-expert-comptable-identifiant', 'le mot de passe est choisi : la page montre l’identifiant à noter, dessinée en partie 2')
    if page == 'M4-premier-mot-de-passe-v2':
        if k == 'choisir mon mot de passe':
            return H('11:E11.1-tableau-de-bord-de-lyon', 'le mot de passe est choisi : le responsable arrive sur son tableau de bord de Lyon (même compte, partie 11)')
        if k == 'me déconnecter':
            return P('C1-connexion-v2', 'on se déconnecte : la page de connexion (v2)')
    if page == 'M4-mot-de-passe-refus-v2' and k == 'choisir mon mot de passe':
        return SELF(page, 'le refus dessiné reste affiché tant que le mot de passe n’est pas corrigé')
    if page == 'M5-nouveau-mot-de-passe-impose' and k == 'enregistrer et continuer':
        return H('11:E11.5-accueil-de-la-societe', 'le mot de passe est enregistré : le tableau de bord de la société, dessiné en partie 11 pour un autre compte (rien pour C. Ferrand)')

    # ---- profil et ses fenêtres
    if page == 'P2-profil-adresse-en-attente-v2':
        if k == 'renvoyer le lien':
            return H('2:P3-profil-adresse-lien-envoye', 'le lien est renvoyé : « le lien est parti », dessiné en partie 2')
        if k == 'annuler le changement':
            return P('P1-profil-proprietaire-v2', 'le changement d’adresse est annulé : le profil sans adresse en attente')
    if page in ('P1-profil-proprietaire-v2', 'P16-profil-telecharger-mes-donnees') and k == 'lire':
        return P('N11-conditions-generales', 'la page publique des conditions générales')
    if page == 'P4-profil-mot-de-passe-v2' and z == 'fenetre':
        if k == 'changer le mot de passe':
            return P('P1-profil-proprietaire-v2', 'le mot de passe est changé : le profil du propriétaire (v2)')
        if k in ('fermer', 'annuler'):
            return P('P1-profil-proprietaire-v2', 'la page sous la fenêtre : le profil du propriétaire (v2)')
    if page == 'P5-profil-2fa-activer-v2' and z == 'fenetre':
        if k == 'activer':
            return P('P6-profil-codes-de-secours-v2', 'la double authentification est en service : les codes de secours (v2)')
        if k in ('fermer', 'annuler'):
            return P('P1-profil-proprietaire-v2', 'la page sous la fenêtre : le profil, double authentification non activée')
    if page == 'P6-profil-codes-de-secours-v2' and z == 'fenetre':
        if k in ('fermer', 'terminer'):
            return P('P7-profil-2fa-en-service-v2', 'les codes sont gardés : le profil avec la double authentification en service')
    if page == 'P6-profil-codes-de-secours-autre-compte' and z == 'fenetre':
        if k in ('fermer', 'terminer'):
            return P('P7-profil-2fa-en-service-v2', 'le profil du responsable avec la double authentification en service : même écran dessiné pour C. Ferrand (autre compte d’exemple)', au_plus_proche=(k == 'fermer'))
    if page == 'P8-profil-2fa-desactiver-v2' and z == 'fenetre':
        if k == 'désactiver':
            return P('P9-profil-membre-v2', 'la double authentification est désactivée : le profil du même compte (M. Joseph)')
        if k in ('fermer', 'annuler'):
            return P('P7-profil-2fa-en-service-v2', 'la page sous la fenêtre : le profil du responsable avec la double authentification en service, même écran dessiné pour C. Ferrand (autre compte d’exemple)', au_plus_proche=True)
    if page.startswith('P14') and z == 'fenetre':
        if k == 'générer de nouveaux codes':
            if page == 'P14-profil-nouveaux-codes-refus':
                return SELF(page, 'le mot de passe est refusé : le refus reste affiché')
            return P('P14-profil-nouveaux-codes-etape-2', 'les nouveaux codes sont générés : l’étape 2, à garder')
        if k == 'terminer':
            return P('P7-profil-2fa-en-service-v2', 'les codes sont gardés : le profil avec la double authentification en service')
    if page.startswith('P13') and z == 'fenetre' and k == 'remplacer l’application':
        if page in ('P13-profil-changer-application-code-refuse', 'P13-profil-changer-application-mot-de-passe-refuse'):
            return SELF(page, 'le refus dessiné reste affiché tant que la saisie n’est pas corrigée')
        return P('P13-profil-application-changee', 'l’application est remplacée : la réussite')
    if page.startswith('N14') and z == 'fenetre':
        if k == 'confirmer':
            if page == 'N14-confirmer-double-authentification-refus':
                return SELF(page, 'le code reste refusé tant qu’il n’est pas corrigé')
            return A('Résultat du geste confirmé par le code de la double authentification (il dépend du geste qui a demandé le code)',
                     'la fenêtre sert à plusieurs gestes (désactiver, changer d’application, nouveaux codes, comptes de paiement…) : aucune page ne montre ce que « Confirmer » fait ici')
        if k == 'utiliser un code de secours':
            return A('Confirmation par un code de secours à la place du code de l’application',
                     'la fenêtre n’est dessinée qu’avec le code de l’application')
    if page.startswith('P15') and k == 'déconnecter' and z == 'contenu':
        return A('Liste des appareils connectés après la déconnexion d’un seul appareil',
                 'aucune page ne montre la liste après la déconnexion d’un seul appareil (la liste vide montre seulement « tous les autres »)')
    if page.startswith('P15') and k == 'déconnecter tous les autres appareils':
        return P('P15-profil-deconnecter-tous', 'la fenêtre de confirmation par le mot de passe')
    if page.startswith('P15') and z == 'fenetre':
        if k in ('fermer', 'annuler'):
            return P('P15-profil-appareils-connexions', 'la page sous la fenêtre : la liste des appareils et connexions')
        if k == 'déconnecter':
            if page == 'P15-profil-deconnecter-tous-refus':
                return SELF(page, 'le mot de passe est refusé : le refus reste affiché')
            return P('P15-profil-appareils-connexions-vide', 'les autres appareils sont déconnectés : « C’est le seul appareil connecté. »')
    if page == 'P15-profil-appareils-connexions' and k == 'ajouter un véhicule':
        return A('Fenêtre « Ajouter un véhicule » du profil (type, puissance, immatriculation, carte grise)',
                 'aucune page d’aucune partie ne montre cette fenêtre ; les champs sont fixés par charges-et-tva.md « Véhicule »')
    if page == 'P16-profil-telecharger-mes-donnees' and z == 'fenetre':
        return AFF('le fichier se télécharge, l’écran ne change pas')
    r = profil(page, e) if (page.startswith('P') or page.startswith('N14')) else None
    if r is not None:
        return r

    # ---- transmission
    if page == 'T8-transmission-proposer-refus-v2':
        if k in ('fermer', 'annuler'):
            return H('09:E9.10-comptes-autorisations-facture-electronique', 'la page sous la fenêtre est « Comptes », dessinée en partie 9 pour S. Haddad (même compte)')
        if k == 'envoyer la proposition':
            return SELF(page, 'le compte choisi ne peut pas la recevoir : le refus reste affiché')
    if page == 'T9-transmission-en-attente-v2':
        if k == 'annuler la transmission':
            return H('2:T8-transmission-proposer', 'la proposition est annulée : plus de proposition, on peut en refaire une (écran dessiné en partie 2, même compte)')
        if k == 'renvoyer le lien':
            return SELF(page, 'le lien est renvoyé : la proposition reste en attente')

    # ---- pages publiques
    if page == 'N10-politique-de-confidentialite':
        if k == 'télécharger mes données':
            return P('P16-profil-telecharger-mes-donnees', 'la fenêtre « Télécharger mes données » du profil')
        if k in ('la politique de confidentialité de stripe', 'les réglages des témoins de stripe'):
            return H(None, 'page de Stripe, site extérieur à PILIQI : hors maquette')
    if page == 'N12-cookies-et-traceurs' and k.startswith('ce que stripe en fait'):
        return P('N10-politique-de-confidentialite', 'la politique de confidentialité de PILIQI, qui dit ce que Stripe en fait')

    # ---- e-mails
    if page == 'EM01-lien-inscription':
        return H('2:L1-lien-etablissements', 'le lien de l’e-mail ouvre l’étape 4 du lien d’inscription, dessinée en partie 2')
    if page == 'EM02-accuse-de-reception':
        return H('2:V2-verification-attente', 'le lien de l’e-mail ouvre la page « Vérification », dessinée en partie 2')
    if page == 'EM03-nouvelle-adresse':
        return P('P11-adresse-confirmee-v2', 'le lien de l’e-mail ouvre la page de la nouvelle adresse confirmée (v2)')
    if page == 'EM04-mot-de-passe-oublie':
        return P('M2-nouveau-mot-de-passe-v2', 'le lien de l’e-mail ouvre le choix du nouveau mot de passe (v2)')
    if page == 'EM05-lien-expert-comptable':
        return P('M3-expert-comptable-lien-v2', 'le lien de l’e-mail ouvre le choix du mot de passe de l’expert-comptable (v2)')
    if page == 'EM06-transmission-proposition':
        return H('2:T1-transmission-proposition', 'le lien de l’e-mail ouvre la proposition, dessinée en partie 2')
    return None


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
            r = dict(lst[0][2])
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
    out = {'partie': '2b', 'commencer': 'C1-connexion-proprietaire-v2', 'regles': regles, 'elements': elements}
    with open(RACINE + '/decisions.json', 'w', encoding='utf8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(RACINE + '/outils/_non_decides.txt', 'w', encoding='utf8') as f:
        for x in non:
            f.write('%s #%s %s\n' % x)
    print('règles', len(regles), 'éléments', len(elements), 'non décidés', len(non))


if __name__ == '__main__':
    main()
