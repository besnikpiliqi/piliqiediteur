"""Règles de la société sans comptable, des graphiques, du guide et des six fenêtres. Passé une seule fois : --ecrit."""
import pathlib, sys
R = pathlib.Path('/home/user/piliqiediteur/.claude/rules'); E = '--ecrit' in sys.argv; T = {}
def lire(f):
    if f not in T: T[f] = (R / f).read_text(encoding='utf-8')
    return T[f]
def rem(f, a, b):
    s = lire(f); n = s.count(a)
    if n != 1: print('!!', f, n, a[:90]); return
    T[f] = s.replace(a, b)
def apres(f, debut, ligne):
    s = lire(f).split('\n'); k = [i for i, l in enumerate(s) if l.startswith(debut)]
    if len(k) != 1: print('!!', f, len(k), debut[:90]); return
    s.insert(k[0] + 1, ligne); T[f] = '\n'.join(s)
def avant(f, debut, ligne):
    s = lire(f).split('\n'); k = [i for i, l in enumerate(s) if l.startswith(debut)]
    if not k: print('!!', f, 0, debut[:90]); return
    s.insert(k[0], ligne); T[f] = '\n'.join(s)
M = '`images-module-1d/images-module-'

# --- 2035
f = 'commun/cloture-et-comptes-annuels.md'
apres(f, '    - [CCB23]', "  - [CCB62] Déclaration 2035 (décision de l'éditeur) : à la déclaration contrôlée, le propriétaire qui tient la comptabilité la prépare sur « Comptes annuels et liasse », depuis les écritures validées de l'exercice ; elle y tient lieu des comptes annuels et de la liasse, et l'étape 5 de la clôture est « Déclaration 2035 préparée ». PILIQI remplit les recettes encaissées, chaque dépense avec son compte, les amortissements (annexe 2035-B) et le bénéfice ; déficits reportables, réintégrations, plus-values et voiture au barème kilométrique se saisissent, ce dernier à la place des frais réels de la voiture pour toute l'année (BOI-BNC-BASE-40-60-40-20). Elle se prépare de nouveau tant que son dépôt n'est pas noté (CCB23) (cases saisies, étape et nouvelle préparation : décision de Claude).")
f = 'societe/cloture-de-l-exercice.md'
apres(f, '| Préparer la liasse |', "| Préparer la 2035 | N11.21 | Prépare la déclaration 2035 depuis les écritures validées, chaque case avec ses comptes. | `comptes_annuels`, `valeurs_declaration` | CCB62 |\n| Enregistrer les cases | N11.21 | Enregistre les cases que PILIQI ne sait pas remplir et recalcule le bénéfice. | `valeurs_declaration` | CCB62 |\n| Enregistrer le dépôt (2035) | N11.21 | Note le dépôt fait hors de PILIQI, avec son accusé : l’échéance devient « faite ». | `echeances`, `fichiers_en_controle_societe` | CCB23, CCB62 |")
avant(f, '- Passer à la clôture', '- Noter le dépôt')
apres(f, '| N11.17 |', f"| N11.21 | {M}11-N11.21-declaration-2035-a-preparer`, {M}11-N11.21-declaration-2035-preparee` | Comptes annuels et liasse ; Déclaration 2035 des revenus 2027 ; Rubriques de la 2035 et de ses annexes ; Cases à saisir |")
rem(f, 'comptes annuels et liasse, clôture et à-nouveaux ;', 'comptes annuels et liasse, déclaration 2035 à la déclaration contrôlée, clôture et à-nouveaux ;')

# --- modèles d'écritures
f = 'societe/ecritures.md'
apres(f, '| Ouvrir ce compte |', "| Enregistrer le modèle | N11.23 | Crée ou change un modèle d’écriture de la société, dans une nouvelle version. | `modeles_ecriture` | CPT81, MET23 |\n| Désactiver (modèle) | N11.23 | Retire le modèle des choix, sans le supprimer. | `modeles_ecriture` | CPT81, MET18 |\n| Réactiver (modèle) | N11.23 | Remet le modèle dans les choix. | `modeles_ecriture` | CPT81, MET18 |\n| Créer le brouillard | N11.23 | Crée le brouillard d’après le modèle choisi. | `ecritures`, `lignes_ecriture`, `comptes` | CPT81, MET24, CPT27 |")
apres(f, '- Saisir une écriture', "- Depuis un modèle\n- Modèles d’écritures\n- Nouveau modèle\n- Utiliser\n- Changer")
apres(f, '| N11.3 |', f"| N11.23 | {M}11-N11.23-modeles-d-ecritures`, {M}11-N11.23-ecriture-depuis-un-modele` | Modèles d’écritures ; Les modèles de la société ; Écriture depuis un modèle |")
rem(f, '## Règles\n\n', "## Règles\n\n### Comptabilité de la société\n\n- [CPT81] Modèles d'écritures de la société (décision de l'éditeur) : sur « Modèles d'écritures », ouverte depuis « Écritures », le propriétaire qui tient la comptabilité crée, change, désactive et réactive ses modèles, et « Depuis un modèle » en fait un brouillard ; ils suivent MET18 à MET20 et MET23 à MET25, avec le plan de comptes et le journal d'audit de la société. Dans un cabinet, ce sont ceux de « Méthodes du cabinet ». L'expert-comptable de la société ne les voit pas (cabinet et comptable : décision de Claude).\n\n")
rem(f, "aperçu du livre-journal en PDF et livre-journal", "modèles d'écritures, aperçu du livre-journal en PDF et livre-journal")

# --- règles de banque
f = 'commun/banque-et-rapprochement.md'
apres(f, '    - [CCB70]', "    - [CCB72] Règles d'affectation de la société (décision de l'éditeur) : sur « Règles d'affectation », ouverte depuis « Banque », le propriétaire qui tient la comptabilité règle les siennes ; elles suivent MET18 à MET20 et MET27 à MET30, avec le plan de comptes et le journal d'audit de la société, et ne proposent ni un compte auxiliaire, ni un compte de TVA déductible ou collectée (`4456…`, `4457…`). Dans un cabinet, ce sont celles de « Méthodes du cabinet ». L'expert-comptable de la société ne les voit pas (comptes refusés, cabinet et comptable : décision de Claude).")
f = 'societe/banque.md'
apres(f, '| Arrêter l’état', "| Enregistrer la règle | N11.24 | Crée ou change une règle d’affectation de la société, dans une nouvelle version. | `regles_affectation` | CCB72, MET27 |\n| Monter | N11.24 | Fait monter la règle d’un rang. | `regles_affectation` | CCB72, MET20 |\n| Descendre | N11.24 | Fait descendre la règle d’un rang. | `regles_affectation` | CCB72, MET20 |\n| Désactiver (règle) | N11.24 | Retire la règle des propositions, sans la supprimer. | `regles_affectation` | CCB72, MET18 |\n| Réactiver (règle) | N11.24 | Remet la règle dans les propositions. | `regles_affectation` | CCB72, MET18 |\n| Valider (proposition) | N11.7 | Valide le compte proposé par une règle : crée l’écriture de l’opération. | `operations_bancaires`, `ecritures`, `lignes_ecriture`, `soldes_comptes_jour`, `lignes_a_lettrer` | CCB72, MET30 |")
apres(f, '- Importer un relevé', "- Règles d’affectation\n- Nouvelle règle\n- Changer")
apres(f, '| N11.1 |', f"| N11.24 | {M}11-N11.24-regles-de-banque` | Règles d’affectation ; Les règles de la société |")

# --- éditions
f = 'societe/grand-livre-et-balance.md'
rem(f, 'Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.', "### Comptabilité de la société\n\n- [CPT82] « Éditions », ouverte depuis « Balance » (décision de l'éditeur) : livre-journal, centralisateur mensuel, grand livre, balance et balance âgée des clients et des fournisseurs, sur une période de l'exercice, en PDF et en tableur, à qui lit la balance. La balance âgée range le restant dû de chaque tiers par jours de retard depuis l'échéance (à échoir, 1 à 30, 31 à 60, 61 à 90, plus de 90 jours), ses totaux égaux aux soldes de `411` et de `401` de la balance ; chaque édition s'inscrit au journal d'audit de la société et ne crée aucune écriture (détails : décision de Claude).")
apres(f, '- Télécharger (PDF)', "- Éditions\n- PDF\n- Tableur")
apres(f, '| N11.17 |', f"| N11.25 | {M}11-N11.25-editions` | Éditions de la société ; Balance âgée au 03/12/2027 ; Clients (411) ; Fournisseurs (401) |")

# --- Pièces
f = 'societe/tenue-de-l-exercice.md'
s = lire(f)
rem(f, "[CPT23] La page « Pièces » de la comptabilité ne montre, à qui la tient, que les pièces qui attendent un geste : justificatifs déposés, factures électroniques reçues pas encore importées (frais, matières premières), pièces des partages que son rôle lit ;", "[CPT23] La page « Pièces » de la comptabilité ne montre, à qui la tient, que les pièces qui attendent un geste : factures électroniques reçues pas encore importées (frais, matières premières), écarts de comptage des caisses (CPT59) et, avec un expert-comptable, justificatifs déposés et pièces des partages que son rôle lit ;")
rem(f, "ou se classe avec un motif écrit, ou fait une question ;", "ou se classe avec un motif écrit, ou fait une question à la société, geste du seul comptable ;")
rem(f, "c'est la même page, dans le dossier, pour l'expert-comptable déclaré et pour le cabinet lié (décision de Claude, option recommandée).", "c'est la même page dans l'espace de la société, pour le propriétaire qui tient la comptabilité (décision de l'éditeur), et dans le dossier, pour l'expert-comptable déclaré et pour le cabinet lié (décision de Claude, option recommandée).")
T['societe/pieces.md'] = '''---
paths:
  - "app/Domain/Comptabilite/**/PieceAComptabiliser*"
  - "app/Filament/Societe/**/Pieces*"
  - "tests/**/PiecesSociete*"
  - "tests/Browser/Societe/Pieces*"
---

# Pièces

Pièces de la comptabilité qui attendent un geste du propriétaire qui la tient : factures électroniques reçues pas encore importées, écarts de comptage des caisses et, avec un expert-comptable, justificatifs déposés ; l'onglet « Pièces » du dossier est à cabinet/pieces.

## Boutons qui l’ouvrent

- « Pièces » (entrée de menu) : Propriétaire qui tient la comptabilité de la société (« Tenue dans PILIQI »)

## Boutons qui enregistrent

| Bouton | Écrans | Ce qu’il fait | Tables écrites | Règles |
| --- | --- | --- | --- | --- |
| Créer une charge | N11.22 | Crée la charge de la pièce avec ses lignes et son écriture. | `charges`, `pieces_de_charge`, `lignes_de_charge`, `pieces_deposees`, `transmissions_pdp` | CPT23, FEL45 |
| Joindre la pièce | N11.22 | Joint la pièce à l’écriture ou à l’opération de banque choisie. | `ecritures`, `operations_bancaires`, `pieces_deposees` | CPT23, CCB36 |
| Classer | N11.22 | Classe la pièce sans écriture, avec un motif écrit. | `pieces_deposees`, `transmissions_pdp` | CPT23 |
| Enregistrer au brouillard | N11.22 | Enregistre l’écriture de l’écart de comptage, sa pièce le comptage. | `ecritures`, `lignes_ecriture` | CPT59, CPT27 |

### Sans effet

- Joindre à une écriture
- Joindre à une opération de banque
- Classer sans écriture
- Saisir l’écriture
- Voir les écritures

## Écrans

| Écran | Pages de la maquette | Ce qu’il montre |
| --- | --- | --- |
| N11.22 | `images-module-1d/images-module-11-N11.22-pieces-de-la-comptabilite` | Pièces ; Pièces du mois ; Pièces à traiter ; Pièce sélectionnée ; Écriture de la charge |

## Boutons qui ouvrent

- « À traiter 4 » (N11.22)
- « Classées 6 » (N11.22)
- « Toutes 10 » (N11.22)

## Mène à

- `societe/banque` : « Joindre à une opération de banque »
- `societe/charges` : « Créer une charge »
- `societe/ecritures` : « Voir les écritures », « Saisir l’écriture », « Joindre à une écriture »

## Tables

- Aucune à elle.

## Lot

- L102

## Fichiers communs

- `commun/isolation`, `commun/isolation-espace-de-la-societe`, `commun/developpement-et-securite`, `commun/ecrans-et-gestes`, `commun/emails-audit-et-fichiers`, `commun/conservation`, `commun/vitesse-et-tables-de-totaux`, `commun/outillage`, `commun/demandes-repetees`, `commun/ecritures-comptables`, `commun/banque-et-rapprochement`, `commun/facture-electronique`, `commun/fichiers-recus-et-place`, `commun/fonctions-de-la-societe`, `commun/organisation`, `commun/tables-de-la-base`, `commun/securite-de-la-base`

## Règles

Cette partie n’a aucune règle à elle seule : elle suit celles de ses fichiers communs et celles que citent ses boutons.
'''
T['../parties.md'] = (R / '../parties.md').read_text(encoding='utf-8')
apres('../parties.md', '- `societe/parametres-fiscaux`', '- `societe/pieces` · Pièces')
rem('commun/ecrans-et-gestes.md', "« Stock et occasions » suit « Fournisseurs » pour qui la lit (menu :", "« Pièces » suit « Tenue de l'exercice » pour le propriétaire qui tient la comptabilité ; « Stock et occasions » suit « Fournisseurs » pour qui la lit (menu :")

# --- méthodes du cabinet, demandes répétées
f = 'commun/methodes-du-cabinet.md'
rem(f, "sont des tables du cabinet (`BelongsToSociete` sur le cabinet), contrôlées", "sont des tables du cabinet (`BelongsToSociete` sur le cabinet), les deux premières de niveau Société, une société y ayant aussi les siens (CPT81, CCB72), contrôlées")
rem('commun/demandes-repetees.md', "la désactivation et la réactivation d'une méthode du cabinet ou d'une règle d'affectation d'un dossier", "la désactivation et la réactivation d'une méthode du cabinet, d'une règle d'affectation d'un dossier, ou d'un modèle d'écriture ou d'une règle d'affectation de la société")

# --- graphiques, guide, six fenêtres
rem('etablissement/tableau-de-bord.md', f"{M}11-E11.1-tableau-de-bord-graphiques` |", f"{M}11-E11.1-tableau-de-bord-graphiques`, {M}11-E11.1-graphiques-par-trimestre`, {M}11-E11.1-graphiques-par-annee`, {M}11-E11.1-graphiques-ecart-et-tendance`, {M}11-E11.1-graphiques-detail-d-un-mois` |")
rem('commun/aide-du-logiciel.md', f"{M}26-N26.23-aide-societe-recherche` |", f"{M}26-N26.23-aide-societe-recherche`, {M}26-N26.23-guide-comptabilite`, {M}26-N26.23-guide-ajouter-une-charge`, {M}26-N26.23-guide-recherche-d-un-champ` |")
rem('societe/comptes.md', f"{M}21-E21.2-fiche-compte-dirigeant-non-salarie` |", f"{M}21-E21.2-fiche-compte-dirigeant-non-salarie`, {M}21-E21.2-fenetre-reactiver-un-compte`, {M}21-E21.2-fenetre-reintegrer-un-compte` |")
rem('cabinet/foyer-fiscal.md', "`images-module-18/N18.7-notes-foyer-fiscal-cours-modification-apres` |", f"`images-module-18/N18.7-notes-foyer-fiscal-cours-modification-apres`, {M}18-N18.7-fenetre-ajouter-un-membre-au-foyer`, {M}18-N18.7-fenetre-changer-le-role-dans-le-foyer`, {M}18-N18.7-fenetre-retirer-un-membre-du-foyer` |")
rem('editeur/connexion.md', f"{M}26-N26.21-fenetre-ajouter-une-cle-de-securite`,", f"{M}26-N26.21-fenetre-ajouter-une-cle-de-securite`, {M}26-N26.21-fenetre-retirer-une-cle-de-securite`,")
for f, s in T.items():
    if E: (R / f).write_text(s, encoding='utf-8')
print(len(T), 'fichiers', 'écrits' if E else 'à écrire')
