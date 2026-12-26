"""Portée du niveau Société et établissement (vérification 1, N8 ; avis de relecture) : l'option appliquée en attendant
est la recommandation, une barrière de plus que la sécurité des lignes. Écrit la portée dans « Modèles » de l'annexe 1
et l'option (a) du point de la section 9 de commun/tables-de-la-base. Copies d'avant dans retires/plan-socle/.
Usage : python3 -I corriger_portee_2.py (une seule fois : chaque remplacement exige son texte de départ)."""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/commun'


def corriger(nom, paires):
    f = f'{P}/{nom}'
    t = open(f, encoding='utf-8').read()
    for a, b in paires:
        assert t.count(a) == 1, (nom, t.count(a), a[:80])
        t = t.replace(a, b)
    open(f, 'w', encoding='utf-8').write(t)
    print(nom, len(t))


corriger('tables-de-la-base.donnees.md', [(
    "- Trait `BelongsToEtablissement` (niveaux Établissement, Lien et établissement) ou `BelongsToSociete` (Société, Société et établissement, Lien, Cabinet ; pour Société et établissement, section 9, point « portée du niveau Société et établissement ») ;",
    "- Trait `BelongsToEtablissement` (niveaux Établissement, Lien et établissement) ou `BelongsToSociete` (Société, Lien, Cabinet) ; niveau Société et établissement : `BelongsToSociete` et une portée de plus, qui suit la politique de lecture de la table : dans le panneau d'un établissement, `etablissement_id` égal à l'établissement actif ; dans l'espace de la société, `etablissement_id` nul ou parmi les établissements lisibles (section 9, point « portée du niveau Société et établissement ») ;")])
corriger('tables-de-la-base.md', [(
    "Option (a), appliquée en attendant : `BelongsToSociete`, la sécurité des lignes filtrant seule par l'établissement.",
    "Option (a), appliquée en attendant : ainsi (annexe 1, « Modèles »).")])
