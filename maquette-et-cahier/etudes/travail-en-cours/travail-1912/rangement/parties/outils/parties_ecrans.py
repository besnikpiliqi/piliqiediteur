"""Partie proposée d'une page de la maquette (espace, entrée de menu active, onglet du dossier, code, titre)."""
import re

ETAB = {
    'Tableau de bord': 'etablissement/tableau-de-bord',
    'Charges de l’établissement': 'societe/charges',
    'Mes notes de frais': 'societe/charges',
    'La société': 'etablissement/la-societe',
    'Caisse': 'etablissement/caisse', 'Ma caisse': 'etablissement/caisse',
    'Réglages de la caisse': 'etablissement/caisse',
    'Clients': 'etablissement/clients', 'Devis': 'etablissement/devis',
    'Factures': 'etablissement/factures', 'Avoirs': 'etablissement/avoirs',
    'Paiements': 'etablissement/paiements',
    'Les caisses': 'etablissement/caisses-et-clotures',
    'Clôtures de caisse': 'etablissement/caisses-et-clotures',
    'E-reporting': 'etablissement/e-reporting',
    'Caisse sécurisée': 'etablissement/caisse-securisee',
    'Télécharger les documents': 'etablissement/telecharger-les-documents',
    'Chantiers': 'etablissement/chantiers', 'Retenues à encaisser': 'etablissement/chantiers',
    'Attestations d’assurance': 'etablissement/chantiers',
    'Taxe de séjour': 'etablissement/hebergement', 'Séjours en cours': 'etablissement/hebergement',
    'Contrats de location': 'etablissement/location',
    'Produits': 'etablissement/produits', 'Services': 'etablissement/services',
    'Fournisseurs': 'societe/fournisseurs',
    'Factures d’achat': 'etablissement/factures-d-achat',
    'Avoirs fournisseur': 'etablissement/avoirs-fournisseur',
    'Inventaire d’ouverture': 'etablissement/inventaire-d-ouverture',
    'Livre de police': 'etablissement/livre-de-police',
    'Coordonnées': 'societe/etablissements',
    'Équipe de l’établissement': 'etablissement/equipe',
    'Postes reconnus': 'etablissement/postes-reconnus',
    'Factures et devis': 'etablissement/reglages-factures-et-devis',
    'Prix de vente': 'etablissement/prix-de-vente',
    'Relances': 'etablissement/relances',
    'Données personnelles': 'societe/donnees-personnelles',
    'Paiement en ligne': 'etablissement/paiement-en-ligne',
}

SOC = {
    'Tableau de bord': 'societe/tableau-de-bord',
    'Cabinet comptable': 'societe/mon-cabinet', 'Vue d’ensemble': 'societe/mon-cabinet',
    'Messages': 'societe/mon-cabinet', 'Documents': 'societe/mon-cabinet',
    'Comptabilité': 'societe/mon-cabinet', 'Déclarations': 'societe/mon-cabinet',
    'Paie': 'societe/mon-cabinet', 'Juridique': 'societe/mon-cabinet',
    'Mission et honoraires': 'societe/mon-cabinet',
    'Le dossier vu par le cabinet': 'societe/mon-cabinet',
    'Liaison et partage': 'societe/mon-cabinet', 'À faire': 'societe/mon-cabinet',
    'Comptes': 'societe/comptes', 'Vérification': 'societe/verification',
    'Identité': 'societe/identite', 'Établissements': 'societe/etablissements',
    'Paramètres fiscaux': 'societe/parametres-fiscaux',
    'Les caisses': 'etablissement/caisses-et-clotures',
    'Ventes': 'societe/tableau-de-bord', 'Recettes': 'societe/tableau-de-bord',
    'Achats et dépenses': 'societe/tableau-de-bord',
    'Fournisseurs': 'societe/fournisseurs',
    'Stock et occasions': 'societe/stock-et-occasions',
    'Registres et occasions': 'societe/stock-et-occasions',
    'Charges': 'societe/charges', 'TVA': 'societe/tva',
    'Facture électronique': 'societe/facture-electronique',
    'Télécharger les documents': 'etablissement/telecharger-les-documents',
    'Journal d’audit': 'societe/journal-d-audit',
    'Banque': 'societe/banque', 'Lettrage': 'societe/banque',
    'Trésorerie': 'societe/tresorerie',
    'Impôts et taxes': 'societe/impots-et-taxes', 'Rémunérations': 'societe/remunerations',
    'Associés et dividendes': 'societe/associes-et-dividendes',
    'Tenue de l’exercice': 'societe/tenue-de-l-exercice',
    'Écritures': 'societe/ecritures-et-livres', 'Grand livre': 'societe/ecritures-et-livres',
    'Balance': 'societe/ecritures-et-livres',
    'Immobilisations': 'societe/immobilisations', 'Contrôles': 'societe/controles',
    'Clôture de l’exercice': 'societe/cloture-de-l-exercice',
    'Fichier des écritures': 'societe/fichier-des-ecritures',
    'Livre des recettes': 'societe/livres-du-micro-entrepreneur',
    'Registre des achats': 'societe/livres-du-micro-entrepreneur',
    'Données personnelles': 'societe/donnees-personnelles',
    'Après votre départ': 'societe/donnees-personnelles',
    'Intégrations': 'societe/integrations', 'Abonnement': 'societe/abonnement',
    'Assistance de PILIQI': 'societe/assistance',
    'Ma déclaration de revenus': 'cabinet/conseil-et-is',
    'Règles fiscales 2027.4 Veille et mises à jour': 'commun/versions-des-regles-fiscales',
}

# vue de l'expert-comptable déclaré : ses entrées propres ; les autres suivent la fonction
SOC_EC = dict(SOC)
SOC_EC.update({
    'Bonjour': 'societe/expert-comptable-declare',
    'Ventes et achats': 'societe/expert-comptable-declare',
    'Échanges': 'societe/expert-comptable-declare',
    'Pièces': 'societe/expert-comptable-declare',
    'Justificatifs': 'societe/expert-comptable-declare',
    'La société': 'societe/expert-comptable-declare',
    'Comptabilité': 'societe/ecritures-et-livres',
})

EDIT = {
    'Tableau de bord': 'editeur/tableau-de-bord', 'Sociétés': 'editeur/societes',
    'À traiter': 'editeur/a-traiter', 'Récupérations': 'editeur/recuperations',
    'Ouvertures': 'editeur/ouvertures', 'Abonnements': 'editeur/abonnements',
    'Attestations': 'editeur/attestations',
    'Violations et demandes': 'editeur/violations-et-demandes',
    'Journal de l’éditeur': 'editeur/journal-de-l-editeur',
    'Opérateurs': 'editeur/operateurs',
    'Journaux du système': 'editeur/journaux-et-statistiques',
    'Statistiques': 'editeur/journaux-et-statistiques',
    'Maintenances': 'editeur/maintenances',
    # pages d'une société ouverte par un opérateur
    'Charges': 'editeur/ouvertures', 'Comptabilité': 'editeur/ouvertures',
    'Identité': 'editeur/ouvertures', 'Paramètres fiscaux': 'editeur/ouvertures',
    'TVA': 'editeur/ouvertures', 'Équipe': 'editeur/ouvertures',
}

CAB = {
    'Accueil': 'cabinet/accueil', 'Dossiers': 'cabinet/dossiers',
    'Portefeuille': 'cabinet/dossiers', 'Nouveau dossier': 'cabinet/dossiers',
    'Juridique': 'cabinet/juridique', 'Échéancier': 'cabinet/echeancier',
    'Messagerie': 'cabinet/echanges', 'Membres et équipes': 'cabinet/equipe',
    'Identité du cabinet': 'cabinet/identite-du-cabinet',
    'Vérification': 'cabinet/verification-du-cabinet',
    'Télécharger les documents': 'etablissement/telecharger-les-documents',
    'Honoraires à facturer': 'cabinet/honoraires-et-temps',
    'Mon temps': 'cabinet/honoraires-et-temps',
    'Journal d’audit': 'cabinet/journaux-d-audit',
    'Journal des dossiers': 'cabinet/journaux-d-audit',
    'Données personnelles': 'societe/donnees-personnelles',
    'Abonnement': 'societe/abonnement',
    'Assistance de PILIQI': 'societe/assistance',
    'Veille et mises à jour': 'commun/versions-des-regles-fiscales',
    'Méthodes du cabinet': 'cabinet/methodes-du-cabinet',
}

ONGLETS = {
    'Synthèse': 'cabinet/synthese', 'Fiche': 'cabinet/dossiers',
    'Pièces': 'cabinet/suivi-des-pieces', 'Ventes et achats': 'cabinet/ventes-et-achats',
    'Charges': 'cabinet/charges-et-tva', 'TVA': 'cabinet/charges-et-tva',
    'Banque': 'cabinet/banque', 'Écritures': 'cabinet/ecritures-et-comptes',
    'Comptes': 'cabinet/ecritures-et-comptes',
    'Stock et occasions': 'cabinet/ventes-et-achats',
    'Contrôles': 'cabinet/controles-et-revision', 'Paie et DSN': 'cabinet/paie-et-dsn',
    'Juridique': 'cabinet/juridique', 'Conseil et IS': 'cabinet/conseil-et-is',
    'Mission': 'cabinet/mission', 'Échanges': 'cabinet/echanges',
    'Recettes et dépenses': 'cabinet/ventes-et-achats',
    'Mise en place': 'cabinet/dossiers', 'Fiche du dossier': 'cabinet/dossiers',
    'Lettre de mission': 'cabinet/mission',
}

CLOTURE = re.compile(r'(?i)clôture|livrable|liasse|comptes annuels|plaquette|bilan d’ouverture|\bFEC\b|fichier des écritures|déclaration 2035|à-nouveaux')

ESPACE_COMPTE = (
    ('Opérateur', 'edit'), ('Administrateur de l’éditeur', 'edit'), ('l’éditeur', 'edit'),
    ('Expert-comptable', 'soc-ec'),
)


def espace(rec):
    sp = rec.get('sp')
    compte = rec.get('compte') or ''
    if sp == 'soc':
        for mot, e in ESPACE_COMPTE:
            if mot in compte:
                return e
    if sp == 'cab' and 'Expert-comptable' in compte and 'cabinet' not in compte.lower():
        return 'soc-ec'
    return sp


def libelle_menu(rec):
    m = rec.get('menu_actif') or []
    if not m:
        return ''
    return re.sub(r'\s*\d+$', '', m[0]).strip()


def onglet_actif(rec):
    for e in rec.get('elements') or []:
        lab = re.sub(r'\s*\d+$', '', (e.get('libelle') or '')).strip()
        if e.get('zone') == 'contenu' and lab in ONGLETS and any(
                k in (e.get('classes') or []) for k in ('filtre--actif', 'on', 'actif', 'is-active', 'active')):
            return lab
    return None


def par_titre_tva(titre, defaut):
    t = titre
    if re.search(r'(?i)\bOSS\b|guichet unique', t):
        return 'societe/guichet-unique-oss'
    if re.search(r'(?i)crédit de TVA|remboursement de (?:crédit|TVA)|prorata|3519|société mixte', t):
        return 'societe/credit-de-tva-et-prorata'
    if re.search(r'(?i)\bCA3\b|\bCA12\b|déclaration de TVA|3310', t):
        return 'societe/declaration-ca3'
    return defaut


def par_titre_abonnement(titre, defaut):
    if re.search(r'(?i)formule|option|forfait|changement de formule|conditions générales|paiement à l’année', titre):
        return 'societe/formules-et-fonctions'
    return defaut


def partie_par_moteur(rec):
    """(partie, moyen) d'après l'enregistrement du moteur, ou (None, raison)."""
    e = espace(rec)
    lab = libelle_menu(rec)
    titre = rec.get('titre') or ''
    if e == 'etab' and lab in ETAB:
        return ETAB[lab], 'menu'
    if e == 'soc' and lab in SOC:
        p = SOC[lab]
        if p == 'societe/tva':
            p = par_titre_tva(titre, p)
        if p == 'societe/abonnement':
            p = par_titre_abonnement(titre, p)
        return p, 'menu'
    if e == 'soc-ec' and lab in SOC_EC:
        p = SOC_EC[lab]
        if p == 'societe/tva':
            p = par_titre_tva(titre, p)
        return p, 'menu'
    if e == 'edit' and lab in EDIT:
        return EDIT[lab], 'menu'
    if e == 'cab':
        if lab in CAB:
            p = CAB[lab]
            if p == 'societe/abonnement':
                p = par_titre_abonnement(titre, p)
            return p, 'menu'
        if re.match(r'^\d{4} ', lab):
            o = onglet_actif(rec)
            if o:
                p = ONGLETS[o]
                if o in ('Contrôles', 'Écritures', 'Comptes', 'Synthèse', 'Mission') and CLOTURE.search(titre):
                    p = 'cabinet/cloture'
                return p, 'onglet du dossier'
            return None, 'dossier sans onglet actif'
    return None, 'espace %s, menu « %s »' % (e, lab)


# repli : code de l'écran puis titre
REPLI_CODE = [
    (r'^(A|L)\d', 'acces/inscription'), (r'^EM0?1\.|^EM0?2\.', 'acces/inscription'),
    (r'^K\d', 'societe/verification'), (r'^V\d|^VS\d', 'societe/verification'),
    (r'^VC\d', 'cabinet/verification-du-cabinet'),
    (r'^(C|D|M)\d', 'acces/connexion'), (r'^P\d', 'acces/profil'), (r'^PR\d', 'etablissement/postes-reconnus'),
    (r'^T\d', 'societe/transmission-de-la-propriete'),
    (r'^REF-', 'commun/ecrans-et-gestes'),
]

REPLI_TITRE = [
    (r'(?i)page introuvable|non ouverte à votre compte|erreur|accès refusé|session expirée|trop de demandes|palette|cloche|carte de notification|menu du compte|plan du site|Ctrl K', 'commun/ecrans-et-gestes'),
    (r'(?i)maintenance', 'editeur/maintenances'),
    (r'(?i)mentions légales|conditions générales|politique de confidentialité|cookies|traceurs|accessibilité|sous-traitants|contrat de sous-traitance', 'site-public/pages-legales'),
    (r'(?i)démonstration', 'site-public/demonstration'),
    (r'(?i)tarifs|accueil du site|page d’accueil publique|site de PILIQI|présentation', 'site-public/presentation'),
    (r'(?i)aide|assistance', 'societe/assistance'),
    (r'(?i)inscription|créer (?:votre|un) compte|lien avec un SIREN', 'acces/inscription'),
    (r'(?i)connexion|double authentification|mot de passe|accès perdu|code de secours', 'acces/connexion'),
    (r'(?i)votre profil|profil', 'acces/profil'),
    (r'(?i)transmi(?:ssion|ttre) (?:de )?la propriété', 'societe/transmission-de-la-propriete'),
    (r'(?i)vérification', 'societe/verification'),
]


DOSSIERS_ACCES = re.compile(r'images-module-(2|2b|2c|2d|1b)/|images-module-1d/images-module-2-')


def partie_repli(code, titre, chemin):
    if DOSSIERS_ACCES.search(chemin):
        for rx, p in REPLI_CODE:
            if re.search(rx, code):
                return p, 'code'
    for rx, p in REPLI_TITRE:
        if re.search(rx, titre):
            return p, 'titre'
    return None, 'aucun repli'


# écrans du cadre, communs à tous les écrans : ils priment sur l'entrée de menu active
TITRE_PRIME = [
    (r'^(Menu du compte|Palette Ctrl K|Cloche ouverte|Carte de (la cloche|notification)|Erreur du serveur|Trop de demandes|Connexion (perdue|revenue)|Page introuvable$|Espace de l’éditeur : « Déconnexion »)', 'commun/ecrans-et-gestes'),
    (r'Palette Ctrl K', 'commun/ecrans-et-gestes'),
    (r'^Maintenance annoncée', 'editeur/maintenances'),
]


def partie_cadre(titre):
    for rx, p in TITRE_PRIME:
        if re.search(rx, titre):
            return p, 'écran du cadre'
    return None, ''
