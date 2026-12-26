"""Génère decisions.json de la partie 05 depuis inventaire.json (python3 -I outils/generer.py)."""
import json, re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
inv = json.load(open(os.path.join(BASE, 'inventaire.json')))

LP, LPSV = 'E5.1-liste-produits', 'E5.1-liste-produits-sans-valeur'
FP, FPSV, FPP, FPR = 'E5.2-fiche-produit-mouvements', 'E5.2-fiche-produit-sans-valeur', 'E5.2-fiche-produit-prix', 'E5.2-fiche-produit-prix-a-revoir'
EDIT = 'E5.3-modification-produit'
NEWART = 'N5.1-article-fabrique'
LA = 'E5.4-liste-achats'
NEWACH = 'E5.5-acquisition-ue'
FA, FAF, FAR = 'E5.6-fiche-achat', 'E5.6-fiche-achat-frais', 'E5.6-fiche-achat-a-recevoir'
LAV, FAV = 'E5.7-liste-avoirs-fournisseur', 'E5.7-fiche-avoir-a-recevoir'
LINV, FINV = 'E5.8-liste-inventaires', 'E5.8-fiche-inventaire'
PV = 'E5.9-prix-de-vente'
CONN = '2b:C1-connexion-v2'

MENU_HP = {
    'produits': LP, 'inventaire d’ouverture': LINV, 'avoirs fournisseur': LAV,
    'factures d’achat': LA, 'prix de vente': PV,
}
PRODUITS = {'p0': 'Coque silicone iPhone 15', 'p1': 'Verre trempé iPhone 15', 'p2': 'Chargeur USB-C 20 W', 'p3': 'Câble USB-C 1 m',
            'p4': 'Écouteurs Bluetooth', 'p5': 'Batterie externe 10 000 mAh', 'p6': 'Smartphone Galaxy A15 128 Go',
            'p7': 'Smartphone Redmi Note 13', 'p8': 'Support voiture magnétique', 'p9': 'Carte microSD 128 Go'}
NOM_VERS_P = {v.lower(): k for k, v in PRODUITS.items()}

# fermeture d'une fenêtre : page sous la fenêtre, par famille de page
def fermer(page):
    if page.startswith('N5.3-') or page.startswith('N5.4-') or page.startswith('N5.6-'):
        return 'prop'
    if page.startswith('N5.7-'):
        return 'prop'
    if page == 'N5.8-etat-du-stock-societe':
        return 'prop'
    if page.startswith('N5.8-'):
        return ('F5.1-liste-nouvel-article-fabrique', 'liste des produits sous la fenêtre « État du stock à une date » (fond presque identique, 0,98)')
    if page.startswith('N5.5-'):
        return (FAF, 'fiche de l’achat sous la fenêtre « Rattacher une facture de frais » (fond à 0,68)')
    if page.startswith('E5.5-creer-produit'):
        return ('E5.5-code-barres', 'saisie de la facture d’achat sous la fenêtre « Créer un produit » (fond à 0,85)')
    if page.startswith('F5.8-'):
        return (FA, 'fiche de l’achat sous la fenêtre de l’avoir (fond à 0,71)')
    return None

out_regles = []
out_elems = []
manques = []   # (page, index, libelle, ecran, classe)

def el(page, e, decision, raison, cible=None, cible_hors='-', ecran=None, au_plus_proche=False):
    d = {'page': page, 'index': e['i'], 'libelle': e['libelle'], 'decision': decision, 'raison': raison}
    if decision == 'page':
        d['cible'] = cible
        if au_plus_proche:
            d['au_plus_proche'] = True
    elif decision == 'hors':
        d['cible_hors'] = cible_hors if cible_hors != '-' else None
    elif decision == 'a_dessiner':
        d['ecran'] = ecran
    out_elems.append(d)

NONDEC = []
for p in inv['pages']:
    page = p['page']
    rd = 'Diallo' in p['compte']
    for e in p['elements']:
        if e['decision']['etat'] == 'decide':
            continue
        lab = e['libelle'].strip()
        ll = lab.lower()
        cle = e['cle']
        da = e['data_a'] or ''
        r = {}
        if e.get('data_r'):
            try: r = json.loads(e['data_r'])
            except Exception: r = {}
        z = e['zone']
        done = True

        # ---------- menu
        if z == 'menu':
            if rd:
                if ll in ('tableau de bord',) or ll.startswith('mt montreuil'):
                    el(page, e, 'hors', 'tableau de bord d’un vendeur : écran dessiné en partie 11 pour un autre vendeur (T. Girard) ; aucune page de la partie 05 ne le montre pour R. Diallo', cible_hors='11:E11.2-tableau-de-bord-d-un-vendeur')
                elif ll == 'caisse':
                    el(page, e, 'hors', 'la caisse de Montreuil : écran dessiné en partie 06 (pour H. Perrin ; aucune page de la partie 05 ne la montre pour R. Diallo)', cible_hors='06:E6.1-caisse-remise-et-attente')
                else:
                    done = False
            elif ll in MENU_HP:
                el(page, e, 'page', 'entrée de menu : la page de la partie qui la montre, même compte (H. Perrin)', cible=MENU_HP[ll])
            else:
                done = False
        # ---------- fenêtres
        elif z == 'fenetre':
            if ll in ('fermer', 'annuler'):
                f = fermer(page)
                if f == 'prop':
                    el(page, e, 'proposition', 'page sous la fenêtre, proposée par l’inventaire (même fond)')
                elif f:
                    el(page, e, 'page', f[1], cible=f[0], au_plus_proche=True)
                else:
                    done = False
            elif ll == 'continuer':
                el(page, e, 'page', 'la facture choisie : la page de l’avoir avec retour', cible='N5.3-avoir-avec-retour')
            elif ll == 'émettre l’avoir':
                el(page, e, 'page', 'avoir émis sans note du fournisseur : sa fiche « Note d’avoir à recevoir » (autre avoir dessiné)', cible=FAV, au_plus_proche=True)
            elif ll == 'enregistrer la déclaration':
                el(page, e, 'page', 'déclaration enregistrée : la même fenêtre en lecture seule (« déjà saisie »)', cible='N5.4-douane-lecture-seule')
            elif ll == 'noter la régularisation' and page == 'N5.6-regulariser-autre-motif':
                el(page, e, 'page', 'autre motif sans texte : le refus s’affiche de nouveau sur la même page', cible=page)
            elif ll == 'noter la régularisation':
                el(page, e, 'page', 'après la note, l’achat sort de la liste des factures d’achat', cible=LA, au_plus_proche=True)
            elif ll == 'rattacher':
                el(page, e, 'page', 'frais rattachés : la fiche de l’achat avec sa section « Frais rattachés »', cible=FAF)
            elif ll == 'enregistrer la note' and page == 'N5.7-note-numero-deja-note':
                el(page, e, 'page', 'numéro déjà noté : le refus s’affiche de nouveau sur la même page', cible=page)
            elif ll == 'enregistrer la note':
                el(page, e, 'page', 'note enregistrée : la fiche de l’avoir fournisseur (dessinée avant la note)', cible=FAV, au_plus_proche=True)
            elif ll == 'valider l’inventaire':
                el(page, e, 'page', 'inventaire validé : sa fiche « Validé » dessinée pour Montreuil (autre établissement du même responsable)', cible=FINV, au_plus_proche=True)
            elif ll == 'créer le produit':
                el(page, e, 'page', 'produit créé : la saisie de la facture avec la ligne du produit', cible='E5.5-code-barres', au_plus_proche=True)
            elif ll == 'joindre la facture':
                el(page, e, 'page', 'facture jointe : la fiche de l’achat avec sa pièce', cible=FA, au_plus_proche=True)
            elif ll == 'c’est vérifié':
                if page == 'N5.9-achats-a-verifier-cest-verifie':
                    el(page, e, 'page', 'paire vérifiée : la carte de l’« À faire » (sans cette paire)', cible='N5.9-carte-achats-a-verifier', au_plus_proche=True)
                else:
                    el(page, e, 'page', 'la fenêtre « C’est vérifié » (motif facultatif) de cette paire', cible='N5.9-achats-a-verifier-cest-verifie')
            elif ll == 'ouvrir':
                if e['i'] in (54, 57):
                    el(page, e, 'hors', 'ligne « Charge de la société » : la charge n’est pas une facture d’achat, son écran est dessiné en partie 10', cible_hors='10:E10.6-achats-et-depenses-charges')
                else:
                    el(page, e, 'page', 'ouvre la facture d’achat de son établissement (Vincennes ou Paris) : fiche d’une facture d’achat dessinée pour Montreuil (H. Perrin), même écran, autres données', cible=FA, au_plus_proche=True)
            elif ll == 'télécharger':
                el(page, e, 'a_dessiner', 'le fichier (PDF ou Excel) n’est dessiné nulle part', ecran='Fichier téléchargé de l’état du stock à une date (PDF ou Excel)')
                manques.append((page, e['i'], lab, 'Fichier téléchargé de l’état du stock', 'maquette'))
            else:
                done = False
        # ---------- contenu
        else:
            # --- produits : voir / modifier
            m = re.match(r'(voir|modifier) (.+)$', ll)
            if r.get('t') == 'produits' and r.get('x') in PRODUITS and (m or ll in PRODUITS.values() or True):
                px = r['x']
                voir = not r.get('e')
                exact = (px == 'p9')
                if voir:
                    cible = FPSV if rd else FP
                    el(page, e, 'page', 'fiche du produit ' + PRODUITS[px] + (' (exacte)' if exact else ' : fiche dessinée pour Carte microSD 128 Go, même écran, autres données'), cible=cible, au_plus_proche=not exact)
                else:
                    el(page, e, 'page', 'modification du produit ' + PRODUITS[px] + (' (exacte)' if exact else ' : écran dessiné pour Carte microSD 128 Go, mêmes champs, autres données'), cible=EDIT, au_plus_proche=not exact)
            elif page == 'E5.8-fiche-inventaire' and ll in NOM_VERS_P:
                px = NOM_VERS_P[ll]
                el(page, e, 'page', 'produit lié : sa fiche' + ('' if px == 'p9' else ' (dessinée pour Carte microSD 128 Go)'), cible=FP, au_plus_proche=(px != 'p9'))
            elif r.get('t') == 'produits' and r.get('x') == 'new':
                el(page, e, 'page', 'création d’un article fabriqué : la page « Nouvel article fabriqué » (dessinée avec un exemple saisi)', cible=NEWART, au_plus_proche=True)
            elif r.get('t') == 'produits' and r.get('f') == 'bas':
                el(page, e, 'page', 'liste des produits : le filtre « stock bas » n’est pas dessiné, la liste l’est', cible=LP, au_plus_proche=True)
            elif r.get('t') == 'produits' and not r.get('x') and not r.get('f'):
                el(page, e, 'page', 'fil d’Ariane « Produits » : la liste des produits', cible=(LPSV if rd else LP))
            elif r.get('t') == 'achats' and r.get('x') == 'new':
                el(page, e, 'page', 'nouvelle facture d’achat : le formulaire de saisie (dessiné avec la nature « acquisition » choisie)', cible=NEWACH, au_plus_proche=True)
            elif r.get('t') == 'achats' and r.get('x') == 'ac3':
                el(page, e, 'page', 'ACH-MTR-2027-000089 : sa fiche avec frais rattachés (même facture)', cible=FAF)
            elif r.get('t') == 'achats' and r.get('x') == 'ac2':
                el(page, e, 'page', 'ACH-MTR-2027-000088 : sa fiche (même facture)', cible=FA)
            elif r.get('t') == 'achats' and r.get('x') in ('ac0', 'ac1'):
                el(page, e, 'page', 'fiche d’une facture d’achat : dessinée pour ACH-MTR-2027-000088, même écran, autres données', cible=FA, au_plus_proche=True)
            elif r.get('t') == 'achats' and r.get('x') == 'ac4':
                el(page, e, 'page', 'brouillon d’achat : la saisie d’une facture avec ses totaux (aucun brouillon n’est dessiné)', cible='E5.5-totaux-par-taux', au_plus_proche=True)
            elif r.get('t') == 'achats' and r.get('f') in ('brouillon', 'piece'):
                el(page, e, 'page', 'liste des factures d’achat : le filtre n’est pas dessiné, la liste l’est', cible=LA, au_plus_proche=True)
            elif r.get('t') == 'achats' and not r.get('x'):
                el(page, e, 'page', 'fil d’Ariane « Factures d’achat » : la liste', cible=LA)
            elif r.get('t') == 'avf' and r.get('x') == 'avf0':
                el(page, e, 'page', 'AVF-MTR-2027-000008 : sa fiche (même avoir)', cible=FAV)
            elif r.get('t') == 'avf' and not r.get('x'):
                el(page, e, 'page', 'fil d’Ariane « Avoirs fournisseur » : la liste', cible=LAV)
            elif r.get('t') == 'inventaire' and r.get('x') == 'in0':
                el(page, e, 'page', 'INV-MTR-2027-0001 : sa fiche (même inventaire)', cible=FINV)
            elif r.get('t') == 'inventaire':
                el(page, e, 'page', 'fil d’Ariane « Inventaire d’ouverture » : la liste', cible=LINV)
            elif r.get('t') == 'factures' and r.get('x') == 'new':
                el(page, e, 'hors', 'nouvelle facture : l’écran « Créer une facture », partie 06', cible_hors='06:E6.9-facture-reference-et-adresses')
            elif r.get('t') == 'devis' and r.get('x') == 'new':
                el(page, e, 'hors', 'nouveau devis : l’écran « Créer un devis », partie 07', cible_hors='07:E7.3-creer-devis-particulier-execution-et-validite')
            elif r.get('t') == 'factures' and r.get('x') in ('f864', 'f865', 'f866', 'f867', 'f868', 'f869'):
                el(page, e, 'hors', 'ticket : écran de la partie 06 (ticket de caisse d’une vente)', cible_hors='06:N6.3-ticket')
            elif r.get('t') == 'factures' and r.get('x') == 'f300':
                el(page, e, 'hors', 'fiche d’une facture : écran de la partie 07', cible_hors='07:E7.6-fiche-facture-envois')
            elif r.get('t') == 'factures' and r.get('f') in ('encaisser', 'retard', 'brouillon'):
                el(page, e, 'hors', 'liste des factures : écran de la partie 06', cible_hors='06:E6.2-factures-nature-et-recherche')
            elif r.get('t') == 'devis' and r.get('f') in ('expirent', 'transformer'):
                el(page, e, 'hors', 'liste des devis : écran de la partie 07', cible_hors='07:E7.1-devis-colonne-envoi')
            elif r.get('t') == 'avoirs' and r.get('x') == 'new':
                el(page, e, 'hors', 'retour d’un ticket : création d’un avoir, partie 06', cible_hors='06:E6.10-avoir-apercu-de-l-imputation')
            elif r.get('t') == 'ventes':
                el(page, e, 'hors', 'chiffre de ventes d’un établissement : les ventes de la société par établissement, partie 06', cible_hors='06:E6.12-ventes-de-la-societe-par-etablissement')
            elif r.get('t') == 'dash' and r.get('g') == 'PAR':
                el(page, e, 'hors', 'carte d’un établissement : son tableau de bord, partie 11', cible_hors='11:E11.1-tableau-de-bord-du-proprietaire')
            # --- gestes sans route
            elif da == 'umout':
                el(page, e, 'hors', 'après la déconnexion, l’écran de connexion (partie 2b)', cible_hors=CONN)
            elif da == 'm1nomannuler':
                el(page, e, 'a_dessiner', 'aucune page ne montre ce résultat (même décision qu’en parties 23, 24 et 11)', ecran='Annulation de la nomination d’un administrateur')
                manques.append((page, e['i'], lab, 'Annulation de la nomination d’un administrateur', 'maquette'))
            elif da == 'm1nomgarder':
                el(page, e, 'a_dessiner', 'aucune page ne montre ce résultat (même décision qu’en parties 23, 24 et 11)', ecran='Nomination d’un administrateur gardée')
                manques.append((page, e['i'], lab, 'Nomination d’un administrateur gardée', 'maquette'))
            elif da == 'demcree':
                el(page, e, 'hors', 'la carte « Ma démonstration » se retire du tableau de bord de la société : page dessinée en partie 26 pour le même compte (S. Haddad)', cible_hors='26:F26.17-tableau-de-bord-societe-ma-demonstration')
            elif da == 'chcredgo':
                el(page, e, 'hors', 'crédit de TVA de départ : écran de TVA dessiné en partie 10, page non retrouvée', cible_hors=None)
            elif da == 'grvoir':
                el(page, e, 'affichage', '« Voir les chiffres » ouvre ou ferme le tableau des chiffres d’un graphique : geste d’affichage (ecrans.md)')
            elif ll == 'voir la liste':
                el(page, e, 'page', 'carte « Achats à vérifier » : la liste des paires', cible='N5.9-achats-a-verifier-liste')
            elif ll == 'achats à vérifier ()' or ll.startswith('achats à vérifier'):
                el(page, e, 'page', 'lien « Achats à vérifier » : la liste des paires (même compte, S. Haddad)', cible='N5.9-achats-a-verifier-liste')
            elif ll == 'état du stock à une date':
                el(page, e, 'page', 'la fenêtre « État du stock à une date »' + (' de la société (S. Haddad)' if page == 'E5.14-stock-et-occasions-valeur-du-stock' else ''), cible=('N5.8-etat-du-stock-societe' if page == 'E5.14-stock-et-occasions-valeur-du-stock' else 'N5.8-etat-du-stock'))
            elif ll == 'exporter (csv ou excel)':
                el(page, e, 'a_dessiner', 'le fichier exporté n’est dessiné nulle part (aucun aperçu de fichier)', ecran='Fichier exporté de la liste des produits (CSV ou Excel)')
                manques.append((page, e['i'], lab, 'Fichier exporté de la liste des produits', 'maquette'))
            elif ll == 'télécharger l’état du stock':
                el(page, e, 'a_dessiner', 'le fichier (PDF ou CSV) n’est dessiné nulle part', ecran='Fichier téléchargé de l’état du stock à une date (PDF ou Excel)')
                manques.append((page, e['i'], lab, 'Fichier téléchargé de l’état du stock', 'maquette'))
            elif ll.startswith('dernière vente'):
                el(page, e, 'affichage', 'tri de la colonne : change l’affichage seulement')
            elif da in ('dlracc', 'dltout', 'dlpage'):
                el(page, e, 'affichage', 'raccourci de période, sélection ou pagination de la liste de téléchargement : change l’affichage seulement')
            elif ll == 'nouvel article fabriqué' or ll == 'nouvel article fabriqué n':
                el(page, e, 'page', 'création d’un article fabriqué : la page « Nouvel article fabriqué » (dessinée avec un exemple saisi)', cible=NEWART, au_plus_proche=True)
            elif ll == 'produits' and page.startswith('N5.1'):
                el(page, e, 'page', 'fil d’Ariane « Produits » : la liste', cible=LP)
            elif ll == 'annuler' and page.startswith('N5.1'):
                el(page, e, 'page', 'annuler : retour à la liste des produits', cible=LP)
            elif ll == 'enregistrer' and page == 'N5.1-reference-deja-prise':
                el(page, e, 'page', 'référence déjà prise : le refus s’affiche de nouveau sur la même page', cible=page)
            elif ll == 'enregistrer' and page.startswith('N5.1'):
                el(page, e, 'page', 'article enregistré : la liste des produits', cible=LP, au_plus_proche=page != 'N5.1-article-fabrique' and page != 'N5.1-modification-article-fabrique' and page != 'N5.1-reference-deja-prise')
            elif ll == 'archiver':
                el(page, e, 'page', 'article archivé : la liste filtrée sur les archivés', cible='E5.1-liste-produits-archives')
            elif ll == 'ajouter un composant':
                el(page, e, 'affichage', 'ajoute une ligne de composant au menu : change le formulaire seulement')
            elif ll == 'enregistrer' and page == PV or (ll == 'enregistrer' and page.startswith(('E5.9', 'F5.6'))):
                el(page, e, 'page', 'barème enregistré : la même page', cible=page)
            elif ll == 'ajouter un palier' or ll == 'retirer le palier':
                if page == 'E5.9-prix-de-vente-lecture-seule':
                    el(page, e, 'sans_effet', 'compte sans « Prix de vente : régler » : le geste est grisé')
                else:
                    el(page, e, 'affichage', 'ajoute ou retire un palier du barème dans le formulaire : change l’affichage seulement')
            elif ll == 'retirer' or da == 'achlot':
                el(page, e, 'affichage', 'retire une ligne ou ajoute le lot dans la saisie de la facture : change le formulaire seulement')
            elif da == 'achann':
                el(page, e, 'page', 'annuler la saisie : retour à la liste des factures d’achat', cible=LA)
            elif ll == 'créer' and page.startswith(('E5.5', 'F5.7', 'F5.17')):
                if page in ('E5.5-mentions-et-refus', 'E5.5-doublon-refuse'):
                    el(page, e, 'page', 'la saisie est refusée : le refus s’affiche de nouveau sur la même page', cible=page)
                elif page == 'E5.5-totaux-tva-a-verifier':
                    el(page, e, 'page', 'écart confirmé : la fiche de l’achat porte la puce « TVA à vérifier » (fiche d’ACH-MTR-2027-000089)', cible=FAF, au_plus_proche=True)
                elif page == 'E5.5-facture-a-recevoir':
                    el(page, e, 'page', 'facture à recevoir créée : sa fiche « facture à recevoir » (autre achat dessiné)', cible=FAR, au_plus_proche=True)
                elif page == 'E5.5-acquisition-ue':
                    el(page, e, 'page', 'acquisition créée : sa fiche (ACH-MTR-2027-000088, acquisition intracommunautaire)', cible=FA)
                else:
                    el(page, e, 'page', 'facture créée : sa fiche dessinée pour ACH-MTR-2027-000088, même écran, autres données', cible=FA, au_plus_proche=True)
            elif ll == 'reprendre une commande':
                el(page, e, 'a_dessiner', 'écran des commandes au fournisseur : pages retirées de la galerie, aucune page ne le montre', ecran='Reprise d’une commande au fournisseur dans la saisie d’une facture d’achat')
                manques.append((page, e['i'], lab, 'Reprise d’une commande au fournisseur', 'maquette'))
            elif ll == 'commandes':
                el(page, e, 'a_dessiner', 'liste des commandes au fournisseur : pages retirées de la galerie, aucune page ne la montre', ecran='Liste des commandes au fournisseur')
                manques.append((page, e['i'], lab, 'Liste des commandes au fournisseur', 'maquette'))
            elif da == 'avfnew':
                if page == FA or page == 'F5.8-avoir-numero-facultatif':
                    el(page, e, 'page', 'avoir sur ACH-MTR-2027-000088 : la fenêtre de l’avoir dessinée sur cette fiche (même facture)', cible='F5.8-avoir-numero-facultatif')
                else:
                    el(page, e, 'page', 'avoir sur cet achat : la fenêtre de l’avoir dessinée sur la fiche d’ACH-MTR-2027-000088 (même écran, autre facture)', cible='F5.8-avoir-numero-facultatif', au_plus_proche=True)
            elif ll == 'rattacher des frais':
                el(page, e, 'page', 'la fenêtre « Rattacher une facture de frais »', cible='N5.5-frais', au_plus_proche=(page == FA))
            elif ll == 'noter le paiement':
                el(page, e, 'a_dessiner', 'fenêtre « Noter le paiement » d’un achat : pages retirées de la galerie (N5.10), aucune page ne la montre', ecran='Fenêtre « Noter le paiement » d’une facture d’achat')
                manques.append((page, e['i'], lab, 'Fenêtre « Noter le paiement » d’une facture d’achat', 'maquette'))
            elif da == 'achpiece':
                el(page, e, 'hors', 'joindre la pièce du fournisseur à l’achat : fiche d’un achat avec sa pièce manquante, partie 20', cible_hors='20:N20.2-fiche-achat-piece-manquante-et-documents-joints')
            elif ll == 'joindre la facture':
                el(page, e, 'page', 'la fenêtre « Joindre la facture »', cible='E5.6-joindre-la-facture')
            elif ll == 'noter la note d’avoir':
                el(page, e, 'page', 'la fenêtre « Noter la note d’avoir »', cible='N5.7-note-davoir')
            elif ll == 'nouvel avoir fournisseur':
                el(page, e, 'page', 'la fenêtre de choix de la facture d’achat', cible='N5.3-avoir-recherche')
            elif ll == 'nouvelle facture d’achat':
                el(page, e, 'page', 'nouvelle facture d’achat : le formulaire de saisie (dessiné avec la nature « acquisition » choisie)', cible=NEWACH, au_plus_proche=True)
            elif ll == 'rattacher à un modèle':
                el(page, e, 'a_dessiner', 'regroupement de fiches par modèle (déclinaisons taille et couleur) : aucun écran dessiné', ecran='Rattacher une fiche de produit à un modèle (déclinaisons)')
                manques.append((page, e['i'], lab, 'Rattacher une fiche de produit à un modèle', 'maquette'))
            elif ll == 'appliquer le prix du barème':
                el(page, e, 'page', 'prix du barème appliqué : la fiche, onglet « Prix » (prix, date, auteur, origine)', cible=FPP)
            elif ll == 'mouvements':
                el(page, e, 'page', 'onglet « Mouvements » de la fiche', cible=FP)
            elif ll == 'modifier' and r.get('x') == 'p9':
                el(page, e, 'page', 'modification du produit', cible=EDIT)
            elif ll == 'sauvegarder les modifications':
                el(page, e, 'page', 'produit modifié : sa fiche' + (' (prix sous le seuil : la fiche avec le seuil)' if 'sous-le-seuil' in page else ''), cible=(FPR if 'sous-le-seuil' in page else FP))
            elif ll == 'annuler' and r.get('x') == 'p9':
                el(page, e, 'page', 'annuler la modification : retour à la fiche du produit', cible=FP)
            elif ll == 'inventaire d’ouverture' and not r:
                el(page, e, 'page', 'fil d’Ariane « Inventaire d’ouverture » : la liste', cible=LINV)
            elif ll == 'enregistrer le brouillon':
                el(page, e, 'page', 'brouillon enregistré : la même saisie', cible=page)
            elif ll == 'valider l’inventaire':
                el(page, e, 'page', 'la fenêtre « Valider l’inventaire »', cible='N5.2-inventaire-validation')
            elif ll == 'ajouter un produit' and page.startswith('N5.2'):
                el(page, e, 'affichage', 'ajoute une ligne à la saisie de l’inventaire : change le formulaire seulement')
            elif ll == 'supprimer le brouillon':
                el(page, e, 'page', 'brouillon supprimé : la liste des inventaires (dessinée pour Montreuil)', cible=LINV, au_plus_proche=True)
            elif ll == 'voir les factures d’achat':
                el(page, e, 'page', 'la liste des factures d’achat', cible=LA)
            elif ll == 'retour à l’inventaire':
                el(page, e, 'page', 'retour à la liste des inventaires', cible=LINV)
            elif da == 'invnew':
                el(page, e, 'page', 'la saisie d’un nouvel inventaire d’ouverture', cible='N5.2-inventaire-saisie', au_plus_proche=True)
            elif da == 'pvclpick' or da == 'pvclcherche':
                el(page, e, 'affichage', 'choix ou recherche du client dans la vente en cours : change l’écran de la vente seulement')
            elif da == 'clnew':
                el(page, e, 'hors', 'création d’un client, partie 04', cible_hors='04:E4.2-creer-client-particulier')
            elif da in ('pvprod', 'pvserv', 'capadd'):
                el(page, e, 'affichage', 'ajoute une ligne (produit, service ou mode de paiement) à la vente en cours : change l’écran de la vente seulement')
            else:
                done = False
        if not done:
            NONDEC.append((page, e['i'], z, lab[:50], cle[:70], e.get('data_r')))


# ---------- compléments : gestes d'affichage mécaniques dont une page dessinée montre le résultat
SURCHARGES = {
    ('E5.1-liste-produits', 41): ('E5.1-liste-produits-archives', 'la tuile « Archivés » choisie : page dessinée par la galerie'),
    ('E5.1-liste-produits-archives', 38): ('E5.1-liste-produits', 'la tuile « Produits » choisie : la liste des produits'),
}
for p in inv['pages']:
    for e in p['elements']:
        k = (p['page'], e['i'])
        if k in SURCHARGES:
            c, raison = SURCHARGES[k]
            el(p['page'], e, 'page', raison, cible=c)

print('décisions générées :', len(out_elems), '; non traités :', len(NONDEC))
for x in NONDEC: print('  ', x)
json.dump({'partie': '05', 'commencer': 'E5.1-liste-produits', 'regles': out_regles, 'elements': out_elems},
          open(os.path.join(BASE, 'decisions.json'), 'w'), ensure_ascii=False, indent=1)
json.dump(manques, open(os.path.join(BASE, 'outils', 'manques.json'), 'w'), ensure_ascii=False, indent=1)
