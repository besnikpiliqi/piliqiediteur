"""Écrit parties/07/decisions.json depuis l'inventaire (python3 -I generer.py)."""
import json
import re

RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/07/'
inv = json.load(open(RACINE + 'inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}

regles = []
elements = []


def regle(cle, decision, raison, cible=None, hors=None, ecran=None, pages=None, au=False, **kw):
    r = {'cle': cle, 'decision': decision, 'raison': raison}
    if cible:
        r['cible'] = cible
    if decision == 'hors':
        r['cible_hors'] = hors
    if ecran:
        r['ecran'] = ecran
    if pages:
        r['pages'] = pages
    if au:
        r['au_plus_proche'] = True
    r.update(kw)
    regles.append(r)


def par_page(sous_cle, table, raison_defaut=''):
    """Une décision d'élément par élément de l'inventaire « à décider » dont la clé contient `sous_cle` :
    table = {page: (decision, cible_ou_hors_ou_ecran, au, raison)} ; une page absente de la table est signalée."""
    manque = []
    for n, p in PAGES.items():
        for e in p['elements']:
            if e['decision']['etat'] != 'a_decider' or sous_cle not in e['cle']:
                continue
            if n not in table:
                manque.append((n, e['i'], e['libelle']))
                continue
            t = table[n]
            if isinstance(t, dict):
                t = t.get(e['i'], t.get('*'))
                if t is None:
                    manque.append((n, e['i'], e['libelle']))
                    continue
            ajouter(n, e, *t)
    if manque:
        print('MANQUE', sous_cle, manque)


def ajouter(n, e, decision, cible=None, au=False, raison=''):
    d = {'page': n, 'index': e['i'], 'libelle': e['libelle'], 'decision': decision, 'raison': raison or 'voir le rapport'}
    if decision == 'page':
        d['cible'] = cible
        if au:
            d['au_plus_proche'] = True
    elif decision == 'hors':
        d['cible_hors'] = cible
    elif decision == 'a_dessiner':
        d['ecran'] = cible
    elements.append(d)


def el(page, index, decision, cible=None, au=False, raison=''):
    e = [x for x in PAGES[page]['elements'] if x['i'] == index][0]
    ajouter(page, e, decision, cible, au, raison)


PDF = '12:F12.9-facture-pdf'
LISTE_FACTURES = '06:E6.2-factures-nature-et-recherche'
LISTE_AVOIRS = '06:E6.4-avoirs-nature'
LISTE_CLIENTS = '04:E4.1-clients-exporter-importer-et-statut'
LISTE_ACHATS = '05:E5.4-liste-achats'
LISTE_PRODUITS = '05:E5.1-liste-produits'
CONNEXION = '2b:C1-connexion-v2'
LISTE_DEVIS = 'E7.1-devis-colonne-envoi'
FORM_DEVIS = 'E7.3-creer-devis-particulier-execution-et-validite'
FICHE_ENVOYE = 'E7.2-fiche-devis-envoye-envois'
FICHE_BROUILLON = 'E7.2-fiche-devis-brouillon'
FICHE_FACTURE_ENVOIS = 'E7.6-fiche-facture-envois'
EMAIL_FACTURE = 'E7.6-facture-envoyer-par-e-mail-premier-envoi'
EMAIL_AVOIR = 'E7.7-avoir-envoyer-par-e-mail'
EMAIL_DEVIS = 'E7.2-devis-envoyer-par-e-mail-apercu-et-copie'

# ───────────────────────── pages publiques du lien d'un devis (N7.1) ─────────────────────────
regle('contenu|mentions légales|', 'hors', 'pied de page public : les mentions légales, partie 2b', hors='2b:N9-mentions-legales')
regle('contenu|politique de confidentialité|', 'hors', 'pied de page public : la politique de confidentialité, partie 2b', hors='2b:N10-politique-de-confidentialite')
regle('contenu|conditions générales d’utilisation|', 'hors', 'pied de page public : les conditions générales, partie 2b', hors='2b:N11-conditions-generales')
regle('contenu|aide|', 'hors', 'pied de page public : « Aide et contact », partie 2b', hors='2b:N13-aide-et-contact')

for p in ('N7.1-lien-devis-professionnel', 'N7.1-retractation-pas-de-droit'):
    regle('contenu|vérifier ma réponse|', 'page', 'devis d\'un autre client que celui du récapitulatif dessiné (DEV-MTR-2027-000079, Camille Roux) : même écran, autres données',
          cible='N7.1-lien-devis-recapitulatif', pages=p, au=True)
    regle('contenu|refuser le devis|', 'page', 'refus d\'un autre devis que celui de l\'écran « refus enregistré » : même écran, autres données',
          cible='N7.1-lien-devis-refuse', pages=p, au=True)
regle('contenu|vérifier ma réponse|', 'page', 'la réponse de Camille Roux (nom + « Bon pour accord ») mène au récapitulatif du devis DEV-MTR-2027-000079 (même devis)',
      cible='N7.1-lien-devis-recapitulatif')
regle('contenu|refuser le devis|', 'page', 'le refus du client : la page « Votre refus est enregistré » du même devis', cible='N7.1-lien-devis-refuse')
regle('contenu|modifier ma réponse|', 'page', 'retour au formulaire de réponse du même devis (premier temps)', cible='N7.1-lien-devis-particulier')
regle('contenu|accepter le devis avec obligation de paiement|', 'page', 'l\'acceptation enregistrée : la page « Devis accepté » du même devis (ACC-MTR-2027-000005)', cible='N7.1-lien-devis-accepte')
regle('contenu|télécharger le devis signé (pdf)|', 'hors', 'PDF d\'un document de vente : le seul aperçu dessiné est celui d\'une facture, partie 12 (le devis signé se télécharge en fichier)', hors=PDF)
regle('contenu|télécharger le devis (pdf)|', 'hors', 'PDF d\'un document de vente : le seul aperçu dessiné est celui d\'une facture, partie 12 (le devis se télécharge en fichier)', hors=PDF)
regle('contenu|renoncer au contrat ici|', 'page', 'le formulaire de rétractation en ligne du même devis (C3)', cible='N7.1-retractation-formulaire')
regle('contenu|confirmer la rétractation|', 'page', 'la rétractation enregistrée : la page « Rétractation reçue » du même devis', cible='N7.1-retractation-recue')
regle('contenu|revenir au devis|', 'page', 'retour à la page du devis accepté, avec « Renoncer au contrat ici » (page d\'où l\'on vient)', cible='N7.1-retractation-en-ligne', au=True)

# ───────────────────────── e-mails (N7.3) et envois (N7.2) ─────────────────────────
regle('fenetre|lire le devis et répondre|', 'page', 'le bouton de l\'e-mail ouvre la page du lien du devis ; ici le client est un professionnel (SAS Nettoyage Pro Est)',
      cible='N7.1-lien-devis-professionnel')
regle('contenu|aperçu|', 'page', 'aperçu de l\'e-mail de relance après un chèque rejeté', cible='N7.3-modele-relance-cheque-rejete', pages='E7.5-relances-apres-cheque-impaye')
regle('contenu|aperçu|', 'page', 'aperçu de l\'e-mail de relance d\'un palier (le premier palier, relance à un particulier)', cible='N7.3-modele-relance-particulier', pages='E7.5-relances-texte-des-paliers')
regle('contenu|aperçu|', 'page', 'aperçu de l\'e-mail de relance : la fenêtre « relance à un particulier »', cible='N7.3-modele-relance-particulier', au=True)
regle('contenu|retirer le palier|prx', 'affichage', 'retire une ligne de palier du formulaire (rien n\'est enregistré avant « Enregistrer »)')
regle('contenu|ajouter|pradd', 'affichage', 'ajoute une ligne de palier au formulaire (rien n\'est enregistré avant « Enregistrer »)')
regle('contenu|voir les relances parties|', 'page', 'la liste des envois, filtre « Relances » : la page « Envois »', cible='N7.2-envois', au=True)
for n, p in PAGES.items():
    for e in p['elements']:
        if e['decision']['etat'] == 'a_decider' and e['cle'] == 'contenu|enregistrer|':
            c = {'N7.3-modele-relance-cheque-rejete': 'E7.5-relances-apres-cheque-impaye', 'N7.3-modele-relance-particulier': 'E7.5-relances-texte-des-paliers'}.get(n, n)
            ajouter(n, e, 'page', c, False, 'enregistre le formulaire et reste sur la même page' if c == n else 'enregistre les relances : la page « Relances » sous la fenêtre d\'aperçu')

# envois : lignes
ENVOIS_RANGEES = {
    # (index) -> décision, selon la ligne ; valable pour les pages dont le fond est la liste N7.2-envois
    32: ('page', 'N7.3-modele-rappel-d-un-devis', True, 'rappel de DEV-MTR-2027-000072 : l\'aperçu de l\'e-mail de rappel (dessiné pour DEV-…074)'),
    33: ('page', 'N7.3-modele-confirmation-d-acceptation', False, 'confirmation d\'acceptation de DEV-MTR-2027-000079 : l\'aperçu de cet e-mail'),
    34: ('page', 'N7.2-envois', True, '« Renvoyer » un envoi refusé : la liste des envois (avec le nouvel envoi), même écran'),
    35: ('hors', PDF, False, 'PDF de la facture jointe à la relance : aperçu du PDF d\'une facture, partie 12'),
    36: ('page', 'N7.2-envois', True, '« Renvoyer » un envoi en échec : la liste des envois (avec le nouvel envoi), même écran'),
    37: ('a_dessiner', 'Aperçu du PDF d\'un avoir', False, 'aucune page ne montre le PDF d\'un avoir : le code le sait par les mentions d\'un avoir (documents-de-vente.md)'),
    38: ('hors', PDF, False, 'PDF de la facture FAC-MTR-2027-000408 : aperçu du PDF d\'une facture, partie 12'),
    39: ('page', 'N7.3-modele-envoi-d-un-devis', True, 'envoi de DEV-MTR-2027-000079 : l\'aperçu de l\'e-mail d\'envoi d\'un devis (dessiné pour DEV-…074)'),
}
tab = {}
for n in ('N7.2-envois', 'N7.2-envois-lecture-seule', 'N7.3-modele-confirmation-d-acceptation', 'N7.3-modele-envoi-d-un-avoir'):
    tab[n] = ENVOIS_RANGEES
tab['N7.2-envois-en-echec'] = {
    32: ENVOIS_RANGEES[34], 33: ENVOIS_RANGEES[35], 34: ENVOIS_RANGEES[36], 35: ENVOIS_RANGEES[37]}
tab['N7.2-envois-plafond-atteint'] = {
    32: ('hors', PDF, False, 'PDF de la facture FAC-MTR-2027-000416 : aperçu du PDF d\'une facture, partie 12'),
    33: ENVOIS_RANGEES[32], 34: ENVOIS_RANGEES[33]}
# pages de fiche : « Voir le message envoyé »
tab['E7.2-fiche-devis-envoye-envois'] = {
    41: ('page', 'N7.3-modele-rappel-d-un-devis', False, 'rappel du 27/11/2027 du devis DEV-MTR-2027-000074 : l\'aperçu de l\'e-mail de rappel'),
    42: ('page', 'N7.3-modele-envoi-d-un-devis', False, 'envoi du 23/11/2027 du devis DEV-MTR-2027-000074 : l\'aperçu de l\'e-mail d\'envoi')}
for n, (a, b) in {'E7.2-fiche-devis-accepte-retractation': (37, 38), 'E7.2-devis-noter-une-retractation': (36, 37),
                  'E7.2-fiche-devis-retracte': (34, 35), 'E7.2-devis-retractation-en-ligne-recue': (34, 35)}.items():
    tab[n] = {a: ('page', 'N7.3-modele-confirmation-d-acceptation', False, 'confirmation d\'acceptation de Camille Roux (DEV-…079) : l\'aperçu de cet e-mail'),
              b: ('page', 'N7.3-modele-envoi-d-un-devis', True, 'envoi du 29/11/2027 à Camille Roux : l\'aperçu de l\'e-mail d\'envoi d\'un devis (dessiné pour DEV-…074)')}
tab['E7.2-fiche-devis-accepte-envois'] = {
    37: ('page', 'N7.3-modele-confirmation-d-acceptation', True, 'confirmation d\'acceptation du devis d\'Éco-organisme : même e-mail, autres données (aperçu dessiné pour DEV-…079)'),
    38: ('page', 'N7.3-modele-envoi-d-un-devis', True, 'envoi du devis d\'Éco-organisme : même e-mail, autres données')}
tab[FICHE_FACTURE_ENVOIS] = {
    40: ('page', 'N7.3-modele-envoi-d-une-facture', True, 'e-mail du reçu de paiement : le seul aperçu d\'e-mail de facture dessiné est celui du premier envoi'),
    41: ('page', 'N7.3-modele-envoi-d-une-facture', False, 'premier envoi de la facture : l\'aperçu de cet e-mail')}
tab['E7.7-fiche-avoir-envois'] = {35: ('page', 'N7.3-modele-envoi-d-un-avoir', False, 'envoi de l\'avoir : l\'aperçu de cet e-mail')}
par_page('voir le message envoyé', tab)
par_page('voir le pdf envoyé', tab)
par_page('contenu|renvoyer|', tab)

# ───────────────────────── PDF et pieds communs de fiches ─────────────────────────
regle('contenu|télécharger le pdf|pdf', 'hors', 'PDF d\'un document de vente : le seul aperçu dessiné est celui d\'une facture, partie 12 (le devis se télécharge en fichier)', hors=PDF)
regle('contenu|télécharger le pdf|', 'hors', 'PDF d\'un document de vente : le seul aperçu dessiné est celui d\'une facture, partie 12 (le fichier du ticket, de l\'avoir ou de la facture)', hors=PDF)
regle('contenu|factures|', 'hors', 'la liste des factures de l\'établissement : écran de la partie 6 (même compte)', hors=LISTE_FACTURES)
regle('contenu|factures|go', 'hors', 'la liste des factures de l\'établissement : écran de la partie 6 (même compte)', hors=LISTE_FACTURES)
regle('contenu|avoirs|', 'hors', 'la liste des avoirs de l\'établissement : écran de la partie 6 (même compte)', hors=LISTE_AVOIRS)
regle('contenu|avoir|', 'hors', 'création d\'un avoir sur un ticket à bordereau de détaxe : « Nouvel avoir », partie 6', hors='06:E6.10-avoir-detaxe', pages='N7.6-*')
regle('contenu|avoir|', 'hors', 'création d\'un avoir depuis la fiche d\'une facture : « Nouvel avoir », partie 6', hors='06:E6.10-avoir-motif-en-liste')
regle('contenu|avoir|go', 'hors', 'création d\'un avoir depuis la fiche d\'une facture : « Nouvel avoir », partie 6', hors='06:E6.10-avoir-motif-en-liste')
for pg in ('E7.2-fiche-devis-retracte', 'E7.2-devis-retractation-en-ligne-recue'):
    regle('contenu|devis|', 'page', 'la liste des devis avec le devis rétracté de Camille Roux (DEV-…079, état « Rétracté ») : même compte, même devis', cible='E7.1-devis-etat-retracte', pages=pg)
regle('contenu|devis|', 'page', 'la liste des devis de l\'établissement (même compte)', cible=LISTE_DEVIS)
regle('contenu|devis|go', 'page', 'la liste des devis de l\'établissement (même compte)', cible=LISTE_DEVIS)
regle('contenu|contre-passer|pacp', 'hors', 'contre-passer un paiement en ligne : la fiche dessinée en partie 23', hors='23:N23.13-contre-passer-un-paiement-en-ligne')
regle('contenu|imprimer un bon de livraison|', 'affichage', 'imprime par le navigateur, sans appel au serveur (documents-de-vente.md : bon de livraison)')
regle('contenu|déconnexion|umout', 'hors', 'déconnexion : l\'écran de connexion, partie 2b', hors=CONNEXION)
regle('contenu|voir les chiffres|grvoir', 'affichage', '« Voir les chiffres » ouvre ou ferme le tableau des chiffres d\'un graphique : geste d\'affichage (ecrans.md)')
regle('contenu|annuler la nomination|m1nomannuler', 'a_dessiner', 'aucune page ne montre ce résultat (même décision qu\'en parties 9, 11, 12, 23 et 24) : manque pour la maquette seulement (règle de comptes-et-equipe.md)',
      ecran='Annulation de la nomination d’un administrateur')
regle('contenu|garder|m1nomgarder', 'a_dessiner', 'aucune page ne montre ce résultat (même décision qu\'en parties 9, 11, 12, 23 et 24) : manque pour la maquette seulement',
      ecran='Nomination d’un administrateur gardée')
regle('contenu|créer ma démonstration|demcree', 'a_dessiner', 'aucune page ne montre la démonstration créée (partie 26 : seulement la carte retirée) : manque pour la maquette seulement',
      ecran='Démonstration créée depuis la carte « Ma démonstration »')
regle('contenu|indiquer ou voir le crédit de tva|chcredgo', 'hors', 'crédit de TVA : l\'écran des charges et de la TVA du mois, partie 10', hors='10:E10.1-charges-entete-et-tva-du-mois')
regle('contenu|modifier|chcredgo', 'hors', 'crédit de TVA : l\'écran des charges et de la TVA du mois, partie 10', hors='10:E10.1-charges-entete-et-tva-du-mois')
regle('contenu|modifier|crmod', 'hors', 'crédit de TVA : l\'écran des charges et de la TVA du mois, partie 10', hors='10:E10.1-charges-entete-et-tva-du-mois')
regle('contenu|indiquer|', 'page', 'indiquer le médiateur : l\'identité de la société, rubrique « Médiateur de la consommation » (même compte)', cible='E7.9-identite-de-la-societe-mediateur')
regle('contenu|télécharger (csv)|', 'a_dessiner', 'fichier téléchargé : aucun écran n\'en montre le contenu ; le code le sait (ventes dans l\'Union, tva-exigible-et-regimes.md)',
      ecran='Fichier CSV de la liste « Ventes dans l’Union »')
regle('contenu|télécharger (xlsx)|', 'a_dessiner', 'fichier téléchargé : aucun écran n\'en montre le contenu ; le code le sait (ventes dans l\'Union)',
      ecran='Fichier tableur de la liste « Ventes dans l’Union »')
regle('contenu|cocher la case|', 'page', 'la case « Seuil dépassé hors de PILIQI » cochée : l\'écran « seuil dépassé » (même compte)', cible='N7.8-ventes-a-distance-seuil-depasse')
regle('contenu|ventes dans l’union|', 'page', 'le lien « Ventes dans l’Union » de la page TVA : la liste du mois', cible='N7.9-ventes-dans-l-union')
regle('contenu|ventes à distance dans l’union|', 'page', 'le lien « Ventes à distance dans l’Union » de la page TVA : le seuil de 10 000 €', cible='N7.8-ventes-a-distance')
regle('contenu|déposer un logo|', 'affichage', 'choisit un fichier de logo dans le navigateur ; rien n\'est envoyé avant « Enregistrer »')

# ───────────────────────── facture : fiche, preuves, régularisation ─────────────────────────
# « Envoyer par e-mail »
FACT = ['N7.4-*', 'N7.6-*', 'N7.7-*', 'F7.7-*', 'E7.6-*']
for pg in ('N7.4-*', 'N7.7-*', 'F7.7-*', 'N7.3-modele-envoi-d-une-facture', 'E7.6-fiche-facture-devis-signe-hors-etablissement', 'E7.6-facture-encaisser-*'):
    regle('contenu|envoyer par e-mail|', 'page', 'la fenêtre « Envoyer par e-mail » d\'une facture (premier envoi à un client) ; autre facture que celle dessinée',
          cible=EMAIL_FACTURE, pages=pg, au=True)
    regle('contenu|envoyer par e-mail|fenv', 'page', 'la fenêtre « Envoyer par e-mail » d\'une facture (premier envoi à un client) ; autre facture que celle dessinée',
          cible=EMAIL_FACTURE, pages=pg, au=True)
for pg in ('E7.6-fiche-facture-envois', 'E7.6-facture-envoyer-par-e-mail-premier-envoi'):
    regle('contenu|envoyer par e-mail|fenv', 'page', 'la fenêtre « Envoyer par e-mail » de cette facture', cible=EMAIL_FACTURE, pages=pg)
regle('contenu|envoyer par e-mail|fenv', 'page', 'la fenêtre « Envoyer par e-mail » d\'une facture dont le client préfère le papier', cible='E7.6-facture-envoyer-prefere-le-papier', pages='E7.6-facture-envoyer-prefere-le-papier')
for pg in ('E7.7-*', 'F7.6-*'):
    regle('contenu|envoyer par e-mail|', 'page', 'la fenêtre « Envoyer par e-mail » d\'un avoir', cible=EMAIL_AVOIR, pages=pg)
regle('contenu|envoyer par e-mail|', 'page', 'la fenêtre « Envoyer par e-mail » d\'une facture', cible=EMAIL_FACTURE, au=True)

# Encaisser
regle('contenu|encaisser|fenc', 'page', 'la fenêtre « Encaisser » : refusée pendant sept jours pour une facture née d\'un devis signé hors de l\'établissement',
      cible='E7.6-facture-encaisser-refuse-sept-jours', pages='E7.6-facture-encaisser-intervention-urgente', au=True)
regle('contenu|encaisser|fenc', 'page', 'la fenêtre « Encaisser » de cette facture (devis signé hors de l\'établissement) : refus pendant sept jours',
      cible='E7.6-facture-encaisser-refuse-sept-jours', pages=['E7.6-fiche-facture-devis-signe-hors-etablissement', 'E7.6-facture-encaisser-refuse-sept-jours'])
regle('contenu|encaisser|fenc', 'page', 'la fenêtre « Encaisser » ; la facture dessinée est celle d\'un devis signé hors de l\'établissement : autres données',
      cible='E7.6-facture-encaisser-refuse-sept-jours', au=True)
el('E7.6-facture-encaisser-refuse-sept-jours', 39, 'page', 'E7.6-facture-encaisser-refuse-sept-jours', False, 'l\'encaissement est refusé : le refus reste affiché dans la fenêtre')
el('E7.6-facture-encaisser-intervention-urgente', 39, 'page', FICHE_FACTURE_ENVOIS, True, 'encaissement permis (intervention urgente) : la facture payée avec son reçu de paiement dans « Envois » (autre facture)')

# Preuves
for n, p in PAGES.items():
    if not n.startswith('N7.4-'):
        continue
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider':
            continue
        if e['cle'] == 'contenu|noter une preuve|':
            export = n in ('N7.4-preuves-export-a-fournir', 'N7.4-preuves-export-en-retard', 'N7.4-preuves-export-prouve',
                           'N7.4-preuves-saint-martin', 'N7.4-noter-une-preuve-export')
            cible = 'N7.4-noter-une-preuve-export' if export else 'N7.4-noter-une-preuve'
            ajouter(n, e, 'page', cible, False, 'la fenêtre « Noter une preuve » (' + ('liste de l\'export' if export else 'livraison intracommunautaire') + ')')
        elif e['cle'] == 'contenu|annuler|':
            cible = 'N7.4-annuler-la-preuve' if n != 'N7.4-annuler-la-preuve-sans-motif' else 'N7.4-annuler-la-preuve-sans-motif'
            ajouter(n, e, 'page', cible, False, '« Annuler » une preuve notée : la fenêtre « Annuler la preuve »')
        elif e['cle'].startswith('contenu|télécharger le modèle de déclaration'):
            ajouter(n, e, 'page', 'N7.4-modele-de-declaration-de-l-acquereur', False, 'le modèle de déclaration de l\'acquéreur (français et anglais)')
for n, cible, au, why in (
        ('N7.4-noter-une-preuve', 'N7.4-preuves-intracommunautaire-prouvee', False, 'la preuve notée : la fiche de la livraison intracommunautaire prouvée'),
        ('N7.4-noter-une-preuve-deja-notee', 'N7.4-noter-une-preuve-deja-notee', False, 'la preuve est déjà notée : le refus reste affiché dans la fenêtre'),
        ('N7.4-noter-une-preuve-date-future', 'N7.4-noter-une-preuve-date-future', False, 'la date est après aujourd\'hui : le refus reste affiché dans la fenêtre'),
        ('N7.4-noter-une-preuve-export', 'N7.4-preuves-export-prouve', False, 'la preuve de sortie notée : la fiche de l\'export prouvé')):
    for e in PAGES[n]['elements']:
        if e['cle'] == 'fenetre|noter|' and e['decision']['etat'] == 'a_decider':
            ajouter(n, e, 'page', cible, au, why)
for n, cible, why in (
        ('N7.4-annuler-la-preuve', 'N7.4-preuves-preuve-annulee', 'la preuve annulée (barrée, avec le motif) : la fiche « preuve annulée »'),
        ('N7.4-annuler-la-preuve-sans-motif', 'N7.4-annuler-la-preuve-sans-motif', 'le motif manque : le refus reste affiché dans la fenêtre')):
    for e in PAGES[n]['elements']:
        if e['cle'] == 'fenetre|annuler la preuve|' and e['decision']['etat'] == 'a_decider':
            ajouter(n, e, 'page', cible, False, why)
for e in PAGES['N7.4-modele-de-declaration-de-l-acquereur']['elements']:
    if e['cle'] == 'fenetre|télécharger (pdf)|':
        ajouter('N7.4-modele-de-declaration-de-l-acquereur', e, 'affichage', None, False, 'télécharge le PDF que la fenêtre montre déjà : un fichier, aucun autre écran')

# Régularisation
for n in ('N7.7-regulariser-la-vente', 'N7.7-regulariser-la-vente-tva-en-plus', 'N7.7-regulariser-la-vente-preuve-notee'):
    for e in PAGES[n]['elements']:
        if e['decision']['etat'] != 'a_decider':
            continue
        if e['cle'] == 'contenu|noter une preuve|':
            ajouter(n, e, 'page', 'N7.4-noter-une-preuve-export', True, 'la fenêtre « Noter une preuve » d\'un export (liste de l\'export)')
        elif e['cle'] == 'contenu|régulariser la vente|':
            ajouter(n, e, 'page', 'N7.7-regulariser-la-vente', False, 'la fenêtre « Régulariser la vente » (avoir sans retour en stock et facture à la TVA française)')
        elif e['cle'] == 'fenetre|émettre l’avoir et la facture|':
            ajouter(n, e, 'page', 'N7.7-vente-deja-regularisee', False, 'l\'avoir AV-MTR-2027-000037 et la facture FAC-MTR-2027-000407 émis : la fiche « vente déjà régularisée »')

# Détaxe
DET = {
    'N7.6-detaxe-aucun-bordereau': {'contenu|noter le bordereau|': ('N7.6-detaxe-noter-le-bordereau', False, 'la fenêtre « Noter le bordereau »')},
    'N7.6-detaxe-noter-le-bordereau': {'contenu|noter le bordereau|': ('N7.6-detaxe-noter-le-bordereau', False, 'la fenêtre « Noter le bordereau » (déjà ouverte)'),
                                       'fenetre|noter|': ('N7.6-detaxe-bordereau-note', False, 'le bordereau noté : la fiche « en attente du visa »')},
    'N7.6-detaxe-bordereau-deja-note': {'contenu|noter le bordereau|': ('N7.6-detaxe-bordereau-deja-note', False, 'la fenêtre « Noter le bordereau », numéro déjà noté'),
                                        'fenetre|noter|': ('N7.6-detaxe-bordereau-deja-note', False, 'numéro déjà noté : le refus reste affiché dans la fenêtre')},
    'N7.6-detaxe-bordereau-sous-le-seuil': {'contenu|noter le bordereau|': ('N7.6-detaxe-bordereau-sous-le-seuil', False, 'la fenêtre « Noter le bordereau » (total de 100 € TTC ou moins)'),
                                            'fenetre|noter|': ('N7.6-detaxe-bordereau-note', True, 'avertissement du seuil lu : le bordereau est noté (fiche « en attente du visa »)')},
    'N7.6-detaxe-bordereau-note': {'contenu|noter le visa|': ('N7.6-detaxe-noter-le-visa', False, 'la fenêtre « Noter le visa »')},
    'N7.6-detaxe-noter-le-visa': {'contenu|noter le visa|': ('N7.6-detaxe-noter-le-visa', False, 'la fenêtre « Noter le visa » (déjà ouverte)'),
                                  'fenetre|noter le visa|': ('N7.6-detaxe-visa-note', False, 'le visa noté : la fiche « visa noté »')},
    'N7.6-detaxe-sans-visa-dans-le-delai': {'contenu|noter le visa|': ('N7.6-detaxe-visa-hors-delai', False, 'la fenêtre « Noter le visa » hors du délai')},
    'N7.6-detaxe-visa-hors-delai': {'contenu|noter le visa|': ('N7.6-detaxe-visa-hors-delai', False, 'la fenêtre « Noter le visa » hors du délai (déjà ouverte)'),
                                    'fenetre|noter le visa|': ('N7.6-detaxe-visa-hors-delai', False, 'le visa hors du délai est refusé : le refus reste affiché dans la fenêtre')},
    'N7.6-detaxe-visa-note': {'contenu|rembourser la détaxe|': ('N7.6-detaxe-rembourser-la-detaxe', False, 'la fenêtre « Rembourser la détaxe »'),
                              'contenu|noter l’annulation|': ('N7.6-detaxe-noter-l-annulation', False, 'la fenêtre « Noter l\'annulation du bordereau »')},
    'N7.6-detaxe-rembourser-la-detaxe': {'contenu|rembourser la détaxe|': ('N7.6-detaxe-rembourser-la-detaxe', False, 'la fenêtre « Rembourser la détaxe » (déjà ouverte)'),
                                         'contenu|noter l’annulation|': ('N7.6-detaxe-noter-l-annulation', False, 'la fenêtre « Noter l\'annulation du bordereau »'),
                                         'fenetre|rembourser|': ('N7.6-detaxe-visa-note', False, 'la détaxe remboursée : le ticket revient sur la fiche « visa noté » (même ticket)')},
    'N7.6-detaxe-noter-l-annulation': {'contenu|noter l’annulation|': ('N7.6-detaxe-noter-l-annulation', False, 'la fenêtre « Noter l\'annulation du bordereau » (déjà ouverte)')},
    'N7.6-detaxe-avoir-emis': {'contenu|noter l’annulation|': ('N7.6-detaxe-noter-l-annulation', True, 'la fenêtre « Noter l\'annulation du bordereau » (dessinée pour le ticket au visa noté)')},
}
for n, m in DET.items():
    for e in PAGES[n]['elements']:
        if e['decision']['etat'] == 'a_decider' and e['cle'] in m:
            c, au, why = m[e['cle']]
            ajouter(n, e, 'page', c, au, why)
for e in PAGES['N7.6-detaxe-noter-l-annulation']['elements']:
    if e['cle'] == 'fenetre|noter l’annulation|':
        ajouter('N7.6-detaxe-noter-l-annulation', e, 'a_dessiner', 'Fiche d’un ticket · annulation du bordereau notée', False,
                'aucune page ne montre le ticket après l\'annulation du bordereau : manque pour la maquette seulement (règle de documents-de-vente.md, détaxe)')

# ───────────────────────── devis : fiches et fenêtres ─────────────────────────
regle('contenu|dupliquer|', 'page', 'duplique le brouillon : le nouveau brouillon (même écran, autres données)', cible=FICHE_BROUILLON)
regle('contenu|modifier|', 'page', 'modifier un brouillon : le formulaire « Créer Devis » prérempli (même écran, autres données)', cible=FORM_DEVIS, au=True)
regle('contenu|émettre|', 'page', 'la fenêtre « Émettre le devis » (confirmation)', cible='E7.3-devis-mediateur-manquant', au=True, pages=FICHE_BROUILLON)
regle('contenu|émettre|', 'page', 'la fenêtre « Émettre le devis » (déjà ouverte)', cible='E7.3-devis-mediateur-manquant', pages='E7.3-devis-mediateur-manquant')
regle('contenu|nouvelle version|', 'page', 'la fenêtre « Nouvelle version » d\'un devis envoyé : confirmation', cible='E7.2-devis-modifier-confirmation')
regle('contenu|rappeler au client|', 'page', 'la fenêtre « Rappeler au client »', cible='E7.2-devis-rappeler-au-client')
regle('contenu|renvoyer par e-mail|dvenv', 'page', 'la fenêtre « Envoyer par e-mail » du devis (objet, aperçu, copie)', cible=EMAIL_DEVIS, au=True)
regle('contenu|renvoyer par e-mail|', 'page', 'la fenêtre « Envoyer par e-mail » du devis (objet, aperçu, copie)', cible=EMAIL_DEVIS, au=True)
regle('contenu|envoyer|dvenv', 'page', 'la fenêtre « Envoyer par e-mail » du devis (objet, aperçu, copie)', cible=EMAIL_DEVIS)
regle('contenu|accepter|dvacc', 'page', 'la fenêtre « Noter l\'acceptation » (le devis envoyé s\'accepte à la main)', cible='F7.4-devis-noter-l-acceptation')
regle('contenu|noter l’acceptation|dvacc', 'page', 'la fenêtre « Noter l\'acceptation »', cible='F7.4-devis-noter-l-acceptation')
regle('contenu|refuser|dvref', 'page', 'la fenêtre « Noter le refus »', cible='E7.2-devis-noter-le-refus')
regle('contenu|noter le refus|dvref', 'page', 'la fenêtre « Noter le refus »', cible='E7.2-devis-noter-le-refus')
regle('contenu|retirer le lien de réponse|dvlien', 'page', 'la fenêtre « Retirer le lien de réponse » : confirmation et motif', cible='E7.2-devis-retirer-le-lien-confirmation')
regle('contenu|noter le refus|', 'page', 'la fenêtre « Noter le refus » (une autre variante de la fenêtre « Noter l\'acceptation » est ouverte ici)', cible='E7.2-devis-noter-le-refus', au=True)
regle('contenu|renvoyer par e-mail|', 'page', 'la fenêtre « Envoyer par e-mail » du devis', cible=EMAIL_DEVIS, au=True)
for n in ('F7.4-devis-noter-l-acceptation-hors-etablissement', 'F7.4-devis-noter-l-acceptation-validite-passee', 'F7.4-devis-noter-l-acceptation-plus-de-1500'):
    regle('contenu|noter l’acceptation|', 'page', 'la fenêtre « Noter l\'acceptation » (cette variante, déjà ouverte)', cible=n, pages=n)
regle('contenu|noter une rétractation|', 'page', 'la fenêtre « Noter une rétractation »', cible='E7.2-devis-noter-une-retractation')
regle('contenu|transformer en facture|', 'page', 'la facture tirée du devis : la fiche d\'une facture née d\'un devis (autres données)', cible='E7.6-fiche-facture-devis-signe-hors-etablissement', au=True)
regle('contenu|transformer en facture|dvconv', 'page', 'la facture tirée du devis accepté : la fiche d\'une facture née d\'un devis (autres données)', cible='E7.6-fiche-facture-devis-signe-hors-etablissement', au=True)

# fenêtres de devis, validation
FEN = {
    'fenetre|rappeler|': ('page', FICHE_ENVOYE, False, 'le rappel envoyé : la fiche du devis avec la section « Envois »'),
    'fenetre|confirmer|': ('page', FICHE_ENVOYE, True, 'le lien retiré : la fiche du devis (dessinée avec le lien actif)'),
    'fenetre|nouvelle version|': ('page', 'E7.1-devis-nouvelle-version-remplace', False, 'la nouvelle version créée : la liste des devis avec l\'ancien devis « Remplacé » (état dessiné C1)'),
    'fenetre|noter la rétractation|': ('page', 'E7.2-fiche-devis-retracte', False, 'la rétractation notée : la fiche du devis rétracté'),
    'fenetre|noter le refus|': ('a_dessiner', 'Fiche d’un devis refusé', False, 'aucune page ne montre la fiche d\'un devis refusé : manque pour la maquette seulement (devis.md)'),
}
for n, p in PAGES.items():
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider' or e['cle'] not in FEN:
            continue
        ajouter(n, e, *FEN[e['cle']])
for n, cible, au, why in (
        ('F7.4-devis-noter-l-acceptation', 'E7.2-fiche-devis-accepte-envois', True, 'l\'acceptation notée : la fiche d\'un devis accepté (autres données)'),
        ('F7.4-devis-noter-l-acceptation-plus-de-1500', 'E7.2-fiche-devis-accepte-envois', True, 'avertissement lu, l\'acceptation est notée : la fiche d\'un devis accepté (autres données)'),
        ('F7.4-devis-noter-l-acceptation-hors-etablissement', 'E7.2-fiche-devis-accepte-retractation', True, 'devis signé hors de l\'établissement noté accepté : la fiche du devis accepté avec son délai de rétractation (autres données)'),
        ('F7.4-devis-noter-l-acceptation-validite-passee', 'F7.4-devis-noter-l-acceptation-validite-passee', False, 'validité passée : le refus reste affiché dans la fenêtre')):
    for e in PAGES[n]['elements']:
        if e['cle'] == 'fenetre|noter l’acceptation|' and e['decision']['etat'] == 'a_decider':
            ajouter(n, e, 'page', cible, au, why)
for e in PAGES['E7.3-devis-mediateur-manquant']['elements']:
    if e['cle'] == 'fenetre|émettre|':
        ajouter('E7.3-devis-mediateur-manquant', e, 'page', FICHE_ENVOYE, True, 'le devis émis : sa fiche de devis envoyé (même écran, autres données ; l\'état « émis, à envoyer » n\'est pas dessiné)')
# « Envoyer » / « Aperçu » des fenêtres d'e-mail
for n, p in PAGES.items():
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider':
            continue
        if e['cle'] == 'fenetre|envoyer|':
            c = {'E7.2': FICHE_ENVOYE, 'E7.6': FICHE_FACTURE_ENVOIS, 'E7.7': 'E7.7-fiche-avoir-envois'}[n[:4]]
            ajouter(n, e, 'page', c, n not in ('E7.2-devis-envoyer-par-e-mail-apercu-et-copie',), 'l\'e-mail envoyé : la fiche du document avec sa section « Envois »')
        elif e['cle'] == 'fenetre|aperçu|':
            c = {'E7.2': 'N7.3-modele-envoi-d-un-devis', 'E7.6': 'N7.3-modele-envoi-d-une-facture', 'E7.7': 'N7.3-modele-envoi-d-un-avoir'}[n[:4]]
            ajouter(n, e, 'page', c, False, 'l\'aperçu de l\'e-mail')

# ───────────────────────── fermer / annuler des fenêtres ─────────────────────────
BASE = {
    'N7.3-modele-envoi-d-un-devis': FICHE_ENVOYE, 'N7.3-modele-rappel-d-un-devis': FICHE_ENVOYE,
    'N7.3-modele-envoi-d-une-facture': FICHE_FACTURE_ENVOIS,
    'N7.3-modele-relance-cheque-rejete': 'E7.5-relances-apres-cheque-impaye', 'N7.3-modele-relance-particulier': 'E7.5-relances-texte-des-paliers',
    'N7.4-noter-une-preuve-export': 'N7.4-preuves-export-a-fournir',
    'N7.6-detaxe-noter-le-bordereau': 'N7.6-detaxe-aucun-bordereau', 'N7.6-detaxe-bordereau-deja-note': 'N7.6-detaxe-aucun-bordereau',
    'N7.6-detaxe-bordereau-sous-le-seuil': 'N7.6-detaxe-aucun-bordereau', 'N7.6-detaxe-visa-hors-delai': 'N7.6-detaxe-sans-visa-dans-le-delai',
    'N7.6-detaxe-noter-l-annulation': 'N7.6-detaxe-visa-note',
    'N7.7-regulariser-la-vente': 'N7.4-preuves-export-en-retard', 'N7.7-regulariser-la-vente-tva-en-plus': 'N7.4-preuves-export-en-retard',
    'N7.7-regulariser-la-vente-preuve-notee': 'N7.4-preuves-export-en-retard',
    'E7.2-devis-rappeler-au-client': FICHE_ENVOYE, 'E7.2-devis-retirer-le-lien-confirmation': FICHE_ENVOYE,
    'E7.2-devis-modifier-confirmation': FICHE_ENVOYE, 'E7.2-devis-noter-le-refus': FICHE_ENVOYE,
    'E7.2-devis-envoyer-par-e-mail-apercu-et-copie': FICHE_BROUILLON, 'E7.2-devis-envoyer-par-e-mail-message-trop-long': FICHE_BROUILLON,
    'E7.2-devis-noter-une-retractation': 'E7.2-fiche-devis-accepte-retractation',
    'E7.3-devis-mediateur-manquant': FICHE_BROUILLON,
    'E7.6-facture-encaisser-intervention-urgente': 'E7.6-fiche-facture-devis-signe-hors-etablissement',
    'E7.6-facture-envoyer-par-e-mail-premier-envoi': FICHE_FACTURE_ENVOIS,
    'E7.6-facture-envoyer-prefere-le-papier': 'E7.6-fiche-facture-devis-signe-hors-etablissement',
    'F7.4-devis-noter-l-acceptation': FICHE_ENVOYE, 'F7.4-devis-noter-l-acceptation-hors-etablissement': FICHE_ENVOYE,
    'F7.4-devis-noter-l-acceptation-validite-passee': FICHE_ENVOYE, 'F7.4-devis-noter-l-acceptation-plus-de-1500': FICHE_ENVOYE,
}
for n, p in PAGES.items():
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider' or e['zone'] != 'fenetre':
            continue
        lib = e['libelle'].strip().lower()
        if lib in ('fermer', 'annuler'):
            if n not in BASE:
                print('MANQUE fermer', n, e['i'])
                continue
            ajouter(n, e, 'page', BASE[n], True, '« %s » de la fenêtre : la page sous la fenêtre, état le plus proche dessiné (le fond sans fenêtre n\'a pas sa page)' % e['libelle'])

# ───────────────────────── formulaires « Créer » ─────────────────────────
FORMS_DEVIS = ['E7.3-creer-devis-particulier-execution-et-validite', 'E7.3-creer-devis-particulier-execution-manquante',
               'E7.3-creer-devis-signe-hors-de-l-etablissement', 'E7.3-creer-devis-intervention-urgente',
               'E7.3-creer-devis-pas-de-droit-de-retractation', 'E7.3-creer-devis-professionnel-protege',
               'F7.1-creer-devis-natures-et-mentions', 'F7.3-creer-devis-depannage-gratuit', 'F7.3-creer-devis-depannage-payant',
               'F7.10-creer-devis-natures-par-territoire']
FORMS_FACT = {'F7.1-creer-facture-natures-et-mentions': 'F7.7-fiche-facture-nature-de-l-operation',
              'F7.2-creer-facture-pays-ou-territoire': 'F7.7-fiche-facture-nature-de-l-operation',
              'E7.8-creer-facture-livraison-enlevee-par-le-client': 'N7.4-preuves-intracommunautaire-incomplete'}
for n in FORMS_DEVIS:
    if n == 'E7.3-creer-devis-particulier-execution-manquante':
        regle('contenu|créer|', 'page', 'ni date prévue ni délai : le refus reste affiché sur le formulaire', cible=n, pages=n)
        regle('contenu|créer & ajouter un autre|pvautre', 'page', 'ni date prévue ni délai : le refus reste affiché sur le formulaire', cible=n, pages=n)
    else:
        regle('contenu|créer|', 'page', 'le devis créé : sa fiche de brouillon (autre client et autres lignes que ceux du formulaire)', cible=FICHE_BROUILLON, pages=n, au=True)
        regle('contenu|créer & ajouter un autre|pvautre', 'page', 'le devis créé puis un formulaire vierge : le formulaire « Créer Devis »',
              cible=FORM_DEVIS, pages=n, au=(n != FORM_DEVIS))
    regle('contenu|annuler|go', 'page', 'abandon du formulaire : la liste des devis', cible=LISTE_DEVIS, pages=n)
    regle('contenu|chercher un client|pvclcherche', 'affichage', 'ouvre la recherche de client du formulaire : geste d\'affichage', pages=n)
    regle('contenu|ajouter un produit|pvprod', 'affichage', 'ajoute une ligne produit au formulaire : geste d\'affichage', pages=n)
    regle('contenu|ajouter un service|pvserv', 'affichage', 'ajoute une ligne service au formulaire : geste d\'affichage', pages=n)
for n, fiche in FORMS_FACT.items():
    regle('contenu|créer|', 'page', 'la facture créée : sa fiche (autres données que le formulaire)', cible=fiche, pages=n, au=True)
    regle('contenu|créer & ajouter un autre|pvautre', 'page', 'la facture créée puis un formulaire vierge : le même formulaire', cible=n, pages=n)
    regle('contenu|annuler|go', 'hors', 'abandon du formulaire : la liste des factures, partie 6', hors=LISTE_FACTURES, pages=n)
    regle('contenu|chercher un client|pvclcherche', 'affichage', 'ouvre la recherche de client du formulaire : geste d\'affichage', pages=n)
    regle('contenu|ajouter un produit|pvprod', 'affichage', 'ajoute une ligne produit au formulaire : geste d\'affichage', pages=n)
    regle('contenu|ajouter un service|pvserv', 'affichage', 'ajoute une ligne service au formulaire : geste d\'affichage', pages=n)
regle('contenu|créer|pvclnew', 'hors', 'créer un client depuis le formulaire : écran « Créer Client », partie 4', hors='04:E4.2-creer-client-particulier')
regle('contenu|camille roux|pvclpick', 'affichage', 'le client choisi du formulaire (changer de client) : geste d\'affichage')
regle('contenu|atelier mobile bruxelles srl|pvclpick', 'affichage', 'le client choisi du formulaire (changer de client) : geste d\'affichage')
regle('contenu|hôtel du lagon sas|pvclpick', 'affichage', 'le client choisi du formulaire (changer de client) : geste d\'affichage')
regle('contenu|sas nettoyage pro est|pvclpick', 'affichage', 'le client choisi du formulaire (changer de client) : geste d\'affichage')

# fiches de client (E7.3 pro, E7.9 particulier)
regle('contenu|sas nettoyage pro est|go', 'hors', 'la fiche d\'un client professionnel : écran de la partie 4', hors='04:E4.3-fiche-client-professionnel')
regle('contenu|camille roux|go', 'hors', 'la fiche d\'un particulier : écran de la partie 4', hors='04:E4.3-fiche-client-particulier-menu')
regle('contenu|archiver|clarch', 'hors', 'client archivé : la fiche d\'un client archivé, partie 4', hors='04:E4.3-fiche-client-archivee')
regle('contenu|sauvegarder les modifications|', 'hors', 'client enregistré : sa fiche, partie 4', hors='04:E4.3-fiche-client-professionnel', pages='E7.3-fiche-client-cinq-salaries')
regle('contenu|sauvegarder les modifications|', 'hors', 'client enregistré : sa fiche, partie 4', hors='04:E4.3-fiche-client-particulier-menu')
regle('contenu|annuler|clann', 'hors', 'abandon de la modification : la fiche du client, partie 4', hors='04:E4.3-fiche-client-professionnel', pages='E7.3-fiche-client-cinq-salaries')
regle('contenu|annuler|clann', 'hors', 'abandon de la modification : la fiche du client, partie 4', hors='04:E4.3-fiche-client-particulier-menu')
regle('contenu|identité|clsom', 'affichage', 'saute à la section du formulaire : geste d\'affichage')
regle('contenu|coordonnées|clsom', 'affichage', 'saute à la section du formulaire : geste d\'affichage')
regle('contenu|paiement et notes|clsom', 'affichage', 'saute à la section du formulaire : geste d\'affichage')
regle('contenu|envoi ↕|', 'affichage', 'tri de la colonne « Envoi » : geste d\'affichage')

# liste des devis
regle('contenu|nouveau devis n|go', 'page', 'le formulaire « Créer Devis » (même compte)', cible=FORM_DEVIS, au=True)
regle('contenu|nouveau devis|go', 'page', 'le formulaire « Créer Devis » (même compte)', cible=FORM_DEVIS, au=True)
regle('contenu|nouvelle facture|go', 'hors', 'le formulaire « Créer une facture » : partie 6', hors='06:E6.9-facture-reference-et-adresses')
regle('contenu|facture d’achat|go', 'hors', 'le formulaire « Nouvelle facture d\'achat » : partie 4', hors='04:E4.11-nouvelle-facture-d-achat-fournisseur')
regle('contenu|voir le brouillon|go', 'page', 'la fiche du brouillon de devis (Place de marché en ligne, 78,61 €)', cible=FICHE_BROUILLON)
DEVN = {
    'DEV-MTR-2027-000082': ('page', FICHE_ENVOYE, True, 'devis envoyé qui remplace le DEV-…074 : fiche d\'un devis envoyé (dessinée pour DEV-…074)'),
    'DEV-MTR-2027-000079': ('page', 'E7.2-fiche-devis-retracte', False, 'devis rétracté de Camille Roux : sa fiche'),
    'DEV-MTR-2027-000074': ('page', FICHE_ENVOYE, True, 'devis remplacé : la fiche d\'un devis envoyé (dessinée pour DEV-…074, avec ses envois)'),
    'DEV-MTR-2027-000073': ('page', 'E7.2-fiche-devis-accepte-envois', False, 'devis accepté d\'Éco-organisme : sa fiche'),
    'DEV-MTR-2027-000072': ('page', FICHE_ENVOYE, True, 'devis envoyé à Opérateur Mobile Exemple : la fiche d\'un devis envoyé (autres données)'),
    'DEV-MTR-2027-000070': ('a_dessiner', 'Fiche d’un devis refusé', False,
                            'aucune page ne montre la fiche d\'un devis refusé : manque pour la maquette seulement (devis.md)'),
    'DEV-MTR-2027-000069': ('a_dessiner', 'Fiche d’un devis transformé en facture (DEV-MTR-2027-000069)', False,
                            'aucune page ne montre la fiche d\'un devis transformé en facture : manque pour la maquette seulement (devis.md)'),
}
for n, p in PAGES.items():
    for e in p['elements']:
        if e['decision']['etat'] == 'a_decider' and e['cle'] == 'contenu|voir dev-mtr--|go':
            ajouter(n, e, *DEVN[e['libelle'].replace('Voir ', '')])

# ───────────────────────── tableaux de bord ─────────────────────────
TK = 'N7.6-detaxe-aucun-bordereau'
for n in ('E7.9-tableau-de-bord-a-faire', 'E7.9-a-faire-rendre-ce-qui-a-ete-recu'):
    p = PAGES[n]
    voir = [e for e in p['elements'] if e['libelle'] == 'Voir' and e['decision']['etat'] == 'a_decider']
    if n == 'E7.9-tableau-de-bord-a-faire':
        ordre = [
            ('hors', LISTE_FACTURES, 'facture en retard de paiement : la liste des factures filtrée, partie 6'),
            ('page', 'N7.5-preuves-et-visas-a-suivre', 'ventes exonérées en retard : la page « Preuves et visas à suivre »'),
            ('hors', LISTE_FACTURES, 'brouillons de facture : la liste des factures, partie 6'),
            ('page', 'F7.8-devis-tuile-a-relancer', 'devis qui expire dans les 7 jours : la liste des devis, tuile « Expirent sous 7 jours »'),
            ('page', LISTE_DEVIS, 'devis accepté à transformer en facture : la liste des devis (filtre non dessiné)'),
            ('hors', LISTE_ACHATS, 'facture d\'achat à valider : la liste des achats, partie 5'),
            ('hors', LISTE_ACHATS, 'pièce du fournisseur manquante : la liste des achats, partie 5'),
            ('page', 'N7.5-preuves-et-visas-a-suivre', 'éléments à suivre (preuve de sortie, déclaration, bordereau) : la page « Preuves et visas à suivre »'),
            ('page', 'E7.2-fiche-devis-retracte', 'rétractation de Camille Roux notée : la fiche du devis rétracté'),
            ('hors', LISTE_PRODUITS, 'produit en stock bas : la liste des produits, partie 5'),
            ('hors', LISTE_AVOIRS, 'avoirs non utilisés : la liste des avoirs, partie 6'),
        ]
    else:
        ordre = [
            ('hors', LISTE_FACTURES, 'facture en retard de paiement : la liste des factures filtrée, partie 6'),
            ('page', 'E7.7-fiche-avoir-retractation', 'rembourser Camille Roux : la fiche de l\'avoir de la rétractation'),
            ('hors', LISTE_FACTURES, 'brouillons de facture : la liste des factures, partie 6'),
            ('page', 'F7.8-devis-tuile-a-relancer', 'devis qui expire dans les 7 jours : la liste des devis, tuile « Expirent sous 7 jours »'),
            ('page', LISTE_DEVIS, 'devis accepté à transformer en facture : la liste des devis (filtre non dessiné)'),
            ('hors', LISTE_ACHATS, 'facture d\'achat à valider : la liste des achats, partie 5'),
            ('hors', LISTE_ACHATS, 'pièce du fournisseur manquante : la liste des achats, partie 5'),
            ('hors', LISTE_PRODUITS, 'produit en stock bas : la liste des produits, partie 5'),
            ('hors', LISTE_AVOIRS, 'avoirs non utilisés : la liste des avoirs, partie 6'),
        ]
    assert len(voir) == len(ordre), (n, len(voir), len(ordre))
    for e, (d, c, why) in zip(voir, ordre):
        ajouter(n, e, d, c, d == 'page' and c in (LISTE_DEVIS,) , why)
    for e in p['elements']:
        if e['decision']['etat'] != 'a_decider' or e['zone'] != 'contenu':
            continue
        if re.match(r'^TK-MTR', e['libelle']):
            ajouter(n, e, 'page', TK, True, 'un ticket des dernières ventes : la fiche d\'un ticket (dessinée pour un ticket à détaxe)')
        elif e['libelle'] == 'FAC-MTR-2027-000391':
            ajouter(n, e, 'page', 'N7.4-preuves-intracommunautaire-incomplete', True, 'une facture des dernières ventes : la fiche d\'une facture (autres données ; la fiche dessinée la plus proche porte la section « Preuves »)')
        elif e['libelle'] == 'Toutes les factures':
            ajouter(n, e, 'hors', LISTE_FACTURES, False, 'la liste des factures, partie 6')
        elif e['libelle'] == 'Voir les factures à encaisser':
            ajouter(n, e, 'hors', LISTE_FACTURES, False, 'les factures à encaisser : la liste des factures, partie 6')
        elif e['libelle'] in ('Produits en stock bas', 'Carte microSD 128 Go'):
            ajouter(n, e, 'hors', LISTE_PRODUITS, False, 'produits en stock bas : la liste des produits, partie 5')
# tableau de bord de la société (S. Haddad)
S = 'E7.9-tableau-de-bord-de-la-societe-a-faire'
voirs = [e for e in PAGES[S]['elements'] if e['libelle'] == 'Voir' and e['decision']['etat'] == 'a_decider']
ajouter(S, voirs[0], 'page', 'N7.5-preuves-et-visas-a-suivre', True, 'ventes exonérées en attente de preuve ou de visa : la page « Preuves et visas à suivre » (dessinée pour l\'établissement de Montreuil)')
ajouter(S, voirs[1], 'page', 'N7.9-ventes-dans-l-union', False, 'état récapitulatif des ventes dans l\'Union de novembre 2027 : la liste « Ventes dans l’Union » (même compte)')
for e in PAGES[S]['elements']:
    if e['decision']['etat'] != 'a_decider' or e['zone'] != 'contenu':
        continue
    if e['cle'] == 'contenu||go':
        ajouter(S, e, 'hors', '10:N10.6-ventes-documents', False, 'les ventes d\'un établissement : « Ventes · documents des établissements », partie 10')
    elif e['cle'].startswith('contenu|brouillons de facture'):
        if e['i'] == 52:
            ajouter(S, e, 'page', 'E7.9-tableau-de-bord-a-faire', True, 'carte de l\'établissement de Montreuil : son tableau de bord (autre compte d\'exemple du même côté)')
        else:
            ajouter(S, e, 'page', 'E7.9-tableau-de-bord-a-faire', True, 'carte d\'un établissement : le tableau de bord d\'un établissement (autre compte d\'exemple du même côté)')

# ───────────────────────── menus ─────────────────────────
HP = 'menu|HP H. Perrin*|'
CARTES = {'mt montreuil*': 'E7.9-tableau-de-bord-a-faire', 'ma marigot*': 'E7.9-tableau-de-bord-a-faire', 'sd saint-denis*': 'E7.9-tableau-de-bord-a-faire'}
for k, c in CARTES.items():
    regle(HP + k, 'page', 'la carte de l\'établissement : son tableau de bord (même compte ; seul tableau de bord d\'établissement dessiné dans la partie)', cible=c)
regle(HP + 'tableau de bord', 'page', 'le tableau de bord de l\'établissement (même compte)', cible='E7.9-tableau-de-bord-a-faire')
regle(HP + 'clients', 'hors', 'la liste des clients : écran de la partie 4 (même compte) ; la partie 7 ne montre que des fiches de client', hors=LISTE_CLIENTS)
regle(HP + 'devis', 'page', 'la liste des devis (même compte)', cible=LISTE_DEVIS)
regle(HP + 'factures', 'hors', 'la liste des factures : écran de la partie 6 (même compte) ; la partie 7 ne montre que des fiches de facture', hors=LISTE_FACTURES)
regle(HP + 'avoirs', 'hors', 'la liste des avoirs : écran de la partie 6 (même compte) ; la partie 7 ne montre que des fiches d\'avoir', hors=LISTE_AVOIRS)
regle(HP + 'factures et devis', 'page', 'les réglages « Factures et devis » (même compte)', cible='E7.4-factures-et-devis-validite-et-conditions')
regle(HP + 'relances', 'page', 'les réglages « Relances » : le texte de chaque palier (même compte)', cible='E7.5-relances-texte-des-paliers')
regle('menu|SH S. Haddad*|tva', 'page', 'la page TVA de la société (même compte)', cible='E7.9-tva-de-la-societe-ventes-dans-l-union')
OBS = 'menu|CM C. Morel*|'
for k, nom in (('tableau de bord', 'Tableau de bord'), ('clients', 'Clients'), ('devis', 'Devis'), ('factures', 'Factures'), ('avoirs', 'Avoirs'),
               ('factures et devis', 'Factures et devis'), ('relances', 'Relances'),
               ('mt montreuil*', 'Tableau de bord de l’établissement')):
    regle(OBS + k, 'a_dessiner', 'règle 7 : l\'écran « %s » de ce compte n\'est dessiné nulle part (seule la fiche d\'un devis du compte Observateur l\'est) : manque pour la maquette seulement (comptes-et-equipe.md : observateur en lecture seule)' % nom,
          ecran='« %s » vu par un observateur de l’établissement (C. Morel), en lecture seule' % nom)

json.dump({'partie': '07', 'commencer': LISTE_DEVIS, 'regles': regles, 'elements': elements},
          open(RACINE + 'decisions.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(regles), 'règles,', len(elements), 'éléments')
