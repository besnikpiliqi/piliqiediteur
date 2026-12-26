"""Génère parties/20b/decisions.json : table des décisions de l'agent pour la partie 20b.

Les pages de la partie 20b sont des pages d'autres parties (10, 04, 05, 12, 03, 09) où la zone de la pièce prend
plusieurs fichiers : chaque geste fait ce que fait la page d'origine, dont la page est « hors » (autre partie).

Lancer (depuis moteur/) :  python3 -I parties/20b/outils/generer.py
Écrit parties/20b/decisions.json et parties/20b/outils/_non_decides.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commun import Decisions, charge, global_cle, G, RACINE  # noqa: E402

inv = charge('20b')
PAGES = {p['page']: p for p in inv['pages']}


def H(nom):
    k = global_cle(nom)
    assert k, nom
    return k


def origine(page):
    """Clé globale de la page d'origine d'une page de la partie 20b (None si introuvable)."""
    m = re.match(r'F20b\.\d+-(.+)$', page)
    base = m.group(1)
    base = re.sub(r'-(piece-ouvrable|pieces|piece|justificatif)$', '', base)
    return global_cle(base)


FRAIS_FENETRE = 'F20b.3-N5.5-frais-piece-ouvrable'
FRAIS_FICHE = 'F20b.3-E5.6-fiche-achat-frais-piece-ouvrable'
FORM_CODE = 'F20b.2-E5.5-code-barres-piece'
for x in (FRAIS_FENETRE, FRAIS_FICHE, FORM_CODE):
    assert x in PAGES

D = Decisions('20b', 'F20b.2-E4.11-nouvelle-facture-d-achat-fournisseur-piece')
assert D.commencer in PAGES


def traite(pg, e):
    p = pg['page']
    zone = e['zone']
    cle = e['cle']
    ll = cle.split('|')[1]
    da = e['data_a'] or ''
    lab = e['libelle']
    fam = p.split('-')[0]  # F20b.1 ... F20b.4
    orig = origine(p)

    if zone == 'menu':
        if cle.split('|')[2] == 'télécharger les documents':
            D.hors(pg, e, H('E11.4-telecharger-les-documents-de-la-societe'), "« Télécharger les documents » de la société : écran dessiné en partie 11")
            return True
        return False

    # ---------------- grille et en-tête des charges (F20b.1)
    if da == 'chcase':
        D.affichage(pg, e, "une case du tableau des charges choisit le mois de la liste affichée sous le tableau : la page le montre déjà, aucun écran")
        return True
    if da == 'chadd':
        D.page(pg, e, p, "la fenêtre « Ajouter une charge » est déjà ouverte sur cette page, qui est le résultat du geste")
        return True
    if da == 'chetat':
        D.affichage(pg, e, "« Télécharger » l'état des charges (PDF ou Excel) : le navigateur enregistre un fichier, l'application n'affiche aucun écran")
        return True
    if da == 'chtypes':
        D.dessiner(pg, e, "Fenêtre « Types de charge » de la société (la liste des types de la société)", "aucune page de la maquette ne montre cette fenêtre (charges-et-tva.md l. 31)")
        return True
    if da == 'chtyadd':
        D.dessiner(pg, e, "Fenêtre « Ajouter un type de charge »", "aucune page de la maquette ne montre cette fenêtre (charges-et-tva.md l. 31)")
        return True
    if da == 'chtydel':
        D.dessiner(pg, e, "Suppression d'un type de charge (confirmation)", "aucune page de la maquette ne montre ce résultat (charges-et-tva.md l. 31)")
        return True
    if da == 'chview':
        D.hors(pg, e, H('E20.6-charges-lecture-d-une-piece-en-plusieurs-fichiers'),
               "lire la pièce d'une charge : la fenêtre de lecture est dessinée en partie 20 pour le compte d'un autre établissement (H. Perrin) ; un lien vers lui est refusé hors de la partie")
        return True
    if da == 'chsc':
        D.dessiner(pg, e, "Fenêtre pour écrire les chiffres d'une charge déposée sans chiffres (saisie du client)", "aucune page ne montre cette saisie (charges-et-tva.md l. 44 et l. 56) ; la fenêtre « Ajouter une charge » en donne les champs")
        return True
    if da == 'chdel':
        D.dessiner(pg, e, "Confirmation de suppression d'une charge à valider", "aucune page ne montre ce résultat (une charge validée ne s'efface jamais : charges-et-tva.md l. 46)")
        return True
    if da == 'chgladd':
        D.affichage(pg, e, "« Ajouter un autre taux » ajoute une ligne de taux dans la fenêtre : geste d'affichage")
        return True
    if da == 'chgldel':
        D.affichage(pg, e, "« Retirer cette ligne » retire une ligne de taux de la fenêtre avant l'enregistrement : geste d'affichage")
        return True
    if fam == 'F20b.1':
        if ll in ('fermer', 'annuler'):
            D.hors(pg, e, H('E10.1-charges-entete-et-tva-du-mois'), f"« {lab} » : la page « Charges de la société » sans la fenêtre, dessinée en partie 10")
            return True
        if ll.startswith('enregistrer (à valider'):
            D.hors(pg, e, H('E10.1-charges-entete-et-tva-du-mois'), "enregistrer la charge : retour à la liste « Charges de la société » avec la charge à valider, partie 10")
            return True
        if ll == 'ajouter une charge':
            D.page(pg, e, p, "la fenêtre « Ajouter une charge » est déjà ouverte sur cette page")
            return True

    # ---------------- saisie d'une facture d'achat (F20b.2)
    if ll == 'factures d’achat' and da == 'go':
        D.hors(pg, e, H('E5.4-liste-achats'), "lien « Factures d'achat » : la liste des factures d'achat, écran dessiné en partie 05")
        return True
    if fam == 'F20b.2':
        if ll == 'retirer':
            D.affichage(pg, e, "retirer une ligne de produit du brouillon : geste d'affichage de la saisie, avant « Créer »")
            return True
        if da == 'achlot':
            D.affichage(pg, e, "« Ajouter le lot » ajoute la ligne du lot d'occasion dans la saisie : geste d'affichage avant « Créer »")
            return True
        if da == 'achann':
            D.hors(pg, e, H('E5.4-liste-achats'), "annuler la saisie : retour à la liste des factures d'achat, écran dessiné en partie 05")
            return True
        if ll == 'créer' and zone == 'contenu':
            D.page(pg, e, FRAIS_FICHE, "créer l'achat : sa fiche, même écran « Fiche d'une facture d'achat » dessiné dans cette partie pour le même compte (H. Perrin), avec d'autres données d'exemple : la pièce du fournisseur s'y télécharge", proche=True)
            return True
        if ll == 'reprendre une commande':
            D.dessiner(pg, e, "Fenêtre « Reprendre une commande » (choix d'une commande fournisseur à recevoir)", "aucune page de la galerie ne la montre : les pages N5.15 de la partie 05 ne sont plus listées par sa galerie")
            return True
        if ll == 'chercher un fournisseur':
            D.affichage(pg, e, "champ de recherche du fournisseur : geste d'affichage")
            return True
        if ll == 'créer un fournisseur':
            D.hors(pg, e, H('E4.8-nouveau-fournisseur-siren-et-pays'), "créer un fournisseur : la fenêtre « Nouveau fournisseur » de l'établissement, partie 04")
            return True
        if ll == 'reconditionneur atlantique':
            D.hors(pg, e, H('E4.8-fiche-fournisseur-de-l-etablissement'), "le fournisseur archivé du brouillon : sa fiche dans l'établissement, partie 04")
            return True
        if zone == 'fenetre' and ll in ('fermer', 'annuler'):
            D.page(pg, e, FORM_CODE, f"« {lab} » : la saisie sous la fenêtre « Créer un produit » (même compte, état dessiné au plus proche)", proche=True)
            return True
        if zone == 'fenetre' and ll == 'créer le produit':
            D.hors(pg, e, H('E5.5-totaux-par-taux'), "produit créé : la saisie avec sa ligne de produit, dessinée en partie 05 (autre état de la saisie)")
            return True

    # ---------------- fiche d'achat, frais, pièce ouvrable (F20b.3)
    if fam == 'F20b.3':
        if da == 'avfnew' and ll == 'créer un avoir fournisseur':
            D.hors(pg, e, H('N5.3-avoir-recherche'), "« Créer un avoir fournisseur » : la fenêtre « Nouvel avoir fournisseur », partie 05")
            return True
        if da == 'avfnew':
            D.hors(pg, e, H('N5.3-avoir-avec-retour'), "« Retourner ce produit » : nouvel avoir fournisseur avec retour, partie 05")
            return True
        if ll == 'rattacher des frais':
            D.page(pg, e, FRAIS_FENETRE, "« Rattacher des frais » : la fenêtre « Rattacher une facture de frais » sur la fiche de l'achat (même compte, même pièce téléchargeable)")
            return True
        if ll == 'noter le paiement':
            D.dessiner(pg, e, "Fenêtre « Noter le paiement » d'une facture d'achat", "aucune page de la galerie ne montre cette fenêtre (les pages N5.10 de la partie 05 ne sont plus listées par sa galerie)")
            return True
        if ll in ('facture-pdf', 'télécharger') or lab.lower().endswith('.pdf'):
            D.affichage(pg, e, "télécharge ou ouvre la pièce du fournisseur : le navigateur l'enregistre, aucun écran de l'application")
            return True
        if zone == 'fenetre' and ll in ('fermer', 'annuler'):
            D.page(pg, e, FRAIS_FICHE, f"« {lab} » : la fiche de l'achat sous la fenêtre « Rattacher des frais » (même compte)", proche=(p != FRAIS_FENETRE))
            return True
        if zone == 'fenetre' and ll == 'rattacher':
            D.page(pg, e, FRAIS_FICHE, "frais rattachés : la fiche de l'achat avec ses frais et son coût d'entrée (même compte)")
            return True

    # ---------------- justificatif d'un réglage de TVA (F20b.4)
    if fam == 'F20b.4':
        if ll == 'choisir un fichier':
            D.affichage(pg, e, "« Choisir un fichier » ouvre le sélecteur de fichiers du système : aucun écran de l'application")
            return True
        if ll in ('fermer', 'annuler') and zone == 'fenetre':
            D.hors(pg, e, orig, f"« {lab} » : la page du réglage de TVA sans la fenêtre, dessinée en partie 03")
            return True
        if ll == 'enregistrer':
            D.hors(pg, e, orig, "enregistrer le réglage de TVA : la page du réglage enregistré, dessinée en partie 03")
            return True
        if ll == 'motifs d’exonération':
            D.hors(pg, e, H('N3.4-motifs-d-exoneration'), "lien « Motifs d'exonération » : écran dessiné en partie 03")
            return True
        if ll == 'avocat, auteur ou artiste-interprète ?':
            D.hors(pg, e, H('N3.5-franchise-en-base-profession'), "lien d'aide de la franchise en base : écran dessiné en partie 03")
            return True
        if ll == 'ouvrir l’historique':
            D.hors(pg, e, H('N3.7-historique-des-reglages-fiscaux'), "« Ouvrir l'historique » des réglages fiscaux : écran dessiné en partie 03")
            return True
    return False


non = []
for pg in inv['pages']:
    for e in pg['elements']:
        if e['decision'].get('etat') == 'decide' or (pg['page'], e['i']) in D.vus:
            continue
        try:
            ok = traite(pg, e)
        except (KeyError, AssertionError, TypeError) as x:
            ok = False
            non.append(f"ERREUR {type(x).__name__} {x} {pg['page']} #{e['i']}")
        if not ok:
            non.append(f"{pg['page']} #{e['i']} {e['zone']} « {e['libelle']} » {e['cle']}")

D.ecrire(RACINE + 'parties/20b/decisions.json')
open(RACINE + 'parties/20b/outils/_non_decides.txt', 'w').write('\n'.join(non))
print(len(D.elements), 'décisions ;', len(non), 'non décidés')
