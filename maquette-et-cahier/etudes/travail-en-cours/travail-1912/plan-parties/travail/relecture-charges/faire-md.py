import json, sys
src, dst = sys.argv[1], sys.argv[2]
c = json.load(open(src, encoding='utf-8'))
n = {g: sum(1 for x in c if x['gravite'] == g) for g in ('bloquant', 'important', 'mineur')}
L = []
L.append('# Relecture de la partie societe/charges')
L.append('')
L.append(f"Relecture adversariale et indépendante de `sortie/societe/charges.md` et de ses annexes (`charges.ecrans.md`, `charges.donnees.md`, `charges.donnees-2.md`, `charges.donnees-3.md`, `charges.regles.json`). Aucun fichier de la partie n'a été changé. Constats : {n['bloquant']} bloquants, {n['important']} importants, {n['mineur']} mineurs ; la liste exacte est dans `charges.relecture.json`.")
L.append('')
L.append('## Contrôles faits sans constat')
L.append('')
for t in [
    '`paths` du fichier et « À lire aussi » : identiques à `donnees/parties.json` (20 chemins, 17 communs).',
    'Sections 1 à 9 présentes, dans l\'ordre ; la marque `<!-- RÈGLES -->` paraît une fois.',
    '`charges.regles.json` : 89 lignes, exactement celles de `regles-par-partie.tsv` pour `societe/charges` (charges-et-tva.md:12 à :95, facture-electronique.md:124, lois-a-relire.md:108, :110 à :112), aucune d\'une autre partie, chaque sous-puce après sa mère (l. 12).',
    'Fichier principal assemblé (simulation de la recopie, sans lancer l\'assembleur) : 39 507 caractères, sous 40 000 (493 de marge).',
    'Boutons : 1 133 boutons de `donnees/parties/societe/charges.ecrans.json` (1 020 dans la page, 113 dans une fenêtre, 108 libellés), 41 écrans, 150 pages ; la somme des 40 gestes de l\'annexe des écrans donne 1 133. Les boutons n\'ont été comparés aux pages de la maquette que sur 10 des 41 écrans (E14.1, E9.7, F20.6, N10.4, N10.8, N10.9, N10.10, N10.11, N20.2, N2b) ; les 31 autres seulement par nombre et par libellé.',
    'Essai SQL de l\'auteur rejoué deux fois sur une grappe PostgreSQL 18 jetable (`travail/essai-charges.sql`, 1 879 lignes) : aucune instruction en échec, sortie identique à celle de l\'auteur aux chemins près ; grappe arrêtée à chaque fois.',
    'Fiches contre essai : colonnes, contraintes, index, déclencheurs et politiques des cinq tables relevés dans le catalogue de la base rejouée (`essai-plus.sortie.txt`) et comparés aux fiches : chaque colonne de l\'essai est dans sa fiche, chaque index nommé par le plan existe dans l\'essai et inversement ; aucun écart.',
    'Vues avec et sans « Charges » décrites pour l\'espace de la société, le panneau, le profil, l\'onglet du dossier du cabinet, l\'expert-comptable déclaré et le miroir, conformes à `abonnements-formules.md:30`, `:31`, `:32`, `:44` et `isolation-cabinets.md:33` (hors la phrase sur la société d\'un cabinet, CH-R07).',
    'Droits du §5 conformes à `charges-et-tva.md:12` à `:22`, `:31`, `:46` et `comptes-et-equipe.md:58` (aucun compte de la société n\'a « voir, ajouter, saisir et valider »).',
    'Aucun prix de cabinet, aucun identifiant de modèle ; les formules ne paraissent qu\'au point ouvert 6 (CH-R11).',
    'Listes, tris, compteurs et doublons des charges, des pièces et des types nommés avec un index de fiche (mois, établissement et mois, à valider, renvoyées, déposant, fournisseur et numéro, fournisseur, mois et TTC, empreinte), hors véhicules et trajets, qui n\'ont pas de table (CH-R05).',
]:
    L.append('- ' + t)
L.append('')
for g, titre in (('bloquant', 'Bloquants'), ('important', 'Importants'), ('mineur', 'Mineurs')):
    L.append(f'## {titre}')
    L.append('')
    for x in c:
        if x['gravite'] != g:
            continue
        L.append(f"### {x['id']} · {x['section']}")
        L.append('')
        L.append(f"- Constat : {x['constat']}")
        L.append(f"- Preuve : {x['preuve']}")
        L.append(f"- Correction : {x['correction']}")
        L.append('')
L.append('## Sorties d\'essai')
L.append('')
L.append('- `travail/relecture-charges/essai-rejoue.sortie.txt` : essai de la partie rejoué sur la grappe jetable.')
L.append('- `travail/relecture-charges/essai-plus.sortie.txt` : catalogue des cinq tables et essai du verrou du lien (`FOR SHARE` refusé dans une fonction `STABLE`, accepté en `VOLATILE`).')
L.append('')
open(dst, 'w', encoding='utf-8').write('\n'.join(L))
print(n, len('\n'.join(L)))
