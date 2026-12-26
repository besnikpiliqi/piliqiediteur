"""Génère parties/09-exemples/decisions.json à partir de inventaire.json (clés et libellés recopiés de l'inventaire)."""
import json, re, fnmatch, sys, os
RACINE = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/09-exemples'
inv = json.load(open(RACINE + '/inventaire.json'))
PAGES = {p['page']: p for p in inv['pages']}
CLES = {}
for p in inv['pages']:
    for e in p['elements']:
        CLES.setdefault(e['cle'], []).append((p['page'], e))

regles, elements = [], []


def cle_de(debut):
    """Clé exacte de l'inventaire commençant par `debut` (ou `debut` tel quel s'il contient « * »)."""
    if '*' in debut or debut in CLES:
        return debut
    c = [k for k in CLES if k.startswith(debut)]
    if len(c) != 1:
        raise SystemExit('clé ambiguë ou inconnue : %r -> %r' % (debut, c[:5]))
    return c[0]


def R(debut, decision, raison, pages=None, **kw):
    r = {'cle': cle_de(debut), 'decision': decision, 'raison': raison}
    if pages:
        r['pages'] = pages
    r.update(kw)
    regles.append(r)


def P(debut, cible, raison, pages=None, **kw):
    R(debut, 'page', raison, pages, cible=cible, **kw)


def H(debut, cible_hors, raison, pages=None):
    R(debut, 'hors', raison, pages, cible_hors=cible_hors)


def D(debut, ecran, raison, pages=None):
    R(debut, 'a_dessiner', raison, pages, ecran=ecran)


def A(debut, raison, pages=None):
    R(debut, 'affichage', raison, pages)


def el(page, i, decision, raison, **kw):
    e = [x for x in PAGES[page]['elements'] if x['i'] == i][0]
    d = {'page': page, 'index': i, 'libelle': e['libelle'], 'decision': decision, 'raison': raison}
    d.update(kw)
    elements.append(d)


def els(page, motif, decision, raison, **kw):
    """Tous les éléments à décider de la page dont le libellé correspond au motif (regex)."""
    n = 0
    for e in PAGES[page]['elements']:
        if e['decision']['etat'] != 'decide' and re.search(motif, e['libelle']) and not e['cle'].startswith('menu|'):
            el(page, e['i'], decision, raison, **kw)
            n += 1
    if not n:
        raise SystemExit('aucun élément %r sur %s' % (motif, page))
    return n



# ================================================================ ENSEMBLES
FICHES = {  # fiche de la facture reçue -> charge née d'elle (ou None)
    'X9.1-facture-recue-loyer': 'X9.1-charge-loyer',
    'X9.2-facture-recue-electricite': 'X9.2-charge-electricite',
    'X9.2-facture-recue-electricite-en-litige': None,
    'X9.3-facture-recue-telephone': 'X9.3-charge-telephone',
    'X9.4-facture-recue-honoraires': 'X9.4-charge-honoraires',
    'X9.5-facture-recue-gazole': 'X9.5-charge-gazole',
    'X9.6-facture-recue-hotel': 'X9.6-charge-hotel',
    'X9.7-facture-recue-fournitures': 'X9.7-charge-fournitures',
    'X9.7-facture-recue-fournitures-doublon': None,
    'X9.8-facture-recue-sous-traitance': 'X9.8-charge-sous-traitance',
    'X9.9-facture-recue-transport': None,
    'X9.10-facture-recue-cadeaux': 'X9.10-charge-cadeaux',
}
CHARGES = {c: f for f, c in FICHES.items() if c}   # charge -> fiche de la facture reçue
LISTE = 'X9.0-factures-recues-exemples'
FR = list(FICHES) + ['X9.7-refuser-doublon']
GC = list(CHARGES)

# ================================================================ MENUS (même compte, règle 7) : pages de charge
H('menu|SH*|comptabilité', '11:E11.6-comptabilite-tenue-dans-piliqi', 'écran « Comptabilité » de la société (même compte), partie 11', GC)
R('menu|SH*|cabinet comptable', 'a_dessiner', 'écran « Cabinet comptable » de la société du propriétaire : aucune page de ce compte (il n’existe que pour d’autres comptes, parties 13 et 17) ; un lien de menu ne change pas de compte', GC,
  ecran='Cabinet comptable de la société vu par le propriétaire')
R('menu|SH*|mission et honoraires', 'a_dessiner', 'écran « Mission et honoraires » de la société du propriétaire : aucune page de ce compte (il n’existe que pour d’autres comptes, partie 17) ; un lien de menu ne change pas de compte', GC,
  ecran='Mission et honoraires de la société vu par le propriétaire')

# ================================================================ LISTE DES FACTURES REÇUES (X9.0)
H('contenu|nouvelle facture d’achat n|', '04:E4.11-nouvelle-facture-d-achat-fournisseur', 'écran « Nouvelle facture d’achat » : choix du fournisseur, partie 4', [LISTE])
for lib in ['à traiter à importer', 'importées en charge', 'refusées ou en litige']:
    A('contenu|' + lib + '*', 'filtre de la liste par état : geste d’affichage, aucun appel au serveur', [LISTE])
for lib in ['numéro ↕', 'fournisseur ↕', 'statut ↕', 'ce qui en est né ↕', 'net à payer ↕', 'reçue le ↕']:
    A('contenu|' + lib + '|', 'tri d’une colonne : geste d’affichage, aucun appel au serveur', [LISTE])
LIGNES = [(43, 'X9.10-facture-recue-cadeaux'), (44, 'X9.5-facture-recue-gazole'), (45, 'X9.2-facture-recue-electricite-en-litige'),
          (46, 'X9.1-facture-recue-loyer'), (47, 'X9.9-facture-recue-transport'), (48, 'X9.6-facture-recue-hotel'),
          (49, 'X9.7-facture-recue-fournitures-doublon'), (50, 'X9.4-facture-recue-honoraires'), (51, 'X9.7-facture-recue-fournitures'),
          (52, 'X9.2-facture-recue-electricite'), (53, 'X9.3-facture-recue-telephone')]
for i, c in LIGNES:
    el(LISTE, i, 'page', 'ligne de la liste : la fiche de cette facture reçue (même compte)', cible=c)

# ================================================================ FICHES DES FACTURES REÇUES
P('contenu|factures d’achat|', LISTE, 'fil d’Ariane : la liste des factures d’achat, onglet « Reçues » (même compte)', FR)
P('contenu|reçues|', LISTE, 'fil d’Ariane ou onglet « Reçues » : la liste des factures reçues (même compte)', FR)
for fiche, charge in FICHES.items():
    if charge:
        P('contenu|importer en charge|', charge, 'la charge « À valider » née de cette facture (même compte)', [fiche])
P('contenu|importer en charge|', 'X9.7-charge-fournitures', 'la charge née de cette facture (même compte) : la fenêtre « Refuser » est ouverte sur la fiche de la première réception', ['X9.7-refuser-doublon'])
P('contenu|importer en charge|', 'X9.1-charge-loyer', 'la facture de transport s’importe en charge comme une autre facture de frais : même écran, autre exemple (même compte)', ['X9.9-facture-recue-transport'], au_plus_proche=True)
P('contenu|refuser|', 'X9.7-refuser-doublon', 'fenêtre « Refuser » avec son motif (même compte)', ['X9.7-facture-recue-fournitures', 'X9.7-refuser-doublon'])
P('contenu|refuser|', 'X9.7-refuser-doublon', 'même fenêtre « Refuser », avec les données d’une autre facture (même compte)', FR, au_plus_proche=True)
H('contenu|contester|', '09:N9.4-contester-la-facture', 'fenêtre « Contester la facture » d’une facture reçue, partie 9 (même compte, même écran)', FR)
H('contenu|télécharger|', '12:F12.9-facture-pdf', 'téléchargement du PDF de la facture reçue : l’écran du PDF, partie 12', FR)
P('contenu|rattacher à une facture d’achat|', 'X9.9-achat-rattache-transport', 'la facture d’achat avec les frais d’approche rattachés (même compte)', ['X9.9-facture-recue-transport'])
P('contenu|charge à valider · fournitures · imprimerie rapide · ir--|', 'X9.7-charge-fournitures', 'la charge née de la facture (même compte)', ['X9.7-facture-recue-fournitures'])
P('fenetre|fermer|', 'X9.7-facture-recue-fournitures', 'fermer la fenêtre « Refuser » : la fiche dessous', ['X9.7-refuser-doublon'])
P('fenetre|annuler|', 'X9.7-facture-recue-fournitures', 'annuler la fenêtre « Refuser » : la fiche dessous', ['X9.7-refuser-doublon'])
P('fenetre|refuser la facture|', 'X9.7-facture-recue-fournitures-doublon', 'refus confirmé : la copie en doublon, refusée (même compte)', ['X9.7-refuser-doublon'])

# ================================================================ FACTURE D'ACHAT AVEC FRAIS RATTACHÉS
P('contenu|factures d’achat|go', LISTE, 'fil d’Ariane : la liste des factures d’achat (même compte, autre onglet, « Reçues »)', ['X9.9-achat-rattache-transport'], au_plus_proche=True)
H('contenu|créer un avoir fournisseur|avfnew', '05:N5.3-avoir-recherche', 'fenêtre « Nouvel avoir fournisseur » : choisir la facture, partie 5', ['X9.9-achat-rattache-transport'])
H('contenu|retourner ce produit|avfnew', '05:N5.3-avoir-avec-retour', 'fenêtre « Nouvel avoir fournisseur » avec retour du produit, partie 5', ['X9.9-achat-rattache-transport'])

# ================================================================ CHARGES À VALIDER (fenêtre « Charge à valider » sur « Charges »)
H('contenu|télécharger|chetat', '11:E11.4-telecharger-les-documents-de-la-societe', 'état des charges à télécharger : l’écran « Télécharger les documents » de la société, partie 11', GC)
H('contenu|types de charge|chtypes', '14:F14.9-types-de-charge-montres-au-comptable', 'types de charge de la société, partie 14', GC)
D('contenu|ajouter un type|chtyadd', 'Fenêtre « Ajouter un type de charge »', 'aucune page ne montre cette fenêtre', GC)
D('contenu|supprimer un type|chtydel', 'Confirmation « Supprimer un type de charge »', 'aucune page ne montre cette confirmation', GC)
H('contenu|ajouter une charge|chadd', '04:E4.12-charges-fournisseur-de-la-societe', 'fenêtre « Ajouter une charge » de la société, partie 4', GC)
H('contenu|✓|chcase', '10:E10.1-charges-entete-et-tva-du-mois', 'case validée : « un clic ouvre ses charges, une par ligne » : l’écran « Charges » de la société, partie 10', GC)
H('contenu|·|chadd', '04:E4.12-charges-fournisseur-de-la-societe', 'case vide : « un clic ajoute une charge de ce type et de ce mois » : fenêtre « Ajouter une charge », partie 4', GC)
H('contenu|·|', '04:E4.12-charges-fournisseur-de-la-societe', 'case vide (sans geste dessiné) : « un clic ajoute une charge » : fenêtre « Ajouter une charge », partie 4', GC)
H('contenu|!|', '10:E10.1-charges-entete-et-tva-du-mois', 'case « à valider » : ses charges, une par ligne : l’écran « Charges » de la société, partie 10', GC)
for charge, fiche in CHARGES.items():
    P('contenu|voir la facture reçue|', fiche, 'la fiche de la facture reçue d’où vient la charge (même compte)', [charge])
    P('fenetre|facture reçue d’origine|', fiche, 'la fiche de la facture reçue d’où vient la charge (même compte)', [charge])
H('fenetre|fermer|', '10:E10.1-charges-entete-et-tva-du-mois', 'fermer la fenêtre de la charge : l’écran « Charges » de la société qui est dessous, partie 10', GC)

out = {'partie': '09-exemples', 'commencer': 'X9.0-factures-recues-exemples', 'regles': regles, 'elements': elements}
json.dump(out, open(RACINE + '/decisions.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(regles), 'règles,', len(elements), 'éléments')
