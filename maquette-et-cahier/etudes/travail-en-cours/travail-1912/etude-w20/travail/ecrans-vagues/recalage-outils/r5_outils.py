"""Recalage a38cd995 : generer_vague_b.py, citations_mortes.py, residus_vague_b.py, carte_vague_b.py, consignes_vague_b.py,
ecarts_vague_b.py, bilan_vague_b.py (commit des règles, textes de la commission)."""
import sys
O = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/ecrans-vagues/vague-b-outils/'


def fichier(nom, paires):
    s = open(O + nom, encoding='utf-8').read()
    for a, b, *k in paires:
        c = k[0] if k else 1
        if s.count(a) != c:
            sys.exit('%s : introuvable ou multiple (%d) : %r' % (nom, s.count(a), a[:100]))
        s = s.replace(a, b)
    open(O + nom, 'w', encoding='utf-8').write(s)


fichier('generer_vague_b.py', [
    ("et les règles (348f0bf0).", "et les règles (a38cd995)."),
    ("vague A commitée (maquette 28b7ae5c) ; règles 348f0bf0", "vague A commitée (maquette 28b7ae5c) ; règles a38cd995", 7),
    ("dit « Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe. ».",
     "dit « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. »."),
    ("'citation morte au commit 348f0bf0 (%s,", "'citation morte au commit a38cd995 (%s,"),
])
fichier('citations_mortes.py', [
    ("au commit 348f0bf0) et la citation", "au commit a38cd995) et la citation"),
    ("COMMIT = '348f0bf0'", "COMMIT = 'a38cd995'"),
    ("chaque cible relue au commit 348f0bf0", "chaque cible relue au commit a38cd995"),
])
fichier('residus_vague_b.py', [
    ("COMMIT = '348f0bf0'", "COMMIT = 'a38cd995'"),
    ('BULLES = ("Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe.",',
     'BULLES = ("Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe.",'),
])
fichier('carte_vague_b.py', [("corrigée pour la vague B (règles 348f0bf0 :", "corrigée pour la vague B (règles a38cd995 :")])
fichier('consignes_vague_b.py', [
    ("liste des fichiers de règles au commit 348f0bf0 (git ls-tree", "liste des fichiers de règles au commit a38cd995 (git ls-tree"),
    ("COMMIT = '348f0bf0'", "COMMIT = 'a38cd995'"),
    ("# règles citées par les lots (raisons des entrées, règles des écrans nouveaux), au commit 348f0bf0",
     "# règles citées par les lots (raisons des entrées, règles des écrans nouveaux), au commit a38cd995"),
    ('''"est dans le forfait, sans case ni prix, avec sa bulle « i » ; PILIQI retient 0,20 € HT sur chaque paiement réussi par un lien "
  "(`abonnements-formules.md` l. 26 ; `commission-paiement-en-ligne.md` l. 22 et l. 28).''',
     '''"est dans le forfait, sans case ni prix, avec sa bulle « i » ; Stripe retient pour PILIQI 0,22 € TTC sur chaque paiement réussi "
  "par un lien, la même somme dans tous les territoires, et rien n'est jamais rendu ; la facture du mois des commissions tire son HT et "
  "sa TVA de ce que Stripe a retenu, et se dit déjà payée (`abonnements-formules.md` l. 26 ; `commission-paiement-en-ligne.md` l. 22 à "
  "l. 24 et l. 28).'''),
    ('''"« Chaque paiement réussi par un lien : 0,20 € HT pour PILIQI, en plus des frais de Stripe. » (questions.md Q38). Jamais le texte "
  "du relevé « 0,20 € HT par paiement ».''',
     '''"« Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. » (questions.md Q38). Jamais le texte "
  "du relevé « 0,20 € HT par paiement », ni un ancien texte de la commission (0,20 € HT, 0,24 € retenus, trop retenu à rendre, "
  "remise d'une hausse du taux) : la porte les refuse.'''),
])
fichier('ecarts_vague_b.py', [
    ("règles au commit 348f0bf0 (W30 lot 1).", "règles au commit a38cd995 (W30 lots 1, 1 bis et 2 bis)."),
    ("## Écarts entre le relevé, la carte et les règles du commit 348f0bf0", "## Écarts entre le relevé, la carte et les règles du commit a38cd995"),
    ("Les lots prennent le texte de `commission-paiement-en-ligne.md` l. 28 : « Chaque paiement réussi par un lien : 0,20 € HT ",
     "Les lots prennent le texte de `commission-paiement-en-ligne.md` l. 28 : « Chaque paiement réussi par un lien : 0,22 € TTC "),
    ("ligne vide au commit 348f0bf0 (la règle est à la l. 36)", "ligne vide au commit a38cd995 (la règle est à la l. 36)"),
])
fichier('bilan_vague_b.py', [
    ("Règles : commit 348f0bf0 (W30 lot 1), ", "Règles : commit a38cd995 (W30 lots 1, 1 bis et 2 bis), "),
    ("bulle à 0,20 € HT au texte de la règle", "bulle à 0,22 € TTC au texte de la règle, aucun ancien texte de la commission"),
])
print('ok')
