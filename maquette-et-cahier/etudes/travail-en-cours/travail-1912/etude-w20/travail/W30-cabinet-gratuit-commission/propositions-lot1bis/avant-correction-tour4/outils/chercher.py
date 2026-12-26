import sys, os, re, json, collections
racine = sys.argv[1]
sortie = sys.argv[2]
fichiers = []
for d in [os.path.join(racine, '.claude/rules')]:
    for n in sorted(os.listdir(d)):
        if n.endswith('.md'):
            fichiers.append(os.path.join('.claude/rules', n))
fichiers += ['CLAUDE.md', '.claude/feuille-de-route.md']
termes = [
 'trop retenu', 'trop-retenu', 'trop_retenu', 'rendu', 'rendue', 'rendus', 'rendre', 'rend ', 'remboursement de PILIQI', 'remboursements de PILIQI',
 'remboursement partiel', 'fr_', 'idempotence', "clé d'idempotence", 'métadonnées', 'metadata', 'remise', '4711',
 'trente jours', '30 jours', 'virement', 'deux opérateurs', 'centime supérieur', 'arrondi', 'arrondie', '0,22', '0,217', '0,24',
 '0,20 € HT', '0,20 €', 'prix HT', 'taux du jour', 'QW30-1', 'QW30-3', 'QW30-5', 'vous seront rendus', 'À traiter', 'essai', 'chaque nuit',
 'relecture faite', 'tentative', 'application_fees', 'application_fee', 'commission', 'Commission', 'retenue', 'retenu', 'Stripe retient', 'TTC',
 '8,5 %', 'Guadeloupe', 'BR-CO', 'BT-114', 'W30-', 'refunds', 'amount_refunded', 'somme rendue', 'commissions_mois', 'commissions_paiement_en_ligne',
 'hausse légale', 'nouveau taux',
]
res = collections.OrderedDict()
for f in fichiers:
    p = os.path.join(racine, f)
    if not os.path.exists(p):
        print('absent', f); continue
    with open(p, encoding='utf-8') as h:
        for i, l in enumerate(h.read().split('\n'), 1):
            t = [x for x in termes if x in l]
            if t:
                res[(f, i)] = (t, l)
with open(sortie, 'w', encoding='utf-8') as h:
    for (f, i), (t, l) in res.items():
        h.write(json.dumps({'fichier': f, 'ligne': i, 'termes': t, 'longueur': len(l), 'debut': l[:160]}, ensure_ascii=False) + '\n')
c = collections.Counter(f for (f, i) in res)
for f, n in c.most_common():
    print(n, f)
print('total', len(res))
