"""Génère parties/25/decisions.json (lancer depuis moteur/ : python3 -I parties/25/outils/generer.py)."""
import json
import os
import sys

sys.path.insert(0, '.')
import decisions as D  # noqa: E402  (lecture seule du moteur)

inv = json.load(open('parties/25/inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}

REGLES = []
ELEMENTS = []


def idx(page, libelle, occ=1, zone=None):
    """Index de la n-ième occurrence (à décider) d'un libellé dans une page."""
    n = 0
    for e in PAGES[page]['elements']:
        if e['libelle'] == libelle and (zone is None or e['zone'] == zone) and e['decision']['etat'] != 'decide':
            n += 1
            if n == occ:
                return e['i']
    raise SystemExit('introuvable : %s « %s » #%d' % (page, libelle, occ))


def regle(cle, decision, raison, cible=None, hors=None, ecran=None, pages=None, au_plus_proche=False, remplace=False):
    r = {'cle': cle, 'decision': decision, 'raison': raison}
    if cible:
        r['cible'] = cible
    if decision == 'hors':
        r['cible_hors'] = hors
    if ecran:
        r['ecran'] = ecran
    if pages:
        r['pages'] = pages
    if au_plus_proche:
        r['au_plus_proche'] = True
    if remplace:
        r['remplace'] = True
    REGLES.append(r)


def elem(page, index, decision, raison, cible=None, hors=None, ecran=None, au_plus_proche=False, libelle=None):
    lib = libelle or PAGES[page]['elements'][index]['libelle']
    assert PAGES[page]['elements'][index]['libelle'] == lib, (page, index, lib)
    e = {'page': page, 'index': index, 'libelle': lib, 'decision': decision, 'raison': raison}
    if cible:
        e['cible'] = cible
    if decision == 'hors':
        e['cible_hors'] = hors
    if ecran:
        e['ecran'] = ecran
    if au_plus_proche:
        e['au_plus_proche'] = True
    ELEMENTS.append(e)


def elem_lib(page, libelle, occ, decision, raison, **kw):
    elem(page, idx(page, libelle, occ), decision, raison, **kw)


# ---------------------------------------------------------------- pages publiques et connexion de l'opérateur
PUB = ['E25.4-*', 'E25.5-*', 'E25.6-*', 'F25.1-*']
regle('contenu|p piliqi|', 'page', 'logo de la page de connexion de l’opérateur : le formulaire de connexion', cible='N25.1-connexion-formulaire', pages=['N25.1-*'])
regle('contenu|p piliqi|', 'hors', 'logo d’une page publique : la page de connexion du logiciel, partie 2b', hors='2b:C1-connexion-v2')
regle('contenu|mentions légales|', 'hors', 'pied de page public : page dessinée en partie 2b/21', hors='2b:N9-mentions-legales')
regle('contenu|politique de confidentialité|', 'hors', 'pied de page public : page dessinée en partie 2b/21', hors='2b:N10-politique-de-confidentialite')
regle('contenu|conditions générales d’utilisation|', 'hors', 'pied de page public : page dessinée en partie 2b/21', hors='2b:N11-conditions-generales')
regle('contenu|aide|', 'page', 'pied de page public : la page « Aide et contact » de la partie', cible='E25.5-aide-et-contact-demande')
regle('contenu|afficher le mot de passe|', 'affichage', 'afficher ou masquer le mot de passe saisi : l’affichage seul, sans le serveur')
regle('contenu|annuler la connexion|', 'hors', '« Annuler la connexion » : retour à la page de connexion du logiciel, partie 2b', hors='2b:C1-connexion-v2')
regle('contenu|revenir au code de l’application|', 'hors', 'retour à la saisie du code de l’application : écran de double authentification, partie 2b', hors='2b:D1-2fa-code-v2')
regle('contenu|écrire à l’éditeur|', 'page', '« Écrire à l’éditeur » : le formulaire de demande de récupération', cible='E25.5-aide-et-contact-formulaire')
elem('E25.5-aide-et-contact-demande', 1, 'hors', '« Déjà inscrit ? Se connecter » : la connexion des sociétés, partie 2b', hors='2b:C1-connexion-v2')
elem('E25.5-aide-et-contact-formulaire', 1, 'hors', '« Déjà inscrit ? Se connecter » : la connexion des sociétés, partie 2b', hors='2b:C1-connexion-v2')
elem('E25.6-code-du-courrier-recuperation-code-reconnu', 1, 'hors', '« Déjà inscrit ? Se connecter » : la connexion des sociétés, partie 2b', hors='2b:C1-connexion-v2')
for p in ['E25.5-aide-et-contact-demande']:
    elem(p, 2, 'page', '« Faire la demande » : le formulaire de demande de récupération ou de transfert', cible='E25.5-aide-et-contact-formulaire')
    elem(p, 3, 'page', '« Faire la demande » (dirigeant changé) : le même formulaire, nature « transfert »', cible='E25.5-aide-et-contact-formulaire')
elem('E25.5-aide-et-contact-formulaire', 2, 'page', '« Envoyer la demande » : la réponse « Votre demande est reçue » est celle de la même page (la maquette montre la page sous sa réponse)', cible='E25.5-aide-et-contact-formulaire')
elem('E25.6-code-du-courrier-recuperation-code-reconnu', 2, 'page', '« Valider » : la page affiche déjà le résultat « Le code est reconnu »', cible='E25.6-code-du-courrier-recuperation-code-reconnu')

# connexion de l'opérateur
regle('contenu|se connecter|', 'page', 'connexion réussie : le tableau de bord de l’administrateur de l’éditeur (Opérateur A)', cible='N25.2-tableau-de-bord-administrateur', pages=['N25.1-connexion-formulaire', 'N25.1-connexion-session-expiree', 'N25.1-connexion-echec'])
regle('contenu|se connecter|', 'page', 'compte suspendu ou trop d’essais : la même page de refus', cible='N25.1-connexion-compte-suspendu', pages=['N25.1-connexion-compte-suspendu'])
regle('contenu|se connecter|', 'page', 'trop d’essais : la même page d’attente', cible='N25.1-connexion-trop-d-essais', pages=['N25.1-connexion-trop-d-essais'])
regle('contenu|utiliser le code de l’application|', 'page', 'secours : retour à la saisie du code de l’application dans le formulaire', cible='N25.1-connexion-formulaire')
regle('contenu|changer le mot de passe|', 'page', 'mot de passe changé : la connexion se poursuit vers le tableau de bord de l’administrateur', cible='N25.2-tableau-de-bord-administrateur')
regle('contenu|continuer|', 'page', 'étape 3 de la première connexion : l’engagement et l’avis de journalisation', cible='N25.1-connexion-premiere-connexion-avis')
regle('contenu|j’accepte|', 'page', 'engagement accepté : le compte s’ouvre sur le tableau de bord de l’éditeur', cible='N25.2-tableau-de-bord-operateur')

# e-mails de la partie
regle('contenu|ouvrir l’espace de l’éditeur|', 'page', 'lien d’une alerte aux administrateurs de l’éditeur : la page de connexion de l’espace de l’éditeur', cible='N25.1-connexion-formulaire')
regle('contenu|ouvrir mon compte|', 'page', 'e-mail d’invitation d’un opérateur : la première connexion', cible='N25.1-connexion-premiere-connexion-invitation')
regle('contenu|confirmer mon adresse|', 'hors', 'e-mail de confirmation d’adresse du propriétaire : écran « la nouvelle adresse est confirmée », partie 2', hors='2:P11-adresse-confirmee')
regle('contenu|voir les pages lues|', 'page', 'e-mail « l’accès de l’éditeur est fermé » : la liste des pages lues de la société (S. Haddad)', cible='N25.19-assistance-pages-lues')

# ---------------------------------------------------------------- déconnexion
regle('contenu|déconnexion|', 'page', 'Déconnexion de l’espace de l’éditeur : la page de connexion de l’opérateur', cible='N25.1-connexion-formulaire')
regle('contenu|déconnexion|umout', 'hors', 'Déconnexion d’une société : la page de connexion avec « session terminée », partie 2b', hors='2b:C1-connexion-session-terminee')
regle('menu|OA*|déconnexion', 'hors', 'règle 7 : la page de connexion n’est pas une page du compte ; dessinée dans cette partie (N25.1) pour l’opérateur', hors='25:N25.1-connexion-formulaire')
regle('menu|OB*|déconnexion', 'hors', 'règle 7 : la page de connexion n’est pas une page du compte ; dessinée dans cette partie (N25.1) pour l’opérateur', hors='25:N25.1-connexion-formulaire')

# ---------------------------------------------------------------- menu de l'espace de l'éditeur : Opérateur A (administrateur)
OA = 'menu|OA*|'
regle(OA + 'oa opérateur a administrateur de l’éditeur', 'page', 'tuile du compte : le tableau de bord de l’éditeur, même compte (Opérateur A)', cible='N25.2-tableau-de-bord-administrateur')
regle(OA + 'sociétés', 'page', 'Sociétés : la liste des sociétés, même compte (Opérateur A)', cible='N25.3-societes-liste')
regle(OA + 'à traiter', 'page', 'À traiter : la liste des procédures de l’éditeur (menu « À traiter 7 »), même compte', cible='N25.8-liste-des-procedures')
regle(OA + 'récupérations', 'page', 'Récupérations : la liste des récupérations et transferts, même compte', cible='N25.9-recuperations-liste')
regle(OA + 'ouvertures', 'page', 'Ouvertures : la liste des ouvertures, même compte', cible='N25.11-ouvertures-liste')
regle(OA + 'abonnements', 'page', 'Abonnements : la vue du mois des factures de PILIQI, même compte', cible='N25.16-vue-du-mois')
regle(OA + 'attestations', 'page', 'Attestations : la liste des attestations de l’éditeur, même compte', cible='N25.15-attestations-liste')
regle(OA + 'violations et demandes', 'page', 'Violations et demandes : le registre des violations, même compte', cible='N25.17-violations-registre')
regle(OA + 'journal de l’éditeur', 'page', 'Journal de l’éditeur : la liste, même compte', cible='N25.12-journal-liste')
regle(OA + 'opérateurs', 'page', 'Opérateurs : la liste des opérateurs, même compte', cible='N25.14-operateurs-liste')
regle(OA + 'journaux du système', 'page', 'Journaux du système : la liste, même compte', cible='N25.13-journaux-liste')
regle(OA + 'statistiques', 'page', 'Statistiques : l’état du jour, même compte', cible='N25.18-statistiques-jour')

# Opérateur B (opérateur simple)
OB = 'menu|OB*|'
regle(OB + 'ob opérateur b opérateur', 'page', 'tuile du compte : le tableau de bord vu par un opérateur, même compte (Opérateur B)', cible='N25.2-tableau-de-bord-operateur')
regle(OB + 'tableau de bord', 'page', 'Tableau de bord : vu par un opérateur, même compte (Opérateur B)', cible='N25.2-tableau-de-bord-operateur')
regle(OB + 'à traiter', 'page', 'À traiter : les gestes à approuver, même compte (Opérateur B)', cible='N25.7-a-traiter-gestes-a-approuver')
for lib, nom, cible in [('sociétés', 'Sociétés', 'N25.3-societes-liste'), ('récupérations', 'Récupérations', 'N25.9-recuperations-liste'),
                        ('ouvertures', 'Ouvertures', 'N25.11-ouvertures-liste'), ('abonnements', 'Abonnements', 'N25.16-vue-du-mois'),
                        ('attestations', 'Attestations', 'N25.15-attestations-liste'), ('violations et demandes', 'Violations et demandes', 'N25.17-violations-registre'),
                        ('journal de l’éditeur', 'Journal de l’éditeur', 'N25.12-journal-liste')]:
    regle(OB + lib, 'hors', 'règle 7 : l’écran « %s » est dessiné dans la partie pour l’Opérateur A (%s) ; une entrée de menu ne mène jamais à la page d’un autre compte' % (nom, cible),
          hors='25:' + cible)
elem('N25.11-ouverte-cadre-rouge', idx('N25.11-ouverte-cadre-rouge', 'MO MOBILE EXPRESS SIREN 005 569 900', 1, 'menu'), 'hors',
     'tuile de la société lue dans le cadre rouge : son tableau de bord est dessiné en partie 11 (règle 7 : pas de lien d’un opérateur vers une page de société)', hors='11:E11.5-accueil-de-la-societe')
elem('N25.11-page-interdite', idx('N25.11-page-interdite', 'MO MOBILE EXPRESS SIREN 005 569 900', 1, 'menu'), 'hors',
     'tuile de la société lue dans le cadre rouge : son tableau de bord est dessiné en partie 11 (règle 7 : pas de lien d’un opérateur vers une page de société)', hors='11:E11.5-accueil-de-la-societe')

# ---------------------------------------------------------------- menu d'une société (S. Haddad, Morel, Ferrand, Fontaine) et du cabinet
SH = 'menu|SH*|'
for pg in ['E25.2-societe-mise-en-demeure', 'E25.2-societe-suspension-levee', 'E25.7-etablissement-bandeau-suspendu']:
    elem(pg, idx(pg, 'MO MOBILE EXPRESS SIREN 005 569 900', 1, 'menu'), 'page', 'tuile de la société : son tableau de bord, la page même (même compte, S. Haddad)', cible=pg)
elem('E25.8-a-faire-actes-de-l-editeur-proprietaire', idx('E25.8-a-faire-actes-de-l-editeur-proprietaire', 'MO MOBILE EXPRESS SIREN 005 569 900', 1, 'menu'),
     'page', 'tuile de la société : son tableau de bord, la page même (même compte, S. Haddad)', cible='E25.8-a-faire-actes-de-l-editeur-proprietaire')
regle(SH + 'mo mobile express siren', 'page', 'tuile de la société : le tableau de bord « À faire » de S. Haddad, même compte', cible='E25.8-a-faire-actes-de-l-editeur-proprietaire')
regle(SH + 'tableau de bord', 'page', 'Tableau de bord : le « À faire » de S. Haddad, même compte', cible='E25.8-a-faire-actes-de-l-editeur-proprietaire')
regle(SH + 'journal d’audit', 'page', 'Journal d’audit : les actes de l’éditeur, même compte (S. Haddad)', cible='E25.1-journal-d-audit-actes-de-l-editeur')
regle(SH + 'établissements', 'hors', 'liste des établissements de S. Haddad : dessinée en partie 09 (la page de la partie est celle d’un autre compte : règle 7)', hors='09:E9.12-etablissements-adresse-de-reception')
regle(SH + 'comptabilité', 'hors', 'comptabilité de S. Haddad : dessinée en partie 11', hors='11:E11.6-comptabilite-tenue-dans-piliqi')
regle('menu|JM*|journal d’audit', 'hors', 'journal d’audit de la société : dessiné en partie 1b (S. Haddad) ; autre compte dans cette partie', hors='1b:E1.1-journal-d-audit-periode-et-export')
regle('menu|JM*|établissements', 'hors', 'liste des établissements d’une société : dessinée en partie 09', hors='09:E9.12-etablissements-adresse-de-reception')
regle('menu|CF*|journal d’audit', 'hors', 'journal d’audit de la société : dessiné en partie 1b (S. Haddad) ; autre compte dans cette partie', hors='1b:E1.1-journal-d-audit-periode-et-export')
regle('menu|CF*|comptabilité', 'hors', 'comptabilité d’une société : dessinée en partie 11 (S. Haddad)', hors='11:E11.6-comptabilite-tenue-dans-piliqi')
regle('menu|CF*|ma maison ferrand siren', 'hors', 'tableau de bord d’une société : écran dessiné en partie 11 ; aucune page de la partie ne le montre pour ce compte', hors='11:E11.5-accueil-de-la-societe')
regle('menu|CF*|tableau de bord', 'hors', 'tableau de bord d’une société : écran dessiné en partie 11 ; aucune page de la partie ne le montre pour ce compte', hors='11:E11.5-accueil-de-la-societe')
regle('menu|LF L. Fontaine Administrateur de tous*|établissements', 'hors', 'liste des établissements : dessinée en partie 09', hors='09:E9.12-etablissements-adresse-de-reception')
regle('menu|LF L. Fontaine Administrateur · SAS*|établissements', 'hors', 'liste des établissements : dessinée en partie 09', hors='09:E9.12-etablissements-adresse-de-reception')
regle('menu|LF L. Fontaine Administrateur · SAS*|comptabilité', 'hors', 'comptabilité de la société : dessinée en partie 11', hors='11:E11.6-comptabilite-tenue-dans-piliqi')
elem('E25.8-a-faire-actes-de-l-editeur-administrateur', idx('E25.8-a-faire-actes-de-l-editeur-administrateur', 'MO MOBILE EXPRESS SIREN 005 569 900', 1, 'menu'), 'page',
     'tuile de la société : son tableau de bord, la page même (même compte, L. Fontaine)', cible='E25.8-a-faire-actes-de-l-editeur-administrateur')
CD = 'menu|CD*|'
regle(CD + 'ca cabinet exemple siren', 'page', 'tuile du cabinet : son accueil, même compte (Claire D.)', cible='R25.2-menu-du-cabinet-assistance-de-piliqi')
regle(CD + 'accueil', 'page', 'Accueil du cabinet, même compte (Claire D.)', cible='R25.2-menu-du-cabinet-assistance-de-piliqi')
regle(CD + 'assistance de piliqi', 'a_dessiner', 'l’écran « Assistance de PILIQI » n’est dessiné que pour S. Haddad (société) ; règle 7 : pas de lien d’un cabinet vers une société', ecran='Assistance de PILIQI du cabinet, vue par la propriétaire du cabinet (Claire D.)')
regle(CD + 'nouveau dossier', 'hors', '« Nouveau dossier » du cabinet : partie 13', hors='13:R13.3-nouveau-dossier')
regle(CD + 'portefeuille', 'hors', '« Portefeuille » du cabinet : la liste des dossiers, partie 13', hors='13:R13.3-dossiers-proprietaire')
regle(CD + 'règles fiscales veille et mises à jour', 'hors', 'veille et mises à jour du cabinet : partie 03', hors='03:E3.4-veille-du-cabinet-versions')

# ---------------------------------------------------------------- cartes « À faire » des tableaux de bord d'une société
DASH = ['E25.2-societe-mise-en-demeure', 'E25.2-societe-suspension-levee', 'E25.7-etablissement-bandeau-suspendu',
        'E25.8-a-faire-actes-de-l-editeur-administrateur', 'E25.8-a-faire-actes-de-l-editeur-proprietaire']
for pg in DASH:
    elem_lib(pg, 'Ouvrir', 1, 'hors', 'carte « Données personnelles · demandes ouvertes » : la page des demandes, partie 21', hors='21:N21.1-donnees-personnelles-demandes-ouvertes')
    elem_lib(pg, 'Ouvrir', 2, 'hors', 'carte « Paiement en ligne » (notifications qui n’arrivent plus) : page du paiement en ligne, partie 23', hors='23:N23.1-compte-en-attente-de-verification')
    elem_lib(pg, 'Voir', 1, 'hors', 'carte « Exercice clos depuis dix ans » : conservation et effacement d’un exercice, partie 21', hors='21:N21.6-effacer-un-exercice')
    elem_lib(pg, 'Voir', 2, 'hors', 'carte « Notification de Stripe gardée » : journal d’audit du paiement en ligne, partie 23', hors='23:E23.11-journal-d-audit-paiement-en-ligne')
    elem_lib(pg, 'Ajouter un moyen de paiement', 1, 'hors', 'carte « Abonnement » sans moyen de paiement : la fenêtre « Changer le moyen de paiement », partie 24', hors='24:N24.3-fenetre-prelevement-sepa')
    elem_lib(pg, 'Ajouter un moyen de paiement', 2, 'hors', 'carte « Abonnement » mandat révoqué : la fenêtre « Changer le moyen de paiement », partie 24', hors='24:N24.3-fenetre-prelevement-sepa')
regle('contenu|changer la carte|', 'hors', 'carte « Abonnement » : la fenêtre « Changer le moyen de paiement » avec la carte, partie 24', hors='24:N24.3-fenetre-carte')
regle('contenu|voir la liste|', 'hors', 'carte « Achats à vérifier » : la liste des paires, partie 05', hors='05:N5.9-achats-a-verifier-liste')
regle('contenu|confirmer|', 'hors', 'carte « Compte bancaire à confirmer » : écran du propriétaire, partie 20', hors='20:N20.3-compte-bancaire-a-confirmer-proprietaire')
regle('contenu|vérifié après appel|', 'a_dessiner', 'aucune page d’aucune partie ne montre ce résultat (même décision qu’en parties 23 et 24)', ecran='Confirmation « vérifié après appel » d’une alerte')
regle('contenu|lire l’avis|', 'hors', 'carte « Violation de données signalée » : l’avis non lu, partie 21', hors='21:N21.7-avis-de-violation-non-lu')
regle('contenu|lire l’annonce|', 'hors', 'carte « Nouveau sous-traitant » : l’annonce, partie 21', hors='21:N21.1-sous-traitants-de-piliqi-nouveau-sous-traitant-annonce')
regle('contenu|affecter|', 'hors', 'carte « Banque · versements de Stripe à affecter » : fenêtre d’affectation, partie 23', hors='23:E23.7-affecter-versement-du-prestataire-choix')
regle('contenu|annuler la nomination|m1nomannuler', 'a_dessiner', 'aucune page d’aucune partie ne montre l’état après l’annulation (même décision qu’en parties 23, 24 et 26)', ecran='Annulation de la nomination d’un administrateur')
regle('contenu|garder|m1nomgarder', 'a_dessiner', 'aucune page d’aucune partie ne montre l’état après « Garder » (même décision qu’en parties 23, 24 et 26)', ecran='Nomination d’un administrateur gardée')
regle('contenu|répondre à l’éditeur|', 'page', 'réponse à la mise en demeure : la page « Aide et contact » (adresse de l’éditeur, sans formulaire)', cible='E25.5-aide-et-contact-demande')
regle('contenu|contacter l’éditeur|', 'page', '« Contacter l’éditeur » : la page « Aide et contact » (adresse de l’éditeur, sans formulaire)', cible='E25.5-aide-et-contact-demande')
regle('fenetre|contacter l’éditeur|', 'page', '« Contacter l’éditeur » : la page « Aide et contact » (adresse de l’éditeur, sans formulaire)', cible='E25.5-aide-et-contact-demande')
regle('fenetre|fermer|', 'page', 'fermer la fenêtre de l’intervention : le journal d’audit sous la fenêtre', cible='E25.1-journal-d-audit-actes-de-l-editeur', au_plus_proche=True)
regle('contenu|ouvrir l’attestation|', 'page', 'carte « Attestation de l’éditeur » : l’attestation de Montreuil, version majeure 1 (autre compte de la société : H. Perrin)', cible='E25.9-attestation-version-majeure-et-signataire')
regle('contenu|ouvrir « après votre départ »|', 'hors', '« Après votre départ » : écran dessiné en partie 21', hors='21:N21.8-apres-votre-depart-export-pret')
regle('contenu|télécharger les documents|', 'hors', '« Télécharger les documents » de la société : écran de la partie 11', hors='11:E11.4-telecharger-les-documents-de-la-societe')
regle('contenu|voir les factures de piliqi|', 'hors', 'factures de PILIQI d’une société révoquée : écran de la partie 24', hors='24:E24.10-apres-votre-depart-factures-de-piliqi')
regle('contenu|créer un établissement n|', 'hors', 'début de la création d’un établissement : écrans de la partie 08', hors='08:E8.8-creation-limites-connues')
regle('contenu|gérer|', 'hors', '« Gérer » un établissement : la fiche d’un établissement de la Maison Ferrand, partie 1b', hors='1b:F1.4-a-modification')
regle('contenu|fermer l’établissement|', 'hors', 'fermer un établissement : la fenêtre, partie 24', hors='24:E24.5-fermer-un-etablissement-fenetre')
regle('contenu|rouvrir l’établissement|', 'hors', 'rouvrir un établissement : la fenêtre, partie 24', hors='24:E24.5-rouvrir-un-etablissement-fenetre')
regle('contenu|céder l’établissement|', 'hors', 'céder un établissement : la fenêtre, partie 19', hors='19:E19.9-ceder-etablissement')
regle('contenu|changer de siret|', 'a_dessiner', 'aucune page d’aucune partie ne montre le changement de SIRET d’un établissement', ecran='Changement de SIRET d’un établissement de la Maison Ferrand')
regle('contenu|indiquer comme principal|', 'a_dessiner', 'aucune page d’aucune partie ne montre ce résultat', ecran='Établissement indiqué comme principal de la Maison Ferrand')

# opposition, accès de l'éditeur
regle('contenu|je m’oppose|', 'page', 'opposition faite : l’écran « Opposée » (dessiné pour S. Haddad ; le plus proche pour ce cas)', cible='N25.20-opposition-opposee', au_plus_proche=True, pages=['N25.20-opposition-transfert-en-cours', 'N25.20-opposition-en-cours-administrateur'])
elem('E25.8-a-faire-actes-de-l-editeur-proprietaire', idx('E25.8-a-faire-actes-de-l-editeur-proprietaire', 'Je m’oppose', 1), 'page', 'carte « Récupération du propriétaire » : l’écran d’opposition de S. Haddad, même compte', cible='N25.20-opposition-en-cours')
elem('E25.8-a-faire-actes-de-l-editeur-administrateur', idx('E25.8-a-faire-actes-de-l-editeur-administrateur', 'Je m’oppose', 1), 'page', 'carte « Récupération du propriétaire » : l’écran d’opposition de L. Fontaine, même compte', cible='N25.20-opposition-en-cours-administrateur')
elem('N25.20-opposition-en-cours', idx('N25.20-opposition-en-cours', 'Je m’oppose', 1), 'page', 'opposition faite : « Opposée », même compte (S. Haddad)', cible='N25.20-opposition-opposee')
elem('N25.20-opposition-cabinet', idx('N25.20-opposition-cabinet', 'Je m’oppose', 1), 'a_dessiner', 'l’état « Opposée » n’est dessiné que pour S. Haddad (société) ; règle 7 : pas de lien d’un cabinet vers une société', ecran='Opposition : opposée, vue par la propriétaire du cabinet (Claire D.)')
elem('R25.2-menu-du-cabinet-assistance-de-piliqi', idx('R25.2-menu-du-cabinet-assistance-de-piliqi', 'Je m’oppose', 1), 'page', 'carte « Récupération de l’accès du propriétaire du cabinet » : l’écran d’opposition du cabinet, même compte', cible='N25.20-opposition-cabinet')
elem('EM25.5-email-recuperation', 0, 'page', 'e-mail « récupération en cours » : l’écran d’opposition à une récupération', cible='N25.20-opposition-en-cours')
elem('EM25.5-email-transfert', 0, 'page', 'e-mail « transfert demandé » : l’écran d’opposition à un transfert', cible='N25.20-opposition-transfert-en-cours')

regle('contenu|voir l’accès|', 'page', 'carte « Accès de l’éditeur » : l’accès en cours, même compte (S. Haddad)', cible='N25.19-assistance-en-cours', pages=['E25.8-*'])
regle('contenu|voir l’accès|', 'page', 'voir l’accès ouvert : la lecture dans le cadre rouge (autre compte : Opérateur B)', cible='N25.11-ouverte-cadre-rouge', pages=['N25.11-*'])
regle('contenu|fermer l’accès|', 'page', 'fermer l’accès de l’éditeur : l’accès fermé, même compte (S. Haddad)', cible='N25.19-assistance-fermee', pages=['E25.8-*', 'N25.19-*', 'EM25.*'])
regle('contenu|fermer l’accès|', 'page', 'fermer l’ouverture : l’état « refermée » (Opérateur A ; autre compte pour l’Opérateur B)', cible='N25.11-etat-refermee', pages=['N25.11-*'])
regle('contenu|fermer l’accès|', 'a_dessiner', 'l’état « fermée » de l’assistance n’est dessiné que pour S. Haddad (société) ; règle 7 : pas de lien d’un cabinet vers une société', ecran='Assistance de PILIQI du cabinet : accès fermé, vu par la propriétaire du cabinet (Claire D.)', pages=['R25.*'])
regle('contenu|ouvrir l’accès|', 'page', 'accès demandé à l’éditeur : l’état « demandée », même compte', cible='N25.19-assistance-demandee')
regle('contenu|annuler la demande|', 'page', 'demande annulée : « Aucun accès », même compte', cible='N25.19-assistance-aucune')
regle('contenu|pages lues|', 'page', 'pages lues par l’éditeur, même compte', cible='N25.19-assistance-pages-lues')
regle('contenu|retour|', 'page', 'retour à l’accès d’où l’on vient (le plus proche : accès en cours)', cible='N25.19-assistance-en-cours', au_plus_proche=True)
regle('contenu|prendre la demande|', 'page', 'prendre la demande : le formulaire « Prendre la demande du propriétaire » (même société)', cible='N25.11-prendre-la-demande', pages=['N25.11-etat-demandee'])
regle('contenu|prendre la demande|', 'page', 'demande prise : l’ouverture ouverte, même compte, même société', cible='N25.11-etat-ouverte')
regle('contenu|ouvrir un accès|', 'page', 'ouvrir un accès pour la société : le formulaire « incident » (Mobile Express)', cible='N25.11-ouvrir-un-acces-incident', pages=['N25.4-fiche-societe-validee*', 'N25.11-*'])
regle('contenu|ouvrir un accès|', 'page', 'ouvrir un accès pour la société : le formulaire « incident » (celui de Mobile Express, autre société)', cible='N25.11-ouvrir-un-acces-incident', au_plus_proche=True)

# ---------------------------------------------------------------- espace de l'éditeur : tableaux de bord et listes
regle('contenu|ouvrir « à traiter »|', 'page', 'À traiter : les gestes à approuver (Opérateur B)', cible='N25.7-a-traiter-gestes-a-approuver', pages=['N25.2-tableau-de-bord-operateur'])
regle('contenu|ouvrir « à traiter »|', 'page', 'À traiter : la liste des procédures (Opérateur A)', cible='N25.8-liste-des-procedures')
elem_lib('N25.2-tableau-de-bord-administrateur', 'Ouvrir la société', 1, 'page', 'alerte « Ticket Z non signé » : la fiche de SARL Atelier Nord', cible='N25.4-fiche-societe-attente')
elem_lib('N25.2-tableau-de-bord-administrateur', 'Ouvrir la société', 2, 'page', 'alerte « Écart de la vérification de la nuit » : la fiche de SAS Maison Ferrand', cible='N25.4-fiche-societe-mise-en-demeure')
elem_lib('N25.2-tableau-de-bord-operateur', 'Ouvrir la société', 1, 'page', 'alerte « Ticket Z non signé » : la fiche de SARL Atelier Nord (dessinée pour l’Opérateur A)', cible='N25.4-fiche-societe-attente')
elem_lib('N25.2-tableau-de-bord-operateur', 'Ouvrir la société', 2, 'page', 'alerte « Écart de la vérification de la nuit » : la fiche de SAS Maison Ferrand (dessinée pour l’Opérateur A)', cible='N25.4-fiche-societe-mise-en-demeure')
regle('contenu|ouvrir le journal|', 'page', 'alerte « Connexion inhabituelle » : le journal de l’éditeur', cible='N25.12-journal-liste')
regle('contenu|ouvrir les statistiques|', 'page', 'bloc « Aujourd’hui » : les statistiques du jour', cible='N25.18-statistiques-jour')
regle('contenu|chercher|', 'page', 'recherche de sociétés : la liste des résultats', cible='N25.3-societes-liste', au_plus_proche=True)

# fiche d'une société
regle('contenu|préparer une suspension|', 'page', 'préparer une suspension : le formulaire de suspension d’une société', cible='N25.10-suspension-societe')
regle('contenu|envoyer un courrier|', 'page', 'envoyer un nouveau courrier à la société (Atelier Nord)', cible='N25.8-envoyer-un-courrier', pages=['N25.4-fiche-societe-attente'])
regle('contenu|envoyer un courrier|', 'page', 'envoyer un nouveau courrier : le formulaire (celui de SARL Atelier Nord, autre société)', cible='N25.8-envoyer-un-courrier', au_plus_proche=True)
regle('contenu|clore l’inscription|', 'page', 'clore l’inscription de SARL Atelier Nord : le formulaire de la procédure', cible='N25.8-clore-une-inscription')
regle('contenu|suspendre maintenant|', 'page', 'suspendre sans attendre le terme : le formulaire « sans préavis »', cible='N25.10-suspension-sans-preavis', au_plus_proche=True)
regle('contenu|lever la suspension|', 'page', 'lever la suspension de SARL Atelier Morel : le formulaire', cible='N25.10-suspension-levee')
regle('contenu|identité et état|', 'page', 'onglet « Identité et état » de la fiche d’une société validée', cible='N25.4-fiche-societe-validee')
regle('contenu|ouvrir dans « abonnements »|', 'page', 'ouvrir l’abonnement de la société dans « Abonnements » : la vue du mois', cible='N25.16-vue-du-mois', au_plus_proche=True)
regle('contenu|suspendre cet établissement|', 'page', 'suspendre un établissement : le formulaire', cible='N25.10-suspension-etablissement')
regle('contenu|écrire une formule propre|', 'page', 'écrire une formule propre à la société : le formulaire', cible='N25.21-ecrire-formule-propre')
regle('contenu|préparer un changement|', 'page', 'changer la formule propre : le même formulaire (le plus proche)', cible='N25.21-ecrire-formule-propre', au_plus_proche=True)
regle('contenu|préparer le retrait|', 'page', 'retirer la formule propre : le même formulaire (le plus proche)', cible='N25.21-ecrire-formule-propre', au_plus_proche=True)
regle('contenu|voir le geste approuvé|', 'page', 'le geste approuvé : l’écran « Geste à deux : approuvé et fait » (autre compte : Opérateur B)', cible='N25.7-geste-approuve')
regle('contenu|préparer une récupération|', 'page', 'préparer une récupération pour ce compte : la page de décision d’une récupération', cible='N25.9-recuperation-a-decider', au_plus_proche=True)

# gestes à deux
regle('contenu|préparer|', 'page', 'révocation préparée : le modèle « en attente d’un second opérateur » (même société, SARL Delta Services)', cible='N25.6-modele-en-attente', pages=['N25.6-modele-brouillon', 'N25.6-modele-refuse-par-un-controle', 'N25.8-revoquer-une-societe*'])
regle('contenu|préparer|', 'page', 'levée préparée : l’état « levée » de la suspension de SARL Atelier Morel (même société ; l’état « levée préparée » n’est pas dessiné)', cible='N25.10-etat-levee', pages=['N25.10-suspension-levee'], au_plus_proche=True)
regle('contenu|préparer|', 'page', 'suspension préparée : l’état « prête à suspendre » (celui de SARL Atelier Morel)', cible='N25.10-etat-prete-a-suspendre', pages=['N25.10-*'], au_plus_proche=True)
regle('contenu|préparer|', 'page', 'geste à deux préparé : l’écran « vu par l’opérateur qui l’a préparé »', cible='N25.7-geste-premier-operateur', au_plus_proche=True)
regle('contenu|faire|', 'page', 'procédure à un opérateur faite : la fiche de la société (Atelier Nord, inscription close)', cible='N25.4-fiche-societe-close', pages=['N25.8-clore-une-inscription*'])
regle('contenu|faire|', 'page', 'procédure à un opérateur faite : la fiche de SARL Atelier Nord', cible='N25.4-fiche-societe-attente', pages=['N25.8-envoyer-un-courrier*', 'N25.8-examiner-les-pieces*'])
regle('contenu|faire|', 'page', 'procédure à un opérateur faite : la fiche de la société (le plus proche : SAS Mobile Express)', cible='N25.4-fiche-societe-validee', au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire : la liste des procédures', cible='N25.8-liste-des-procedures', pages=['N25.8-*', 'N25.6-*'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler la suspension d’un établissement : la fiche, onglet Établissements', cible='N25.4-fiche-societe-validee-etablissements', pages=['N25.10-suspension-etablissement'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler la levée : la fiche de SARL Atelier Morel suspendue par l’éditeur', cible='N25.4-fiche-societe-suspendue-editeur', pages=['N25.10-suspension-levee'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire de suspension : la fiche de la société', cible='N25.4-fiche-societe-validee', pages=['N25.10-*'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire d’ouverture : la liste des ouvertures', cible='N25.11-ouvertures-liste', pages=['N25.11-*'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire : la liste des opérateurs', cible='N25.14-operateurs-liste', pages=['N25.14-*'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire : la fiche de la société, abonnement', cible='N25.21-fiche-abonnement-sans-formule-propre', pages=['N25.21-*'], au_plus_proche=True)
regle('contenu|annuler|', 'page', 'annuler le formulaire : la vue du mois des abonnements', cible='N25.16-vue-du-mois', pages=['N25.16-*'], au_plus_proche=True)
regle('contenu|retirer ma préparation|', 'page', 'préparation retirée : retour à la liste des procédures à traiter', cible='N25.8-liste-des-procedures')
regle('contenu|approuver|', 'page', 'geste approuvé : « approuvé et fait » (Opérateur B)', cible='N25.7-geste-approuve')
elem('N25.9-recuperation-recue', idx('N25.9-recuperation-recue', 'Refuser', 1), 'page', 'refuser la demande de récupération : l’écran « refusée »', cible='N25.9-recuperation-refusee')
elem('N25.7-geste-en-attente', idx('N25.7-geste-en-attente', 'Refuser', 1), 'page', 'geste refusé par le second opérateur : l’écran « refusé »', cible='N25.7-geste-refuse')
elem('N25.21-geste-formule-propre-en-attente', idx('N25.21-geste-formule-propre-en-attente', 'Refuser', 1), 'page', 'geste refusé par le second opérateur : l’écran « refusé » (autre geste)', cible='N25.7-geste-refuse', au_plus_proche=True)
elem('R25.2-menu-du-cabinet-assistance-de-piliqi', idx('R25.2-menu-du-cabinet-assistance-de-piliqi', 'Refuser', 1), 'hors', 'refuser la demande de lien : retour à la liste des dossiers, partie 13', hors='13:R13.3-dossiers-proprietaire')
for pg in ['N25.7-a-traiter-gestes-a-approuver']:
    for k in (1, 2, 3):
        elem_lib(pg, 'Ouvrir', k, 'page', 'ouvrir un geste à approuver : le geste vu par le second opérateur (Opérateur B)', cible='N25.7-geste-en-attente', au_plus_proche=(k != 1))

# liste des procédures (ordre de la liste)
PROC = ['N25.8-clore-une-inscription', 'N25.8-examiner-les-pieces', 'N25.8-envoyer-un-courrier', 'N25.8-revoquer-une-societe',
        'N25.8-liberer-le-siret-d-un-etablissement', 'N25.8-liberer-un-siret-saisi-par-erreur', 'N25.8-corriger-le-territoire',
        'N25.8-ordre-des-experts-comptables', 'N25.8-controler-le-code-d-activite', 'N25.8-examiner-un-siren', 'N25.8-corriger-un-siren',
        'N25.8-changer-la-fin-d-exercice', 'N25.8-annuler-une-cession', 'N25.8-retirer-un-ticket-z-non-signe', 'N25.8-transmettre-une-demande',
        'N25.8-charger-un-referentiel', 'N25.10-suspension-societe', 'N25.9-recuperations-liste', 'N25.11-ouvrir-un-acces-incident', 'N25.16-avoir-de-piliqi']
for k, cible in enumerate(PROC, 1):
    elem_lib('N25.8-liste-des-procedures', 'Ouvrir', k, 'page', 'ligne n° %d de la liste des procédures : son formulaire' % k, cible=cible)

# récupérations
regle('contenu|préparer la décision|', 'page', 'décision préparée : l’écran « geste vu par l’opérateur qui l’a préparé »', cible='N25.7-geste-premier-operateur', au_plus_proche=True)
regle('contenu|envoyer le courrier|', 'page', 'courrier recommandé envoyé : l’état « courrier envoyé »', cible='N25.9-recuperation-courrier-envoye')
regle('contenu|envoyer un nouveau courrier|', 'page', 'nouveau courrier : le formulaire « Envoyer un nouveau courrier »', cible='N25.8-envoyer-un-courrier', au_plus_proche=True)
regle('contenu|ouvrir dans la page|', 'a_dessiner', 'la pièce ouverte dans la page, jamais téléchargée : aucune page ne la montre', ecran='Pièce du demandeur ouverte dans la page (Kbis, pièce d’identité, mandat)')

# journaux, opérateurs, attestations, abonnements, violations
regle('contenu|afficher|go', 'affichage', 'déplier une entrée du journal d’audit : le détail se lit dans la page, sans serveur (règle du journal d’audit)')
regle('contenu|marquer comme lu|', 'page', 'journal marqué lu : l’écran « tout lu »', cible='N25.13-journaux-tout-lu', au_plus_proche=True)
regle('contenu|inviter un opérateur|', 'page', 'inviter un opérateur : le formulaire', cible='N25.14-inviter')
regle('contenu|adresses ip autorisées|', 'page', 'adresses IP autorisées : la liste', cible='N25.14-adresses-ip')
regle('contenu|changer le rôle|', 'page', 'changer le rôle d’un opérateur : le formulaire', cible='N25.14-changer-le-role')
regle('contenu|désactiver|', 'page', 'désactiver un opérateur : le formulaire', cible='N25.14-desactiver')
regle('contenu|revoir|', 'page', 'revoir le compte de l’opérateur : la revue des comptes', cible='N25.14-revue')
regle('contenu|revoir opérateur c|', 'page', 'revue faite : retour à la liste des opérateurs (l’état « revu » n’est pas dessiné)', cible='N25.14-operateurs-liste', au_plus_proche=True)
regle('contenu|inviter pour son remplacement|', 'page', 'inviter un opérateur pour le remplacer : le formulaire d’invitation', cible='N25.14-inviter')
regle('contenu|retirer|', 'page', 'retirer une adresse IP : un geste à deux, préparé (le plus proche : geste d’une autre procédure)', cible='N25.7-geste-premier-operateur', au_plus_proche=True)
regle('contenu|ajouter une adresse|', 'a_dessiner', 'le formulaire d’ajout d’une adresse IP (geste à deux) n’est dessiné nulle part', ecran='Ajouter une adresse IP autorisée : le formulaire du geste à deux')
elem('N25.14-operateurs-liste', idx('N25.14-operateurs-liste', 'Voir', 1), 'page', 'voir le compte de l’Opérateur A : la revue des comptes (le plus proche)', cible='N25.14-revue', au_plus_proche=True)
regle('contenu|ouvrir le pdf du modèle|', 'a_dessiner', 'aucune page ne montre le PDF du modèle d’attestation', ecran='PDF du modèle d’attestation de l’éditeur, version majeure 1')
regle('contenu|signer le modèle de la version majeure|', 'page', 'signer le modèle de la version majeure 1 : le formulaire', cible='N25.15-signer-le-modele')
regle('contenu|signer le modèle|', 'page', 'modèle signé : retour à la liste des attestations (l’état « signé » n’est pas dessiné)', cible='N25.15-attestations-liste', au_plus_proche=True)
elem_lib('N25.15-attestations-liste', 'Redonner une copie', 1, 'page', 'redonner une copie d’attestation (Cayenne) : le formulaire (celui de SARL Atelier Nord)', cible='N25.15-redonner-une-copie', au_plus_proche=True)
elem_lib('N25.15-attestations-liste', 'Redonner une copie', 2, 'page', 'redonner une copie d’attestation (Montreuil) : le formulaire (celui de SARL Atelier Nord)', cible='N25.15-redonner-une-copie', au_plus_proche=True)
elem_lib('N25.15-attestations-liste', 'Redonner une copie', 3, 'page', 'redonner une copie d’attestation (Siège, SARL Atelier Nord) : le formulaire', cible='N25.15-redonner-une-copie')
elem('N25.15-redonner-une-copie', idx('N25.15-redonner-une-copie', 'Redonner une copie', 1), 'page', 'copie redonnée : retour à la liste des attestations', cible='N25.15-attestations-liste', au_plus_proche=True)
regle('contenu|émettre un avoir de piliqi|', 'page', 'émettre un avoir de PILIQI : le formulaire', cible='N25.16-avoir-de-piliqi')
regle('contenu|noter un virement reçu|', 'page', 'noter un virement reçu : le formulaire', cible='N25.16-virement-recu')
regle('contenu|noter le virement|', 'page', 'virement noté : la facture de PILIQI (l’état « payée » n’est pas dessiné)', cible='N25.16-facture-de-piliqi', au_plus_proche=True)
regle('contenu|télécharger le pdf|', 'hors', 'PDF d’une facture de PILIQI : dessiné en partie 24', hors='24:N24.6-facture-de-l-annee')
elem_lib('N25.16-vue-du-mois', 'Ouvrir', 1, 'page', 'ligne « -000012 » de Mobile Express : la facture de PILIQI (celle du -000010, même société)', cible='N25.16-facture-de-piliqi', au_plus_proche=True)
elem_lib('N25.16-vue-du-mois', 'Ouvrir', 2, 'page', 'ligne « -000010 » de Mobile Express, en retard : la facture de PILIQI', cible='N25.16-facture-de-piliqi')
elem_lib('N25.16-vue-du-mois', 'Ouvrir', 3, 'page', 'ligne du Cabinet Exemple : la facture de PILIQI (celle de Mobile Express)', cible='N25.16-facture-de-piliqi', au_plus_proche=True)
elem_lib('N25.16-vue-du-mois', 'Ouvrir', 4, 'page', 'ligne de la Maison Ferrand : la facture de PILIQI (celle de Mobile Express)', cible='N25.16-facture-de-piliqi', au_plus_proche=True)
regle('contenu|transmettre une demande|', 'page', 'transmettre une demande : le formulaire', cible='N25.17-demande-transmettre')
regle('contenu|transmettre|', 'page', 'demande transmise : la liste des demandes transmises', cible='N25.17-demandes-liste', au_plus_proche=True)
regle('contenu|noter une violation|', 'page', 'noter une violation : le formulaire', cible='N25.17-violation-noter')
regle('contenu|noter la violation|', 'page', 'violation notée : sa fiche (V-2027-002)', cible='N25.17-violation-fiche', au_plus_proche=True)
regle('contenu|noter l’avis à la cnil|', 'page', 'avis noté : la fiche de la violation (l’état « CNIL prévenue » n’est pas dessiné)', cible='N25.17-violation-fiche', au_plus_proche=True)
regle('contenu|prévenir les sociétés touchées|', 'page', 'sociétés prévenues : la fiche de la violation (l’état « sociétés prévenues » n’est pas dessiné)', cible='N25.17-violation-fiche', au_plus_proche=True)
elem_lib('N25.17-violations-registre', 'Ouvrir', 1, 'page', 'ligne V-2027-002 : sa fiche', cible='N25.17-violation-fiche')
elem_lib('N25.17-violations-registre', 'Ouvrir', 2, 'page', 'ligne V-2027-001 : la fiche d’une violation (celle de V-2027-002)', cible='N25.17-violation-fiche', au_plus_proche=True)
elem_lib('N25.17-violations-registre', 'Ouvrir', 3, 'page', 'ligne V-2026-004 : la fiche d’une violation (celle de V-2027-002)', cible='N25.17-violation-fiche', au_plus_proche=True)

# attestation de l'établissement (H. Perrin)
for pg in ['E25.9-attestation-version-majeure-et-signataire', 'F25.10-attestation-version-majeure']:
    elem_lib(pg, 'Caisse sécurisée', 1, 'hors', '« Caisse sécurisée › Attestation » : le registre de la caisse sécurisée, partie 06', hors='06:E6.8-registre-attestation-et-archives')
    n = 0
    for e in PAGES[pg]['elements']:
        if e['libelle'].startswith('Télécharger l’attestation'):
            n += 1
            elem(pg, e['i'], 'a_dessiner', 'aucune page ne montre le PDF de l’attestation individuelle de l’éditeur', ecran='PDF de l’attestation individuelle de l’éditeur (version majeure 1)')
        if e['libelle'] == 'Signer le volet 2':
            elem(pg, e['i'], 'hors', 'volet 2 signé : l’écran « Attestation · volet 2 signé », partie 06', hors='06:N6.7-attestation-signee')
        if e['libelle'] == 'Afficher le mot de passe':
            elem(pg, e['i'], 'affichage', 'afficher ou masquer le mot de passe saisi : l’affichage seul')
elem('R25.1-journal-du-cabinet-actes-de-l-editeur', idx('R25.1-journal-du-cabinet-actes-de-l-editeur', 'Télécharger la période (CSV)', 1), 'affichage', 'télécharge un fichier CSV : aucun autre écran (même décision qu’en partie 09)')

# ---------------------------------------------------------------- accueil du cabinet (R25.2) : mêmes cartes que R24.2 (partie 24)
inv24, dec24 = D.charger('24')
fin24, err24, _ = D.fusionner(inv24, dec24)
P24 = {p['page']: p for p in inv24['pages']}['R24.2-accueil-du-cabinet-menu-et-a-faire']
dec24_non_meca = [e['i'] for e in P24['elements'] if e['zone'] == 'contenu' and e['decision']['etat'] != 'decide' and e['libelle'] != 'Déconnexion']
RP = 'R25.2-menu-du-cabinet-assistance-de-piliqi'
r25 = [e for e in PAGES[RP]['elements'] if e['zone'] == 'contenu' and e['decision']['etat'] != 'decide' and e['libelle'] != 'Déconnexion']
EXTRA = ('Je m’oppose', 'Fermer l’accès', 'Refuser')  # propres à la partie 25 ; « Refuser » est décidé ci-dessus
r25_commun = [e for e in r25 if e['libelle'] not in ('Je m’oppose', 'Fermer l’accès')]
# « Refuser » existe aussi en partie 24 (demande de lien) : même ordre
assert [e['libelle'] for e in r25_commun] == [P24['elements'][i]['libelle'] for i in dec24_non_meca], 'cartes différentes'
SPECIAUX = {
    'Ajouter un moyen de paiement': ('hors', 'moyen de paiement de l’abonnement du cabinet : partie 24', '24:N24.1-abonnement-cabinet'),
    'Ouvrir l’administration de la société': ('a_dessiner', "l’administration de la société du cabinet n’est dessinée que pour S. Haddad (société) ; règle 7 : pas de lien d’un cabinet vers une société", 'Administration de la société du cabinet, vue par la propriétaire du cabinet'),
}
for e25, i24 in zip(r25_commun, dec24_non_meca):
    if e25['libelle'] == 'Refuser':
        continue
    x = fin24['R24.2-accueil-du-cabinet-menu-et-a-faire'][i24]
    lib = e25['libelle']
    if lib in SPECIAUX:
        a, raison, c = SPECIAUX[lib]
        if a == 'hors':
            elem(RP, e25['i'], 'hors', raison, hors=c)
        else:
            elem(RP, e25['i'], 'a_dessiner', raison, ecran=c)
        continue
    if x['action'] == 'hors':
        elem(RP, e25['i'], 'hors', x['motif'], hors=x.get('cible_hors'))
    elif x['action'] == 'a_dessiner':
        elem(RP, e25['i'], 'a_dessiner', x['motif'], ecran=x['ecran'])
    else:
        raise SystemExit('décision inattendue en 24 : %s %s' % (lib, x['action']))
# ajustements de cartes dont la partie 24 n'avait pas trouvé la page
byidx = {e['index']: e for e in ELEMENTS if e['page'] == RP}
ouv = [e25 for e25 in r25_commun if e25['libelle'] == 'Ouvrir']
for e in ELEMENTS:
    if e['page'] == RP and e['decision'] == 'hors' and e.get('cible_hors') is None:
        pass


def fixe(index, hors, raison):
    for e in ELEMENTS:
        if e['page'] == RP and e['index'] == index:
            e['cible_hors'] = hors
            e['raison'] = raison
            return
    raise SystemExit('fixe : %d' % index)


# repères par texte de la carte : « Mes signatures » et invitations
order = [e['i'] for e in r25_commun]
# les trois derniers « Ouvrir » avant « Échéancier » sont « Mes signatures » ; les deux « Ouvrir » après « Refuser » sont les invitations
i_ech = [e['i'] for e in r25_commun if e['libelle'] == 'Échéancier'][0]
sign = [e['i'] for e in r25_commun if e['libelle'] == 'Ouvrir' and e['i'] < i_ech][-3:]
fixe(sign[0], '17:N17.6-lettre-de-mission-signer-pour-le-cabinet', 'carte « Mes signatures » : les lettres de mission à signer, partie 17')
fixe(sign[1], '17:N17.1-cloture-etape-6-cloture-definitive', 'carte « Mes signatures » : la clôture définitive, partie 17')
i_ref = [e['i'] for e in PAGES[RP]['elements'] if e['libelle'] == 'Refuser'][0]
inv_cards = [e['i'] for e in r25_commun if e['libelle'] == 'Ouvrir' and i_ref < e['i'] < [x['i'] for x in r25_commun if x['libelle'] == 'Voir la fiche'][0]]
for i in inv_cards:
    fixe(i, '24:R24.1-dossiers-invitations-envoyees-qui-paie', 'carte « invitation du cabinet » : les invitations envoyées, partie 24')

# ---------------------------------------------------------------- sortie
out = {'partie': '25', 'commencer': 'N25.1-connexion-formulaire', 'regles': REGLES, 'elements': ELEMENTS}
json.dump(out, open('parties/25/decisions.json', 'w'), ensure_ascii=False, indent=1)
print(len(REGLES), 'règles,', len(ELEMENTS), 'éléments')
