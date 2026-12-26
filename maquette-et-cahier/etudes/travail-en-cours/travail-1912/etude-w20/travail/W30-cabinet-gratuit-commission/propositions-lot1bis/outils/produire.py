import json, os, sys, collections
racine = '/tmp/claude-0/s/776445562285/scratchpad/regles-w30/'
ici = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot1bis/'
lot2 = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W30-cabinet-gratuit-commission/propositions-lot2/proposition.json'

def chemin(n):
    return n if n in ('CLAUDE.md', '.claude/feuille-de-route.md') else '.claude/rules/' + n

verdicts = json.load(open(ici + 'outils/verdicts.json', encoding='utf-8'))
textes = {}
def lignes(f):
    if f not in textes:
        textes[f] = open(racine + f, encoding='utf-8').read()
    return textes[f].split('\n')

fort = ['trop retenu', 'trop_retenu', 'trop-retenu', 'application_fee', 'fr_', 'QW30', 'vous seront rendus', 'commissions_mois', 'commissions_paiement_en_ligne', 'ommission', '0,22', '0,217', '0,24 €', 'retenue par Stripe', 'retenu par Stripe', 'Stripe retient', 'Stripe retenant', 'W30-', 'remboursement de PILIQI', 'remboursements de PILIQI', 'remboursement partiel']
larges = [json.loads(l) for l in open(ici + 'outils/occurrences-larges.jsonl', encoding='utf-8')]
ensemble_fort = set()
for r in larges:
    t = lignes(r['fichier'])[r['ligne'] - 1]
    if any(x in t for x in fort):
        ensemble_fort.add((r['fichier'], r['ligne']))

table = {}
for n, d in verdicts.items():
    f = chemin(n)
    for k, v in d.items():
        table[(f, int(k))] = v

erreurs = []
for cle in sorted(ensemble_fort):
    if cle not in table:
        erreurs.append('sans verdict : %s l. %d' % cle)
for (f, i), v in table.items():
    ls = lignes(f)
    if i < 1 or i > len(ls) or not ls[i - 1].strip():
        erreurs.append('ligne absente ou vide : %s l. %d' % (f, i))
    if v[0] not in ('à changer', 'dépend', 'reste juste', 'hors sujet'):
        erreurs.append('verdict inconnu : %s l. %d' % (f, i))
    if not v[3]:
        erreurs.append('sans raison : %s l. %d' % (f, i))
if erreurs:
    print('\n'.join(erreurs)); sys.exit(1)

l2 = json.load(open(lot2, encoding='utf-8'))
l2_cles = set((x['fichier'], x['ligne']) for x in l2 if isinstance(x['ligne'], int))
l2_fin = sorted(set(x['fichier'] for x in l2 if x['ligne'] == 'fin'))
chevauchent = sorted(c for c in table if c in l2_cles)

def debut(f, i, n=110):
    t = lignes(f)[i - 1].strip()
    return t if len(t) <= n else t[:n].rstrip() + '…'

ordre_v = {'à changer': 0, 'dépend': 1, 'reste juste': 2, 'hors sujet': 3}
cles = sorted(table, key=lambda c: (ordre_v[table[c][0]], c[0], c[1]))
nb = collections.Counter(v[0] for v in table.values())

# Tailles
touches = sorted(set(f for (f, i), v in table.items() if v[0] in ('à changer', 'dépend')))
tailles = {f: len(textes[f]) for f in touches}

def propre(s):
    return s.replace('\t', ' ').replace('\n', ' ')

with open(ici + 'releve-lignes.tsv', 'w', encoding='utf-8') as h:
    h.write('fichier\tligne\tverdict\tpoints\tmarques\tlongueur_ligne\tdebut_de_la_ligne\tce_qui_change_ou_raison\tlot2_meme_ligne\n')
    for c in cles:
        f, i = c
        v = table[c]
        h.write('\t'.join([f, str(i), v[0], v[1], v[2], str(len(lignes(f)[i - 1])), propre(debut(f, i)), propre(v[3]), 'oui' if c in l2_cles else '']) + '\n')

def bloc(titre, verdict, h):
    sel = [c for c in cles if table[c][0] == verdict]
    h.write('\n## %s (%d)\n' % (titre, len(sel)))
    courant = None
    for f, i in sel:
        if f != courant:
            h.write('\n### `%s`\n\n' % f)
            courant = f
        v = table[(f, i)]
        tete = '- **l. %d** · « %s »' % (i, debut(f, i, 90))
        if verdict in ('à changer', 'dépend'):
            extra = []
            if v[1]: extra.append(('point %s' if ',' not in v[1] else 'points %s') % v[1])
            if v[2]: extra.append('marques : %s' % v[2])
            h.write(tete + (' · ' + ' ; '.join(extra) if extra else '') + '\n')
            h.write('  - %s\n' % v[3])
        else:
            h.write(tete + ' : ' + v[3] + '\n')

marques = collections.OrderedDict()
for m in ('QW30-1', 'QW30-3', 'QW30-5'):
    marques[m] = []
for f in sorted(set(c[0] for c in table)):
    for i, t in enumerate(lignes(f), 1):
        for m in ('QW30-1', 'QW30-3', 'QW30-5'):
            import re
            if re.search(re.escape(m) + r'(?![0-9])', t):
                marques[m].append('%s l. %d' % (f.replace('.claude/rules/', ''), i))

larges_hors = [r for r in larges if (r['fichier'], r['ligne']) not in table]
with open(ici + 'releve-lignes.md', 'w', encoding='utf-8') as h:
    h.write('# W30 · lot 1 bis · relevé des lignes des règles que touche la décision\n\n')
    h.write("Copie lue : `/tmp/claude-0/s/776445562285/scratchpad/regles-w30` (commit 348f0bf0, règles W30 lot 1 appliquées), numéros de ligne de cette copie. Rien n'y est écrit. Le tableau complet, une ligne par ligne des règles, est dans `releve-lignes.tsv` ; ses débuts de ligne sont lus dans la copie, jamais retapés.\n\n")
    h.write('## La décision et ce que Claude en tire\n\n')
    h.write("- Décision de l'éditeur : en Guadeloupe, en Martinique et à La Réunion, la commission est de 0,22 € TTC par paiement réussi par un lien, tout compris, et il n'y a rien à rendre ; métropole et Corse : 0,20 € HT, soit 0,24 € TTC ; Guyane et Mayotte : 0,20 € sans TVA.\n")
    h.write("- Décision de Claude, option recommandée, en sept points : 1. la retenue de Stripe ne change pas ; 2. la facture du mois tire, taux par taux, le HT B et la TVA de ce que Stripe a retenu (B + arrondi(B × taux) = total retenu) ; 3. un total sans B exact se facture un centime au-dessus avec un montant de l'arrondi (BT-114) de −0,01 €, à vérifier par la recherche, jamais par un remboursement ; 4. hausse légale du taux : même calcul, plus de remise ; 5. tout le mécanisme du trop retenu disparaît, P4 et la détection d'un remboursement fait à la main chez Stripe restent, sa suite posée en question ; 6. annonce à 0,22 € TTC à 8,5 % ; 7. forme des lignes tranchée par la recherche.\n\n")
    h.write('## Méthode\n\n')
    h.write("- Recherche par script (`outils/chercher.py`) de %d termes dans les %d fichiers de règles, `CLAUDE.md` et la feuille de route : %d lignes trouvées.\n" % (61, len([n for n in os.listdir(racine + '.claude/rules') if n.endswith('.md')]), len(larges)))
    h.write("- Filtre fort (commission, trop retenu, `application_fee`, `fr_`, QW30, montants, retenue par Stripe…) : %d lignes, chacune lue à l'endroit du mot trouvé, en entier quand elle touche la commission, et jugée.\n" % len(ensemble_fort))
    h.write("- Seconde passe (`outils/seconde-passe.py` : hors taxes, forfait propre, `tarifs_propres`, « Encaissée », avoir et factures de PILIQI, prix unitaire, `tarifs_abonnement`, `factures_editeur`, « À traiter ») et lecture ci-dessous : %d lignes de plus jugées.\n" % (len(table) - len(ensemble_fort)))
    h.write("- Contrôle du script `outils/produire.py` : chaque ligne du filtre fort a exactement un verdict, chaque ligne citée existe dans la copie ; manquantes : 0.\n")
    h.write("- Les %d autres lignes de la recherche large (arrondi, remise, rendu, virement, deux opérateurs, trente jours, métadonnées, « À traiter », TTC…) sont dans des règles de ventes, d'achats, de caisse, de TVA, de banque, de fichiers reçus ou du cabinet, sans lien avec la commission : un contrôle de ces termes dans les fichiers cibles n'en a trouvé aucune qui la touche.\n" % len(larges_hors))
    h.write("- Lecture en entier, par `outils/sans-verdict.py`, de chaque ligne sans verdict des onze fichiers demandés en entier (administration de l'éditeur, vitesse, demandes répétées, paiement en ligne, abonnements, formules, comptabilité, e-mails et journal, lectures hors portée, conservation, nouveau PILIQI), pour ce qu'aucun mot ne trouve (listes de gestes à deux, de jetons, de tâches de la nuit, d'alertes, verrous, droits des clés de Stripe, prix hors taxes) ; quelques lignes très longues y sont lues jusqu'à 600 à 1 200 caractères, leur fin contrôlée par script pour ces sujets ; `commission-paiement-en-ligne.md` lu en entier ; `tables-de-la-base.md` et `cabinets.md` pour leur partie commission. Cette lecture a ajouté des verdicts à `comptabilite.md` l. 18, 49 et 68, `comptabilite-cloture-banque-et-tresorerie.md` l. 47 et 59, `tableau-de-bord.md` l. 47 et `conservation-et-effacements.md` l. 47 et 52 (lignes de `4711` et de Stripe) ; rien d'autre n'y touche la commission.\n")
    h.write("- Vérification des totaux (`outils/atteignables.py`, `outils/verifier-chiffres.py`, retenue arrondie au centime supérieur comme aujourd'hui) : à 8,5 % et 0,22 €, 7,85 % des totaux de 1 à 2 000 paiements n'ont aucun B exact (9, 20, 27, 38, 56, 67, 85, 103…), le total un centime au-dessus et celui un centime au-dessous étant toujours atteignables ; à 20 % et 0,24 €, et à 0 %, tous ont leur B.\n\n")
    h.write('## Nombres\n\n')
    h.write('| Verdict | Lignes |\n|---|---|\n')
    for v in ('à changer', 'dépend', 'reste juste', 'hors sujet'):
        h.write('| %s | %d |\n' % (v, nb[v]))
    h.write('| total jugé | %d |\n\n' % len(table))
    h.write("« dépend » : la ligne reste juste ou change selon la recherche (points 3 et 7) ou la question nouvelle QW30-14 (point 5).\n\n")
    h.write('## Tailles des fichiers touchés (`LC_ALL=C.UTF-8 wc -m`, limite 40 000)\n\n')
    h.write('| Fichier | Caractères | Marge | Lignes à changer | Lignes qui dépendent |\n|---|---|---|---|---|\n')
    for f in touches:
        a = sum(1 for (g, i), v in table.items() if g == f and v[0] == 'à changer')
        d = sum(1 for (g, i), v in table.items() if g == f and v[0] == 'dépend')
        h.write('| `%s` | %d | %d | %d | %d |\n' % (f, tailles[f], 40000 - tailles[f], a, d))
    h.write("\nMarges très courtes : `tables-de-la-base.md` (9), `administration-de-l-editeur.md` (11), `commission-paiement-en-ligne.md` (19) ; le retrait du trop retenu y libère de la place, à prendre avant tout ajout.\n")
    h.write("\n## Marques à changer\n\n")
    for m, ls in marques.items():
        h.write('- %s (%d lignes) : %s.\n' % (m, len(ls), ', '.join(ls)))
    h.write("- QW30-1 est tranchée par l'éditeur (0,22 € TTC, rien à rendre) ; QW30-3 et QW30-5 n'ont plus d'objet. « une ligne par paiement » garde sa marque « décision de l'éditeur » (P2) tant que l'éditeur ne dit pas autre chose. La question nouvelle prend QW30-14 (le lot 2 a pris QW30-6 à QW30-13).\n")
    bloc('Lignes à changer', 'à changer', h)
    bloc('Lignes qui dépendent de la recherche ou de la question QW30-14', 'dépend', h)
    bloc('Lignes qui restent justes', 'reste juste', h)
    bloc('Lignes hors sujet', 'hors sujet', h)
    h.write('\n## Chevauchement avec le lot 2\n\n')
    if chevauchent:
        h.write('- Même ligne que le lot 2 : %s ; ces lignes restent justes ici.\n' % ', '.join('%s l. %d' % c for c in chevauchent))
    import datetime
    lu = datetime.datetime.fromtimestamp(os.path.getmtime(lot2), datetime.timezone.utc).strftime('%d/%m/%Y à %H:%M UTC')
    touche = [c for c in chevauchent if table[c][0] in ('à changer', 'dépend')]
    h.write('- Proposition du lot 2 lue dans son état du %s (fichier encore en mouvement) : %s.\n' % (lu, 'aucune ligne à changer ou qui dépend ici n\'y est changée' if not touche else 'lignes à changer ici aussi changées par le lot 2 : ' + ', '.join('%s l. %d' % c for c in touche)))
    h.write('- Le lot 2 ajoute en fin de fichier : %s ; les entrées W30-1, W30-3 et W30-5 de `lois-a-relire-suite.md` se changent donc en place, et une relecture nouvelle de la commission (BR-CO-16, BT-114) se met dans W30-3 : ajoutée en fin de fichier, sous le numéro W30-13, elle tomberait sous le titre du cabinet que le lot 2 ajoute.\n' % ', '.join('`%s`' % f for f in l2_fin))
    h.write("\n## Écarts à porter à la suite (proposition et questions)\n\n")
    ecarts = json.load(open(ici + 'outils/ecarts.json', encoding='utf-8'))
    for n, e in enumerate(ecarts, 1):
        h.write('%d. %s\n' % (n, e))

print('jugées', len(table), dict(nb))
print('filtre fort', len(ensemble_fort), 'larges', len(larges), 'larges hors', len(larges_hors))
print('chevauchent', chevauchent)
print('lot2 fin', l2_fin)
for f in touches:
    print(tailles[f], 40000 - tailles[f], f)
for m, ls in marques.items():
    print(m, ls)
