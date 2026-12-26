ordre = {'bloquant': 0, 'important': 1, 'mineur': 2}
assert [c['id'] for c in constats] == sorted([c['id'] for c in constats])
assert all(set(c) == {'id', 'gravite', 'section', 'constat', 'preuve', 'correction'} for c in constats)
assert all(c['gravite'] in ordre for c in constats)
json.dump(constats, open(f'{S}/factures.relecture.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

n = collections.Counter(c['gravite'] for c in constats)

md = []
md.append('# Relecture adversariale · etablissement/factures\n')
md.append('Relecture indépendante de `factures.md` et de ses annexes `factures.ecrans.md`, `factures.donnees.md`, `factures.donnees-2.md`, `factures.donnees-3.md` et `factures.regles.json`. Aucun fichier de la partie n\'a changé. Les constats, avec leur preuve et leur correction exacte, sont dans `factures.relecture.json`, dans le même ordre.\n')
md.append(f'Constats : {len(constats)}, dont {n["bloquant"]} bloquants, {n["important"]} importants et {n["mineur"]} mineurs.\n')
md.append('## Bloquants\n')
for c in constats:
    if c['gravite'] == 'bloquant':
        md.append(f'- {c["id"]} · {c["section"]} : {c["constat"]}\n')
md.append('## Vérifications faites sans constat\n')
md.append('- Règles : `factures.regles.json` range les 31 lignes de la partie (`regles-par-partie.tsv`), chacune une fois. Aucune ligne ne vient d\'une autre partie. Chaque sous-puce suit sa mère, ou sa mère est `documents-de-vente.md:16` (commun/documents-de-vente, nommé dans « À lire aussi ») ou un titre.\n')
md.append('- Boutons : les 571 boutons de `donnees/parties/etablissement/factures.ecrans.json` (47 écrans, 159 pages) sont tous décrits dans `factures.ecrans.md`, comme les 36 boutons marqués « * » de la maquette. Les seuls écarts sont des libellés normalisés (noms de clients, tuiles chiffrées) et les boutons d\'autres parties renvoyés à leur partie (E12.6 : 33, N23.3 : 12, N7.3 : 8). Le nombre de pages de chacun des 47 écrans est le même.\n')
md.append('- SQL : `travail/essai-factures.sql` (1 385 lignes) a été rejoué en entier sur une grappe PostgreSQL 18 jetable, dans un espace de montage privé, puis arrêtée. Aucune instruction n\'échoue (0 ERROR), « Essais : tous passés ». Sortie : `travail/relecture-factures/essai-rejoue.sortie.txt`. Essais complémentaires C1 à C12 (vendeur, compte des factures, noms, droits, recherche par nom, fonction de recherche proposée) : `travail/relecture-factures/complements.sql` et `complements.sortie.txt`, rejoués sur la même grappe jetable.\n')
md.append('- Lectures permises citées : `isolation-espace-de-la-societe.md:29`, `:39`, `:40`, `:41`, `:42`, `:44`, `:47`, `:48`, `isolation-cabinets.md:22`, `:23`, `:31`, `:40` et `isolation-et-lectures.md:20`, `:30`, `:42` existent et disent ce que la partie leur fait dire. La manière de lire hors de la société, elle, ne suit pas la règle (F02).\n')
md.append('- Compte des factures et options : l\'établissement ne voit ni nombre, ni seuil, ni prix, ni alerte, et rien ne s\'arrête au-delà (`abonnements-formules.md:35`, `vitesse-et-tables-de-totaux.md:89`). Les 20 comprises, les factures en plus par dizaines, la facture au-delà et le devis au-delà de 500 par mois sont cités (`:19`, `:33`, `:34`), et les alertes vont à l\'espace de la société (`:41`, `tableau-de-bord.md:59`). La lecture de `fonctions_societe` et du jour compté depuis un établissement n\'a pas de lecture permise : elle est bien en point ouvert (section 9, point 12), avec son option (a).\n')
md.append('- Formules et cabinet : aucune page de la partie ni aucun fichier du plan ne nomme une formule d\'abonnement (Simple, Essentielle, Étendue, Complète), ni ne donne un prix au cabinet. Dans l\'établissement d\'un cabinet, la garde de « Paiement par lien » ne refuse rien (`abonnements-formules.md:31`).\n')
md.append('- Index des listes : liste, filtres Statut, Nature, Vendeur et Période, « En retard », tris, numéro, fiche client, tuiles et tables de totaux. Les plans de l\'essai rejoué prennent l\'index nommé sous la sécurité des lignes, sauf la recherche par nom (F06) et les tris d\'un vendeur limité à ses factures (F18).\n')
md.append('- Noms : aucune contrainte, aucun index et aucune politique de l\'essai ne dépasse 63 octets, et aucune fonction n\'est exécutable par `PUBLIC` (essai C8 et C9).\n')
md.append('## Place dans le fichier principal\n')
md.append('Une fois assemblé avec les règles actuelles, le fichier principal fait 39 826 caractères : il reste 174 caractères. Les corrections qui le touchent, appliquées toutes ensemble, tiennent :\n')
md.append('| Correction | Ligne | Écart |\n|---|---|---|\n| F01 : ligne 93 remplacée | 93 | −179 |\n| F04 : « par le déclencheur … » | 74 | −1 |\n| F08 : droits du cabinet | 110 | +84 |\n| F12 : modèle répété dans le point 4 | 155 | +134 |\n| Point 9 raccourci (ci-dessous) | 160 | −109 |\n| Point 12 raccourci (ci-dessous) | 163 | −254 |\n| F09 : point 14 ajouté | après 164 | +82 |\n| Puce de tests « Cabinet » (F02, F06, F07, F08) | section 7 | +350 |\n| F16 : deux lignes du tableau des droits | 102, 106 | +57 |\n| Total | | +164, il reste 10 |\n')
md.append('Textes exacts, pour faire la place :\n')
md.append('- Point 9, remplaçant toute la ligne 160 : « 9. Formules : aucune page de la partie n\'en nomme (la « formule à prix unique » de E8.3 est une offre d\'hébergement) ; cahier/5 L83 (« quatre formules ») n\'est pas suivi. »\n')
md.append('- Point 12, remplaçant toute la ligne 163 : « 12. Fonctions prises et jour compté lus depuis un établissement : ni `isolation-et-lectures.md`:42 ni `abonnements.md`:87–98 ne citent cette lecture. Recommandation (a) : l\'ajouter aux lectures permises, par la seule garde commune, qui rend oui ou non ; cabinet : sa page dédiée (`abonnements-formules.md`:27). »\n')
md.append('- Puce ajoutée à la section 7, après « Isolation » : « - Cabinet : propriétaire sans « Je facture moi-même ici » refusé ; membre sans puis avec « Facturer » ; chaque route de `cabinets.md`:100 en 404 ; provision sur la lettre de mission en vigueur acceptée, sur une remplacée refusée ; cabinet lié : lien terminé ou autre cabinet, aucune ligne ; recherche « contient » : 2 caractères refusés, 3 acceptés. »\n')
md.append('Les autres corrections ne touchent que les annexes. `factures.ecrans.md` (39 062 caractères) reçoit F08, F12, F13 et F14, soit +543 caractères ; il lui reste 395. Les annexes « donnees » se mesurent une fois F01 appliqué.\n')
md.append('## Tous les constats\n')
for c in constats:
    md.append(f'### {c["id"]} · {c["gravite"]} · {c["section"]}\n')
    md.append(f'- Constat : {c["constat"]}\n- Preuve : {c["preuve"]}\n- Correction : {c["correction"]}\n')
open(f'{S}/factures.relecture.md', 'w', encoding='utf-8').write('\n'.join(md))
print(dict(n), len(constats))
