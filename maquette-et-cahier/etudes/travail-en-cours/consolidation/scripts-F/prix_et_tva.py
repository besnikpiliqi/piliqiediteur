import sys
sys.path.insert(0, '/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-F')
from moteur import construire, ecrire, ecrire_journal, lire

F = 'prix-et-tva.md'
N = 'tva-sur-la-marge.md'
D = 'décision de Claude, option recommandée, 19/12/2026'

rep = {
    22: ("- Prix et TVA des ventes : seul le prix de vente TTC est un prix arrondi ; il s'arrondit quand la facture d'achat ou l'inventaire d'ouverture enregistre le produit, puis seulement par « Appliquer le prix du barème » ou la saisie d'un prix sur sa fiche (voir « Arrondi du prix de vente ») ; un prix enregistré sur une ligne de vente ne se recalcule jamais (" + D + ", S004).",
         ['S004'], "l'idée que le prix d'un produit ne s'arrondit qu'une fois dans sa vie"),
    26: ("    - La formule se calcule sur le prix exact (le prix d'achat au dix-millième plus le bénéfice, fois 1 + le taux de TVA que porte la vente du produit : 0 % en franchise en base, au remboursement forfaitaire agricole, en activité exonérée et hors des territoires de la TVA, jamais le taux que sa fiche garde caché), jamais sur le prix déjà arrondi au centime ; le milieu monte (" + D + ", S040).",
         ['S040'], ''),
    28: ("    - Quand la formule donnerait 0 € ou moins (prix exact sous 5,00 € pour un prix en 9, sous 2,50 € pour le multiple de 5 €, sous 0,50 € pour l'euro), et quand « Arrondir le prix de vente » n'est pas coché, le prix de vente est le prix exact arrondi au centime le plus proche, un demi-centime exact au centime supérieur ; le seuil de revente à perte s'applique ensuite (" + D + ", S038).",
         ['S038'], "« reste tel quel » (le prix exact non arrondi au centime)"),
    30: ("    - Le prix d'achat du barème est le coût d'entrée unitaire de la dernière ligne d'achat validée du produit, ou, sans achat validé, le coût saisi à son inventaire d'ouverture, TVA non récupérable comprise, jamais le coût moyen (voir « Achats et stock ») : qui ne peut pas déduire la TVA de ses achats vend sans TVA, et rien ne compte deux fois (décision de Claude du 10/12/2026) (" + D + ", S039).",
         ['S039'], ''),
    41: ("      - Dans un établissement de la métropole continentale ou de Corse, la vente porte la case « Livraison ou exécution en Corse » : PILIQI la coche d'office quand l'adresse de livraison ou du chantier a un code postal qui commence par 20, et, sans adresse (vente au comptoir), quand l'établissement est en Corse ; l'établissement peut la changer ; pour un bien expédié, l'établissement garde la preuve du transport (" + D + ", S041).",
         ['S041'], "« d'après l'établissement et l'adresse » sans ordre ; le renvoi « voir aussi la ligne sur les biens expédiés depuis la Corse » de l'option a n'est pas écrit (S010 est une loi à relire, sa ligne n'existe pas)"),
    44: ("      - Guadeloupe, Martinique et La Réunion : 8,5 %, 2,1 %, 1,75 % et 1,05 % (BOFiP, BOI-TVA-GEO-20-20, § 65 : le pain et le riz y sont exonérés).",
         ['S016'], "« 0 % » dans la liste des taux des trois départements"),
    54: ("        - Guadeloupe, Martinique et La Réunion : 2,1 % pour tout plat, toute boisson sans alcool et tout produit alimentaire, sur place comme à emporter, hors ceux de la ligne suivante, le pain et le riz à emporter exonérés, avec leur motif imprimé (BOFiP, BOI-TVA-GEO-20-20, § 65 ; article du CIBS relu avant le code), 8,5 % pour l'alcool (L. 213-151, L. 213-165) ;",
         ['S016'], "« 0 % pour le pain et le riz à emporter »"),
    61: ("      - En Corse, une pension ou une demi-pension à prix unique se partage comme un menu (ligne « Un menu à prix unique » ci-dessus), au prorata des prix TTC à la carte de ses composants gardés sur sa fiche (voir « Clients, produits, fournisseurs ») : l'hébergement à 2,1 % (L. 213-260), les repas à 10 %, chaque part une ligne de son taux ; la taxe de séjour prend le HT de la ligne d'hébergement (voir « Hébergement, chantiers et location ») (formule de 120,00 €, chambre à 90,00 € et repas à 40,00 € à la carte : 83,08 € à 2,1 %, TVA 1,71 €, et 36,92 € à 10 %, TVA 3,36 €) (" + D + ", S001).",
         ['S001'], "la clé du quart (restauration au quart du prix hors taxe, arrondi(TTC × 1 100 ÷ 4 163)) et sa décision de Claude"),
    74: ("    - Remise sur le total, en % ou en €, sous la même autorisation que la remise d'une ligne : elle se répartit sur toutes les lignes de vente, sur la marge et exonérées comprises, jamais sur les débours ni la taxe de séjour, au prorata de leur TTC, par cumul, au centime, comme les frais d'approche ; la part de chaque ligne s'ajoute à sa remise, imprimée, et le calcul reste ligne par ligne ; sur une ligne sur la marge, sa part baisse le TTC, donc la marge ; une remise sur le total dont une part laisserait une ligne sous la somme de son éco-contribution et de sa copie privée est refusée en entier, avec le message de la ligne « Éco-contribution DEEE et copie privée » ; elle ne dépasse jamais le TTC des lignes de vente (décision de Claude, option recommandée, 13/12/2026) (" + D + ", S007).",
         ['S007'], "« les lignes sur la marge et l'éco-contribution suivent leurs règles »"),
    124: ("    - Frais de livraison ou accessoires vendus avec des biens : au taux de ces biens ; avec des biens de plusieurs taux, leur prix TTC se répartit au prorata du HT des biens de chaque taux, une ligne par taux, par cumul dans l'ordre des taux croissants, chaque cumul arrondi au centime le plus proche (un demi-centime exact au centime supérieur), comme un menu ; seuls, au taux de leur fiche (décision de Claude du 10/12/2026) (" + D + ", S002).",
          ['S002'], "« au centime, le dernier centime à la plus grosse part »"),
}

ins = {
    37: [("    - Le bénéfice du barème est un pourcentage du prix d'achat du barème, saisi dans les paramètres « Prix de vente » de l'établissement, de 0 % à 1 000 % avec deux décimales, 0 % au départ, réglage daté en ajout seul, donnée de l'établissement ; une catégorie de produits peut porter le sien, qui prime ; le prix exact vaut prix d'achat × (1 + bénéfice) × (1 + taux de TVA de la vente), calculé en décimales exactes et jamais arrondi avant la formule (" + D + ", S005).", ['S005'])],
    57: [("      - Un produit ou un article d'un établissement « Restauration » a un seul prix TTC, le même sur place et à emporter, sa TVA et son HT suivant le taux du mode de chaque vente ; le barème, « Essayer le barème » et le seuil de revente à perte de sa fiche prennent le plus haut de ses deux taux ; à la vente, le seuil prend le taux de la ligne (" + D + ", S006).", ['S006'])],
    63: [("    - En Guadeloupe, en Martinique et à La Réunion, du 01/03/2025 au 31/12/2027, les produits de la liste de l'art. 50 duodecies de l'annexe IV au CGI (III pour La Réunion, IV pour la Guadeloupe et la Martinique) sont exonérés (loi n° 2025-127, art. 45 ; BOFiP, BOI-TVA-GEO-20-20, § 67) : la fiche du produit porte la case « Produit de première nécessité (liste de l'art. 50 duodecies) », que l'établissement coche ; sa vente prend alors ce motif d'exonération daté, sans TVA, jusqu'au 31/12/2027 inclus, puis le taux de sa fiche ; la liste se relit à chaque arrêté qui la change (" + D + ", S018).", ['S018'])],
    88: [("    - Répartir « par cumul » un montant M sur des parts de poids b(1) … b(n), de somme B : les parts se prennent dans l'ordre des lignes du document (pour un partage entre taux, dans l'ordre des taux croissants) ; le cumul de k vaut arrondi(M × (b(1) + … + b(k)) ÷ B), au centime le plus proche, un demi-centime exact au centime supérieur, et la part de k est la différence de deux cumuls ; si B = 0, toutes les parts sont nulles. Cette règle vaut partout où une règle dit « par cumul », hors la répartition des encaissements, qui dit son propre ordre des parts (voir « TVA exigible et régimes de TVA », « Répartition des encaissements ») (" + D + ", S002).", ['S002'])],
    138: [("  - TVA sur la marge (biens d'occasion) : voir « TVA sur la marge » (`tva-sur-la-marge.md`).", ['partage'])],
}

bloc = list(range(139, 167))  # « TVA sur la marge (biens d'occasion) », l. 139 à 166
dep = {n: (N, k) for k, n in enumerate(bloc)}

l57 = lire(F)[56]
a57 = "en cumul dans l'ordre des taux croissants, chaque part arrondie au centime le plus proche (un demi-centime exact au centime supérieur), et chaque part"
assert l57.count(a57) == 1 and l57.endswith("TVA 0,96 €).")
rep[57] = (l57.replace(a57, "par cumul dans l'ordre des taux croissants, chaque cumul arrondi au centime le plus proche (un demi-centime exact au centime supérieur), et chaque part")[:-1] + " (" + D + ", S002).",
           ['S002'], "« chaque part arrondie » (c'est chaque cumul qui s'arrondit)")

old, new, anciennes, nouvelles = construire(F, rep=rep, ins=ins, dep=dep,
                                            verifier_contre={139: "  - TVA sur la marge (biens d'occasion)",
                                                             166: "    - L'option pour le régime général",
                                                             167: "  - Sommes enregistrées"})

# Nouveau fichier né du partage
entete = [
    '---',
    *old[1:9],  # même front matter (paths) que prix-et-tva.md
    '---',
    '# TVA sur la marge',
    '',
    "Suite de « Prix et TVA des ventes » (`prix-et-tva.md`), partagée le 19/12/2026 pour rester sous 40 000 caractères : les références à ce thème valent pour les deux fichiers, et ses règles sont de celles-là. Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.",
    '',
    "## Décisions de l'éditeur",
    '',
    '- Prix et TVA des ventes, suite :',
]
assert old[0] == '---' and old[9] == '---'
newN = list(entete)
nouvellesN = [{'nouvelle': f'{N}:{i + 1}', 'S': ['partage'],
               'origine': ('front matter repris de prix-et-tva.md' if 1 <= i <= 8 else 'en-tête du fichier né du partage')}
              for i in range(len(entete))]
venues = []
for n in bloc:
    newN.append(old[n - 1])
    venues.append({'nouvelle': f'{N}:{len(newN)}', 'ancienne': f'{F}:{n}', 'etat': 'déplacée'})
for a in anciennes:
    if a['etat'] == 'déplacée':
        k = bloc.index(a['ligne'])
        a['nouvelle'] = f'{N}:{len(entete) + k + 1}'
        del a['_cible']

ecrire(F, new)
ecrire(N, newN)
ecrire_journal(F, anciennes, nouvelles)
ecrire_journal(N, [], nouvellesN, extra={
    'note': "Fichier né du partage de prix-et-tva.md (19/12/2026) ; ses lignes venues de prix-et-tva.md sont dites « déplacée » dans le journal de prix-et-tva.md.",
    'lignes_venues_de_prix_et_tva': venues})
print('ok', F, len(old), '->', len(new), ';', N, len(newN))
