"""Finitions W26 : section « Finitions de la relecture finale » du LISEZMOI de W26b (W26b/dessiner.py) et mode --lisezmoi,
qui n'écrit que ce fichier (les pages restent celles de finitions.py)."""
f = '/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W26b/dessiner.py'
t = open(f, encoding='utf-8').read()
if 'FINITIONS_LISEZMOI' in t:
    print('déjà fait'); raise SystemExit(0)
old = """def lisezmoi():"""
new = """FINITIONS_LISEZMOI = [
    'W26b-2 (B2) : le dépôt de la liasse noté le 12/05/2028 suit le modèle de J. Masson ; les autres lignes restent celles du '
    '03/12/2027 : incohérence de date gardée, à redessiner avec une page datée après le dépôt (ligne « Note » de la bande).',
    'W26b-2 et ses fonds (B1) : les échéances sont celles de la société ; Jean P. les lit et note les dépôts qu’il fait hors de '
    'PILIQI ; la CA3 est « déposée par vous hors de PILIQI, à noter » (cabinets.md l. 16 et l. 77).',
    'W26b-3 et les pages « Charges » de 0633 (B3) : TVA estimée de novembre recalculée selon les charges à valider de chaque page '
    '(5 250,00 € avec 99,21 € de TVA de charges à valider ; la commission de la place de marché, autoliquidée, est neutre) ; '
    'la Note de W26b-3 est retirée.',
    'W26b-C3 (B5) : textes de l’expert-comptable déclaré (CA3 déposée par lui hors de PILIQI et notée ici ; crédit à vérifier).',
    'Pages figées sans fenêtre (B6) : attribut inert retiré (C3 et neuf états d’après).',
    'Captures (B7) : l’outil de capture rend les champs de date en français (fr-FR, Europe/Paris) ; les pages du lot sont '
    'recapturées, les autres pages à champ de date le seront à leur prochain lot.',
    'Menu de Jean P. (B4) : celui de REF-5 sur ses 129 pages, l’entrée de chaque page gardée allumée.',
    'Votre profil de J. Lambert (B8) : P3-profil-inscription-close redessinée pour J. Lambert, SARL Garage Lambert, inscription close.',
    'Rachat 2027-147 (B9) : inscrit avec la pièce d’identité du vendeur (livre-de-police-et-occasion.md l. 34).',
    'W26b-1 (B10) : la citation dit « comme la fenêtre du profil P16 (connexion-et-securite.md l. 59) ».',
    'W26b-C7 à C10 (B12) : compteurs des contrôles égaux aux lignes montrées.',
    'W26b-4 et W26b-5 (B13) : fond sans le bandeau « Question envoyée au client. ».',
    'Inscription close (B14) : le nom « Inscription close · SARL Garage Lambert » se lit entier dans le bouton du compte.',
    'Liens (B11) : « Poser une question » de W26b-4 et W26b-5 et six « Corriger » de W26b-3 ouvrent la fenêtre d’une autre pièce, '
    'marquée « Autre exemple ».',
]


def lisezmoi():"""
assert t.count(old) == 1
t = t.replace(old, new)
old = """    return '\\n'.join(lignes) + '\\n'


def construire(src):"""
new = """    lignes += ['', '## Finitions de la relecture finale', '']
    lignes += ['- ' + x for x in FINITIONS_LISEZMOI]
    return '\\n'.join(lignes) + '\\n'


def construire(src):"""
assert t.count(old) == 1
t = t.replace(old, new)
old = """if __name__ == '__main__':
    essai() if ESSAI else dessiner()"""
new = """if __name__ == '__main__':
    if '--lisezmoi' in sys.argv:  # finitions W26 : le LISEZMOI seul
        ecrire(EC + 'images-module-1d/LISEZMOI-ECH-W26b.md', lisezmoi())
        print('LISEZMOI-ECH-W26b.md écrit')
    else:
        essai() if ESSAI else dessiner()"""
assert t.count(old) == 1
t = t.replace(old, new)
open(f, 'w', encoding='utf-8').write(t)
print('ok')
