"""Écrit ../vague-b-ecarts.md : l'écart entre le relevé (recouvrements.tsv, carte, relevé de W30 lot 1) et les lots de la vague B,
avec les recouvrements. Lit generation.json (generer_vague_b.py), scan-vague-b.json (vb_scan.py), recouvrements.tsv,
vague-b-table.tsv, les lots WB*.json et ecrans_vague_b.py. N'écrit que ../vague-b-ecarts.md.
Lancer : python3 -I ecarts_vague_b.py (après generer_vague_b.py)."""
import collections
import csv
import json
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from ecrans_vague_b import NON_DESSINES  # noqa: E402

W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
V = W + 'travail/ecrans-vagues/'
LOTS = ['WBa', 'WBb', 'WBc', 'WBd', 'WBe', 'WBf', 'WBg', 'WBh', 'WBi', 'WBj']
FORT = ('formule', 'neuf', 'ppl20', 'moimeme', 'rien', 'trois_mois', 'trois_comptes', 'stock_fonction')

# Dernière décision de la vague, lue dans questions.md (Q35 et suivantes)
DERNIERE_Q = max(int(x) for x in re.findall(r'^## Q(\d+)\.', open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/questions.md', encoding='utf-8').read(), re.M))
gen = json.load(open(os.path.join(ICI, 'generation.json'), encoding='utf-8'))
scan = json.load(open(os.path.join(ICI, 'scan-vague-b.json'), encoding='utf-8'))
lots = {k: json.load(open(W + 'lots/%s.json' % k, encoding='utf-8')) for k in LOTS}
recouv = list(csv.DictReader(open(V + 'recouvrements.tsv', encoding='utf-8'), delimiter='\t'))
table = list(csv.DictReader(open(V + 'vague-b-table.tsv', encoding='utf-8'), delimiter='\t'))

vague = {}
for row in recouv:
    vague[row['page_vivante']] = row['vague']
    for x in (row['variantes_a_corriger'] + ';' + row['variantes_figees']).split(';'):
        if x.strip():
            vague.setdefault(x.strip(), row['vague'] + ' (variante)')
dans, figees = set(), set()
for d in lots.values():
    for e in d['pages_a_corriger']:
        dans.add(e['chemin'])
        figees.update(e.get('figees', []))
    for r in d['pages_a_retirer']:
        dans.add(r['chemin'])
sorties = {c for c, _ in gen['sorties']}
retirees_ailleurs = {}
for row in csv.DictReader(open(V + 'pages-retirees.tsv', encoding='utf-8'), delimiter='\t'):
    retirees_ailleurs.setdefault(row['page_retiree'], row['lots'])

L = []
L.append('# Vague B : écart entre le relevé et les lots')
L.append('')
L.append("Base : maquette au commit 28b7ae5c (vague A commitée), règles au commit a38cd995 (W30 lots 1, 1 bis et 2 bis). Ce fichier se refait par "
         "`vague-b-outils/ecarts_vague_b.py`, après `generer_vague_b.py`. Les décisions citées (Q35 à Q%d) sont dans `questions.md`." % DERNIERE_Q)
L.append('')
nb_b = sum(1 for r in recouv if r['vague'] == 'B')
sortes = collections.Counter(r['sorte'] for r in table)
L.append('## Chiffres')
L.append('')
L.append('| Mesure | Nombre |')
L.append('|---|---|')
L.append('| Pages vivantes de vague B dans `recouvrements.tsv` | %d |' % nb_b)
L.append('| Pages ajoutées à la vague B (Q42 ; index du module 23) | %d |' % sum(1 for e in gen['ecarts'] if e[0] == 'ajoutée'))
L.append('| Lignes de `vague-b-table.tsv` | %d |' % len(table))
for s_, k_ in sorted(sortes.items()):
    L.append('| … dont « %s » | %d |' % (s_, k_))
tot_v = sum(len([e for e in d['pages_a_corriger'] if e['sorte'] in ('page vivante', 'index')]) for d in lots.values())
tot_var = sum(len([e for e in d['pages_a_corriger'] if e['sorte'] == 'variante à corriger']) for d in lots.values())
tot_fig = sum(len(d['exclus']) for d in lots.values())
tot_ecr = sum(len(d['ecrans_nouveaux']) for d in lots.values())
L.append('| Pages vivantes et index dans les dix lots | %d |' % tot_v)
L.append('| Variantes à corriger | %d |' % tot_var)
L.append('| Variantes figées (exclus) | %d |' % tot_fig)
L.append('| Écrans nouveaux | %d |' % tot_ecr)
L.append('| Pages à retirer | %d |' % len(gen['retraits']))
L.append('| Liens à écrire dans la maquette cliquable (`lots/WB-liens.json`) | %d |' % len(json.load(open(W + 'lots/WB-liens.json', encoding='utf-8'))))
L.append('')

L.append('## Pages qui sortent de la vague B (Q41)')
L.append('')
L.append('| Page | Raison |')
L.append('|---|---|')
for c, r in gen['sorties']:
    L.append('| `%s` | %s |' % (c, r))
L.append('')

L.append('## Page retirée (Q41)')
L.append('')
for r in gen['retraits']:
    L.append('- `%s` (%s) : %s. Documents qui la nomment :' % (r['chemin'], r['lot'], r['raison']))
    for dn in r.get('documents_qui_la_nomment', []):
        L.append('  - `%s` l. %s : %s' % (dn['document'], ', '.join(str(x) for x in dn.get('lignes', [])), dn.get('consigne', '')))
L.append('')

L.append('## Pages ajoutées, non retenues, contradictions ôtées')
L.append('')
L.append('| Sorte | Page | Raison |')
L.append('|---|---|---|')
for e in gen['ecarts']:
    if e[0] != 'sortie':
        L.append('| %s | `%s` | %s |' % (e[0], e[1], e[2]))
L.append('')

L.append('## Écarts entre le relevé, la carte et les règles du commit a38cd995')
L.append('')
L.append('Chaque fois, les lots suivent la règle ; la décision est dans `questions.md`.')
L.append('')
L.append("- **Texte de la bulle (Q38).** Le relevé de W30 donnait « Paiement d'une facture par lien : 0,20 € HT par paiement, en plus des frais "
         "de Stripe ». Les lots prennent le texte de `commission-paiement-en-ligne.md` l. 28 : « Chaque paiement réussi par un lien : 0,22 € TTC "
         "pour PILIQI, en plus des frais de Stripe. » La porte refuse le texte du relevé.")
L.append("- **Consignes de la carte corrigées (Q36).** Neuf fonctions, 102,00 € ramenés à 79,00 € (−23,00 €), « Ajouter des fonctions », "
         "« Place des fichiers déposés » et « Paiement par lien » vendu comme une fonction sont corrigés avant d'entrer dans les lots "
         "(huit fonctions, 82,00 € ramenés à 79,00 €, −3,00 €) ; une consigne encore périmée après correction n'est pas reprise.")
L.append("- **Pages N24.9 de retour de l'encaissement (Q41).** La carte demandait « le montant de 270,00 € devient le reste dû » sur six pages "
         "N24.9 ; quatre ne montrent aucun montant et sortent de la vague.")
L.append("- **E-mails de l'impayé et de la facture (Q36).** EM24.2 à EM24.7 gardent leur société (Mobile Express, Atelier Morel) avec les "
         "montants recalculés de la carte ; EM24.1 porte 320,12 € TTC, la facture de novembre de Mobile Express recalculée.")
L.append("- **Hôtel des Tilleuls (Q36).** Payée à l'année (805,80 €, plafond compris), elle n'a pas de ligne mensuelle « −3,00 € ».")
L.append("- **EI Studio Marchal (Q36).** Société des données fixes de la maquette, gardée pour les écrans C02 et C25 ; « Paiement par lien » "
         "n'est plus une de ses fonctions.")
L.append("- **Place des documents (Q40).** 812 Mo devient 819,2 Mo, exactement 80 % de 1 Go.")
L.append("- **Comptes compris et plafond (Q45).** « 3 comptes et 20 factures compris » devient « 1 compte en plus de celui du propriétaire » ; "
         "Mobile Express sans « Devis en ligne » paie 74,00 €, « 5,00 € de moins », et non « 0 € de moins ».")
L.append("- **Logistique Rivage (Q37).** Forfait propre, commission à 0 €, avec les textes de la règle pour ce prix.")
L.append("- **Commissions de novembre 2027 (Q39).** Données fixes calculées à 0,22 € TTC retenus par paiement, HT et TVA de chaque "
         "taux tirés de la retenue (`commission-paiement-en-ligne.md` l. 22 à l. 24 ; `vague-b-outils/calculs-vague-b.json`).")
L.append("- **N22.2, page de l'API (Q2).** Son menu du propriétaire n'a pas « Caisse » en tête, mais la page de l'API refusée "
         "(`api-et-webhooks.md` l. 16) ne se redessine dans aucune vague.")
L.append("- **Vérification du tour 1 (`reponses-vague-b-1.md`, Q54 à Q62).** Le prix fictif annoncé fait 258,00 € HT (plafond porté à "
         "84 €, calcul complet) ; l'Hôtel des Tilleuls et l'Atelier Morel ont leurs propres cas et leur place des documents ; chaque "
         "versement de Stripe porte la commission de PILIQI retenue, prise sur les frais d'avant (cas VERS-*) ; la fiche de l'éditeur "
         "ne montre aucun prix ; chaque citation morte d'une bande a sa citation juste ; trois écrans nouveaux (retrait de « Stockage », "
         "retrait de « Votre comptable », fin de « Stockage »).")
L.append("- **Commission à 0,22 € TTC (W30 lot 1 bis, commit a38cd995).** Les lots suivent les règles a38cd995 : 0,22 € TTC "
         "retenus par Stripe sur chaque paiement réussi par un lien, la même somme dans tous les territoires, rien n'est jamais rendu ; la "
         "facture du mois tire son HT et sa TVA de ce que Stripe a retenu et dit « Retenu par Stripe », déjà payée. Les écrans du trop "
         "retenu (W30-TROP-RETENU, W30-NOTE-A-DEUX) et de la remise d'une hausse du taux (W30-PDF-HAUSSE-TAUX) sont retirés ; l'avoir d'une "
         "commission remboursée par l'éditeur chez Stripe a son PDF (W30-PDF-AVOIR-COMMISSION) et son geste à deux opérateurs "
         "(W30-AVOIR-A-DEUX), et « À traiter » montre le remboursement (`commission-paiement-en-ligne.md` l. 30 et l. 38 ; questions.md "
         "Q73).")
L.append("- **Citations vivantes mais voisines.** La porte refuse les citations mortes, pas une citation vivante qui vise une ligne "
         "voisine de son sujet (par exemple `abonnements-formules.md` l. 49 et l. 57, `charges-et-tva.md` l. 12, 19, 36, 45 et 56 dans "
         "la bande de WBj-C3) : elles restent telles quelles dans ce tour.")
L.append("- **Versements de Stripe hors de la vague B.** Q56 ne vaut que pour la vague B ; une page de la vague C qui montre un des "
         "versements VERS-* se corrige en vague C, et doit alors prendre le même cas pour rester d'accord avec la vague B.")
L.append('')

L.append('## Pages hors des lots qui portent encore une marque de la carte, de W30 ou de W29')
L.append('')
L.append("Balayage de toute la maquette (`vague-b-outils/scan-vague-b.json`), hors pages `depart-*`, pages des lots, pages sorties et "
         "variantes figées. Marques : « formule », « neuf fonctions », « Paiement par lien » à 20 €, « moi-même ici », « ne prend rien », "
         "« trois mois offerts », « 3 comptes », « « Stock » », et menu d'un propriétaire sans « Caisse » en tête de « Ventes ».")
L.append('')
RAISONS = {
    'C': "vague C (cabinet ou expert-comptable déclaré) : se dessine une seule fois, en vague C, avec ses changements de la vague B (Q44)",
    'C (variante)': "variante d'une page de vague C : suit sa page vivante, en vague C (Q44)",
    'A (variante)': "variante de la vague A, figée par elle (texte visible différent de sa page vivante) : ne se touche pas",
}
FAUX = {
    'trois_comptes': "faux positif : « 3 comptes » y compte les comptes d'un établissement ou d'une société, pas les comptes compris du forfait",
    'formule': "faux positif : « formule » y désigne une formule à prix unique ou une formule de tableur, pas une formule d'abonnement",
}
CABINET = "espace du cabinet (« Propriétaire du cabinet ») : vague C, même si `recouvrements.tsv` ne la range pas (Q44)"
groupes = collections.defaultdict(list)
for c, a in sorted(scan.items()):
    b = os.path.basename(c)
    if b.startswith('depart-') or c.startswith('essai-') or c.startswith('maquette/') or c in dans or c in sorties or c in figees:
        continue
    f = [k for k in FORT if k in a['marques']]
    mc = bool(a['proprietaire'] and a['menu_sans_caisse'])
    if not f and not mc:
        continue
    vg = vague.get(c, '-')
    if c == 'images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html':
        raison = "page de l'API refusée (`api-et-webhooks.md` l. 16) : ne se redessine dans aucune vague (Q2)"
    elif c in retirees_ailleurs:
        raison = ("page qu'un autre lot retire (`pages-retirees.tsv` : W28 pour PR6, W30 lot 2 pour les six fenêtres N24.1 de Cabinet "
                  "Exemple) : le retrait l'emporte, elle ne se redessine pas (Q6)")
    elif 'Espace du cabinet' in a['compte_tete'] or 'cabinet' in b and 'Propriétaire du cabi' in a['compte_tete']:
        raison = CABINET
    elif vg in RAISONS:
        raison = RAISONS[vg]
    elif f and set(f) <= set(FAUX) and not mc:
        raison = ' ; '.join(FAUX[k] for k in f)
    else:
        raison = 'à relire'
    ctx = []
    for k in f:
        ctx.append('%s : « %s »' % (k, a['marques'][k][0][:110]))
    if mc:
        ctx.append('menu du propriétaire sans « Caisse » en tête de « Ventes »')
    groupes[raison].append((c, vg, ' ; '.join(ctx)))
a_relire = 0
for raison in sorted(groupes, key=lambda r: (r == 'à relire', r)):
    L.append('### %s (%d)' % (raison[0].upper() + raison[1:], len(groupes[raison])))
    L.append('')
    L.append('| Page | Vague dans `recouvrements.tsv` | Ce qui y est |')
    L.append('|---|---|---|')
    for c, vg, ctx in groupes[raison]:
        L.append('| `%s` | %s | %s |' % (c, vg, ctx.replace('|', '/')))
        if raison == 'à relire':
            a_relire += 1
    L.append('')
L.append('Pages « à relire » : %d.' % a_relire)
L.append('')

L.append('## Écrans de la carte et de W30 qui ne se dessinent pas (Q43)')
L.append('')
L.append('| Écran | Raison |')
L.append('|---|---|')
for k, r in NON_DESSINES.items():
    L.append('| %s | %s |' % (k, r))
L.append('')

L.append('## Écrans nouveaux sans lien dans `lots/WB-liens.json`')
L.append('')
L.append("Ils s'ouvrent par un état, une adresse ou un autre écran nouveau : leur lien s'écrit dans la maquette cliquable après le dessin, "
         "quand la page qui les ouvre existe.")
L.append('')
L.append('| Lot | Écran | Raison |')
L.append('|---|---|---|')
for lot, ident, r in gen.get('ecrans_sans_lien', []):
    L.append('| %s | %s | %s |' % (lot, ident, r))
L.append('')

L.append('## Citations mortes laissées à la vague C')
L.append('')
L.append("SP6 (page publique des cabinets) et SP8 (page publique des abonnements, avec la bulle de « Paiement par lien ») citent dans leur "
         "bande « developpement.md l. 35 », ligne vide au commit a38cd995 (la règle est à la l. 36) ; elles sont de vague C (W28, cabinets) "
         "et se corrigent là, avec leurs changements de la vague B (Q44).")
L.append('')

open(V + 'vague-b-ecarts.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('vague-b-ecarts.md : %d lignes, %d page(s) à relire' % (len(L), a_relire))
