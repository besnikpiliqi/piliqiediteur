import json
import collections

S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
R = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/relecture-factures'

constats = json.load(open(f'{R}/constats.json', encoding='utf-8'))
bilan = json.load(open(f'{R}/bilan.json', encoding='utf-8'))

for f in constats:
    f['correction'] = f['correction'].replace('(−15 caractères)', '(−20 caractères)')

ordre = {'bloquant': 0, 'important': 1, 'mineur': 2}
assert [c['id'] for c in constats] == [f'F{n:02d}' for n in range(1, len(constats) + 1)]
assert all(set(c) == {'id', 'gravite', 'section', 'constat', 'preuve', 'correction'} for c in constats)
assert all(c['gravite'] in ordre for c in constats)
assert [ordre[c['gravite']] for c in constats] == sorted(ordre[c['gravite']] for c in constats)
json.dump(constats, open(f'{S}/factures.relecture.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

n = collections.Counter(c['gravite'] for c in constats)
ann = ["Établissement d'un cabinet : N6.13, N6.14, N6.15, N26.5, T1, X1 à X4, E8.3, N7.12 et N7.13 absents, routes en 404 (`cabinets.md:100`).",
       " ; « Modifier » (sans image : section 9, point 4) : même formulaire, jeton et journal d'audit (`demandes-repetees.md:33`)",
       "unicité de sa référence de dépôt (demandes-repetees.md:18)",
       "La phrase « Un acompte reçu avant la facture ne s'enregistre pas encore dans PILIQI. » ne se code pas : elle contredit `documents-de-vente.md:109` ; le formulaire montre les acomptes du devis à déduire ; l'image est à corriger."]
annexe = sum(len(x) + 1 for x in ann) - 1

md = []
md.append('# Relecture adversariale · etablissement/factures\n')
md.append("Relecture indépendante de `factures.md` et de ses annexes `factures.ecrans.md`, `factures.donnees.md`, `factures.donnees-2.md`, `factures.donnees-3.md` et `factures.regles.json`. Aucun fichier de la partie n'a été modifié. `factures.relecture.json` reprend les mêmes constats, dans le même ordre, avec leur preuve et leur correction exacte.\n")
md.append(f'Constats : {len(constats)}, dont {n["bloquant"]} bloquants, {n["important"]} importants et {n["mineur"]} mineurs.\n')
md.append('## Bloquants\n')
for c in constats:
    if c['gravite'] == 'bloquant':
        md.append(f'- {c["id"]} · {c["section"]} : {c["constat"]}\n')
md.append('## Vérifications faites sans constat\n')
md.append("- Règles : `factures.regles.json` range une fois chacune les 31 lignes de la partie (`regles-par-partie.tsv`), et aucune ne vient d'une autre partie. Chaque sous-puce suit sa mère, sauf quand la mère est `documents-de-vente.md:16` (commun/documents-de-vente, nommé dans « À lire aussi ») ou un simple titre.\n")
md.append("- Boutons : les 571 boutons de `donnees/parties/etablissement/factures.ecrans.json` (47 écrans, 159 pages) sont tous décrits dans `factures.ecrans.md`, ainsi que les 36 boutons de la maquette marqués « * ». Les écarts ne viennent que de libellés normalisés (noms de clients, tuiles chiffrées) ou de boutons d'autres parties, renvoyés à leur partie (E12.6 : 33, N23.3 : 12, N7.3 : 8). Chacun des 47 écrans a le même nombre de pages dans la maquette et dans le plan.\n")
md.append("- Données affichées : un script a relevé les colonnes, termes et champs des 159 pages dans `donnees/donnees-par-ecran.jsonl` et les a cherchés dans les quatre annexes. 38 libellés n'y figurent pas tels quels (liste : `travail/relecture-factures/champs-manquants.txt`). Relus un à un, la plupart viennent d'une aide collée au libellé (« Adresse de facturation* Reprise… », « N° du reçu », « Établie par » → `emetteur`) et ont bien leur colonne. Les autres renvoient aux points ouverts 2, 5 et 10 (modèle répété, remboursement de la détaxe, référence et engagement du client) ou à leur partie (envoi, double authentification, occasion, séjour). Seule la phrase sur l'acompte reste sans colonne : elle fait l'objet de F14.\n")
md.append("- SQL : `travail/essai-factures.sql` (1 385 lignes) a été rejoué en entier sur une grappe PostgreSQL 18 jetable, montée dans un espace de montage privé et arrêtée à la fin. Aucune instruction n'a échoué (0 ERROR) et la sortie se termine par « Essais : tous passés » (`travail/relecture-factures/essai-rejoue.sortie.txt`). Les essais complémentaires C1 à C12, rejoués sur la même grappe jetable, couvrent les tris d'un vendeur, le compte des factures, les noms, les droits, la recherche par nom et la fonction de recherche proposée : `travail/relecture-factures/complements.sql` et `complements.sortie.txt`.\n")
md.append("- Lectures permises citées : les lignes `isolation-espace-de-la-societe.md:29`, `:39`, `:40`, `:41`, `:42`, `:44`, `:47` et `:48`, `isolation-cabinets.md:22`, `:23`, `:31` et `:40`, et `isolation-et-lectures.md:20`, `:30` et `:42` existent et disent bien ce que la partie leur fait dire. C'est la manière de lire hors de la société qui ne suit pas la règle (F02).\n")
md.append("- Compte des factures et options : l'établissement ne voit ni nombre, ni seuil, ni prix, ni alerte, et rien ne s'arrête au-delà du nombre (`abonnements-formules.md:35`, `vitesse-et-tables-de-totaux.md:89`). Les 20 factures comprises, les factures en plus par dizaines, la facture au-delà et le devis au-delà de 500 par mois sont cités (`:19`, `:33`, `:34`), et les alertes vont à l'espace de la société (`:41`, `tableau-de-bord.md:59`). La lecture de `fonctions_societe` et du jour compté depuis un établissement n'a pas de lecture permise : elle figure bien en point ouvert (section 9, point 12), avec son option (a).\n")
md.append("- Formules et cabinet : aucune page de la partie ni aucun fichier du plan ne nomme une formule d'abonnement (Simple, Essentielle, Étendue, Complète) ni ne donne de prix pour un cabinet. Dans l'établissement d'un cabinet, la garde de « Paiement par lien » ne refuse rien (`abonnements-formules.md:31`).\n")
md.append("- Index des listes : liste, filtres Statut, Nature, Vendeur et Période, « En retard », tris, numéro, fiche client, tuiles, tables de totaux. Dans l'essai rejoué, chaque plan prend l'index nommé sous la sécurité des lignes, sauf trois cas : la recherche par nom (F05), les brouillons (F12) et les tris d'un vendeur limité à ses factures (F18).\n")
md.append("- Noms et droits : aucune contrainte, aucun index ni aucune politique de l'essai ne dépasse 63 octets, et aucune fonction n'est exécutable par `PUBLIC` (essais C8 et C9).\n")
md.append('## Place dans le fichier principal\n')
md.append("Une fois assemblé avec les règles actuelles, le fichier principal fait 39 826 caractères : il reste 174 caractères. Toutes les corrections qui le touchent, appliquées ensemble sur une copie (`travail/relecture-factures/factures-corrige-simulation.md`), tiennent dans cette place :\n")
lignes = ['| Correction | Écart |', '|---|---|']
for nom, x in bilan['rows']:
    lignes.append(f'| {nom} | {x:+d} |'.replace('-', '−'))
lignes.append(f"| Total | {bilan['total']:+d}, il reste {bilan['marge']} |")
md.append('\n'.join(lignes) + '\n')
md.append('Textes exacts qui font la place (les autres sont dans leur constat) :\n')
md.append("- Point 9, à la place de toute la ligne 160 : « 9. Formules : aucune page de la partie n'en nomme (la « formule à prix unique » de E8.3 est une offre d'hébergement) ; cahier/5 L83 (« quatre formules ») n'est pas suivi. »\n")
md.append("- Point 12, à la place de toute la ligne 163 : « 12. Fonctions prises et jour compté lus depuis un établissement : ni `isolation-et-lectures.md`:42 ni `abonnements.md`:87–98 ne citent cette lecture. Recommandation (a) : l'ajouter aux lectures permises, par la seule garde commune, qui rend oui ou non ; cabinet : sa page dédiée (`abonnements-formules.md`:27). »\n")
md.append(f"- Puce à ajouter dans la section 7, après « Isolation » : « {bilan['test']} »\n")
md.append(f"Les autres corrections ne touchent que les annexes. `factures.ecrans.md` (39 062 caractères) reçoit F07, F11, F13 et F14, soit +{annexe} caractères, et il lui restera {938 - annexe}. Les annexes « donnees » se mesurent une fois F01 appliqué.\n")
md.append('## Tous les constats\n')
for c in constats:
    md.append(f'### {c["id"]} · {c["gravite"]} · {c["section"]}\n')
    md.append(f'- Constat : {c["constat"]}\n- Preuve : {c["preuve"]}\n- Correction : {c["correction"]}\n')
open(f'{S}/factures.relecture.md', 'w', encoding='utf-8').write('\n'.join(md))
print(dict(n), len(constats), 'annexe', annexe)
