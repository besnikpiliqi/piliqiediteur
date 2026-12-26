import json, os, re, html
W = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20'
EC = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours'
E = json.load(open(W + '/lots/WBg.json', encoding='utf-8'))['pages_a_corriger']
INTEG = 'La page « Intégrations » dit la commission : « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. ».'
COMPTE = 'Le texte d’en-tête ne dit plus que PILIQI ne prend rien : Stripe retient sur chaque paiement réussi la commission de PILIQI.'
MONTRE = {
    'WBg-C1': INTEG, 'WBg-C2': INTEG, 'WBg-C15': INTEG,
    'WBg-C3': 'Parts : frais de Stripe 27,28 € et commission de PILIQI 1,32 € en attente en 4711, chacun avec son motif ; net 1 391,46 €.',
    'WBg-C4': 'Parts : frais de Stripe 27,28 € vers leur charge, commission de PILIQI 1,32 € en attente en 4711 ; net 1 391,46 €.',
    'WBg-C5': 'La proposition VERS-7Q2F-1202 dit ses paiements, les frais de Stripe et la commission de PILIQI.',
    'WBg-C6': 'Colonnes « Frais de Stripe » et « Commission de PILIQI » (VERS-7Q2F-1202, VERS-9K4D-1130).',
    'WBg-C7': 'Colonnes « Frais de Stripe » et « Commission de PILIQI » (VERS-4K9D-1206, VERS-7Q2F-1202, VERS-9K4D-1130).',
    'WBg-C16': 'Le bandeau de réussite dit les frais de Stripe et la commission de PILIQI mis en attente en 4711.',
    'WBg-C22': COMPTE + ' Case de la commission décochée, « Continuer vers Stripe » grisé.',
}
lignes = []
for e in E:
    s = open(EC + '/' + e['chemin'], encoding='utf-8').read()
    titre = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).replace(' · PILIQI', '').strip().replace('|', '·')
    dossier, nom = e['chemin'].rsplit('/', 1)
    regles = e['raison'].split(' — ')[0]
    lignes.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (
        e['id'], dossier, nom[:-5], titre, e['who'], e['sorte'], MONTRE.get(e['id'], COMPTE), regles))
texte = ('# Lot WBg : la commission retenue par Stripe\n\n'
         'Compte Stripe de la société, page « Intégrations » et versements de Stripe (vague B). Chaque montant des versements vient des cas '
         'VERS-7Q2F-1202, VERS-9K4D-1130 et VERS-4K9D-1206 ; aucune page nouvelle, aucune page retirée. Les variantes figées '
         'E23.7 de `images-module-23` ne changent pas.\n\n'
         '| Id | Dossier | Page | Titre | Compte | Sorte | Ce qui se montre | Règles |\n|---|---|---|---|---|---|---|---|\n'
         + '\n'.join(lignes) + '\n')
open(EC + '/images-module-1d/LISEZMOI-ECH-WBg.md', 'w', encoding='utf-8').write(texte)
liste = []
for e in E:
    base = 'maquette-et-cahier/en-cours/' + e['chemin']
    liste.append(base)
    for v in ('clair-1280', 'clair-390', 'sombre-1280', 'sombre-390'):
        f = base[:-5] + '-' + v + '.webp'
        assert os.path.isfile(EC + '/' + f[len('maquette-et-cahier/en-cours/'):]), f
        liste.append(f)
liste.append('maquette-et-cahier/en-cours/images-module-1d/LISEZMOI-ECH-WBg.md')
assert len(liste) == len(set(liste))
open(W + '/travail/vague-b-dessin/WBg-a-commiter.txt', 'w', encoding='utf-8').write('\n'.join(liste) + '\n')
print(len(lignes), 'lignes ;', len(liste), 'chemins')
