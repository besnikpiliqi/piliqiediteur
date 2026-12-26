import re
T = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2'
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement'
t = open(f'{T}/avant/tableau-de-bord.ecrans.md', encoding='utf-8').read()
# 1. en-tête paths retiré (l'assembleur l'écrit, R05)
assert t.startswith('---\n')
t = t[t.index('\n---\n', 4) + 5:]
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:80], t.count(old))
    t = t.replace(old, new)
ECART = "image à refaire accepter (protocole, point 8)."
# 2. tête : le relevé incomplet (ancien point ouvert 18) et l'écart commun (ancien 15)
rep("- 373 gestes dessinés que le relevé ne porte pas, rangés sous leur geste à la fin de chaque écran : 221 numéros ou lignes de documents, 21 noms de produits, 131 autres (raccourcis, filtres, cases, gestes et « Voir » de l'« À faire », chacun rendu à son entrée).",
    "- 373 gestes dessinés que le relevé ne porte pas, rangés sous leur geste à la fin de chaque écran : 221 numéros ou lignes de documents, 21 noms de produits, 131 autres (raccourcis, filtres, cases, gestes et « Voir » de l'« À faire », chacun rendu à son entrée) ; ils s'ajoutent au relevé au prochain passage de `outils/donnees_ecrans.py`, rien à trancher par l'éditeur.\n- Écrans E3.8 à N9.8 : `tableau-de-bord.ecrans-2.md`, même forme.\n- Écart de la maquette, sur chaque page de tableau de bord : la carte « Cette année » est dessinée sans comparaison ; le code suit `tableau-de-bord.md:29` (l'année comparée à l'année précédente arrêtée au même jour) ; " + ECART)
# 3. catalogue : renvois renumérotés et écarts à côté de leur geste
rep("jamais un administrateur (point ouvert 20)", "jamais un administrateur (écart de la maquette, E22.9)")
rep("| anonymiser | aucune colonne : point ouvert 7 | — | — |", "| anonymiser | aucune colonne : point ouvert 8 | — | — |")
rep("m dépôt-vente (point ouvert 8)", "m dépôt-vente (le dépôt dans le livre de police de l'établissement, etablissement/livre-de-police ; écart de la maquette, E12.6)")
rep("« Reconnecter » ne se code pas dans le panneau (point ouvert 19)", "« Reconnecter » ne se code pas dans le panneau (point ouvert 4)")
rep("\n### C21b.1 ", """
Écarts de la maquette sur les gestes du catalogue :

- N1 : « Déconnexion » est dessinée parmi les raccourcis sur 23 pages ; le code suit `ecrans.md:79` (dans le menu du compte seulement, F11.1) ; """ + ECART + """
- N8, N12e, A4 : « Toutes les factures » mène à « Créer Facture », le « Voir » des avoirs à « Nouvel avoir », et « Voir les chiffres » d'E23.9 à N9.8 « Chiffres détaillés d'un graphique » (`images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html`, de societe/tableau-de-bord) ; le code suit `tableau-de-bord.md:19` (la liste, jamais une création) et `:87` (le tableau du graphique sur la page) ; """ + ECART + """
- N12o : E22.9 dessine la carte « Jeton [nom] » d'une API et « Ouvrir le jeton » ; le code suit `api-et-webhooks.md:16` (aucun jeton, aucun écran de l'API) : ni carte ni bouton ; """ + ECART + """

### C21b.1 """)
# 4. écarts à côté de leur écran
rep("fiches à anonymiser (carte « À anonymiser » avant le règlement de la facture : point ouvert 26).",
    "fiches à anonymiser.\n- Écart de la maquette : la carte « À anonymiser » dit que la fiche s'anonymisera une fois sa facture due réglée, avant ce règlement ; le code suit `tableau-de-bord.md:57` (l'entrée ne naît qu'une fois la facture réglée, le devis répondu ou le brouillon clos) ; " + ECART)
rep("États : complet ; sans « Je vends moi-même ici » (« Émettre », « Facturer » de cette page : point ouvert 21) ; carte d’un graphique.",
    "États : complet ; sans « Je vends moi-même ici » ; carte d’un graphique.\n- Écart de la maquette : une seule carte de graphique, sans les quatre chiffres clés, les filtres, « Ajouter un graphique », « Monter », « Descendre », la croix ni les dix-neuf graphiques ; le code suit `tableau-de-bord.md:69`–`83` ; " + ECART + "\n- Écart de la maquette : la page du propriétaire sans « Je vends moi-même ici » lui donne « Émettre » et « Facturer » dans son « À faire » ; le code suit `comptes-et-equipe.md:33` et `tableau-de-bord.md:33` (aucun geste de vente sans la case : ces entrées vont à son « À surveiller », avec « Voir ») ; " + ECART)
rep("- Qui le voit : propriétaire qui ne vend pas, établissement « Objets d’occasion ». États : dépôts à rendre, à prolonger, à régler.",
    "- Qui le voit : propriétaire qui ne vend pas, établissement « Objets d’occasion ». États : dépôts à rendre, à prolonger, à régler.\n- Écart de la maquette : le « Voir » d'un dépôt-vente (N12m) mène à E12.4, page de l'espace de la société, que le panneau n'ouvre pas ; le code suit `ecrans.md:73` et `livre-de-police-et-occasion.md:87` (le dépôt dans le livre de police de l'établissement) ; " + ECART)
rep("- Qui le voit : administrateur de tous les établissements. États : demande de données personnelles ; carte de jeton d’API (à ne pas coder).",
    "- Qui le voit : administrateur de tous les établissements. États : demande de données personnelles ; carte de jeton d’API (à ne pas coder : écart N12o, catalogue).\n- Écart de la maquette : l'administrateur y voit la demande d'une personne (« Ouvrir la demande ») et « Ouvrir la fiche » (anonymisation) ; le code suit `tableau-de-bord.md:55` et `catalogue.md:33` (au responsable, et au propriétaire, seulement) ; " + ECART)
rep("- L1 (1) : Ouvrir la fiche (refusé à l'administrateur : point ouvert 20).", "- L1 (1) : Ouvrir la fiche (refusé à l'administrateur : écart ci-dessus).")
rep("Ouvrir la demande ×1 (N12n, au responsable seul : point ouvert 20)", "Ouvrir la demande ×1 (N12n, au responsable seul : écart ci-dessus)")
rep("(compte à reconnecter : à l'« À faire » de l'espace de la société, point ouvert 19)", "(compte à reconnecter : à l'« À faire » de l'espace de la société, point ouvert 4)")
rep("`images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html` ; point ouvert 3).", "`images-module-24/N9.8-chiffres-detailles-graphique-tableau-bord.html` ; écart de la maquette, catalogue A4).")
rep("Reconnecter ×1 (N13, ne se code pas : point ouve", "Reconnecter ×1 (N13, ne se code pas : point ouve")
t = re.sub(r"Reconnecter ×1 \(N13, ne se code pas : point ouvert 19\)", "Reconnecter ×1 (N13, ne se code pas : point ouvert 4)", t)
rep("- Qui le voit : propriétaire du cabinet, dans l’établissement où il facture. États : établissement d’un cabinet : « Honoraires », jamais de caisse ni de devis.",
    "- Qui le voit : propriétaire du cabinet, dans l’établissement où il facture. États : établissement d’un cabinet : « Honoraires », jamais de caisse ni de devis.\n- Écart de la maquette : la page montre « Ventes du jour », le panier moyen, « Caisses » et « Nouveau devis » ; le code suit `tableau-de-bord.md:27` et `cabinets.md:99`–`100` (« Honoraires », sans caisse ni devis : N14) ; " + ECART)
rep("États : propriétaire qui ne vend pas : pas de « Caisse » (« Nouvelle facture » dessinée : point ouvert 21).",
    "États : propriétaire qui ne vend pas : pas de « Caisse ».\n- Écart de la maquette : « Nouvelle facture » est dessinée pour ce propriétaire sans « Je vends moi-même ici » ; le code suit `comptes-et-equipe.md:33` (ni « Caisse » ni « Nouvelle facture » sans la case) ; " + ECART)
assert 'point ouvert 19' not in t and 'point ouvert 20' not in t and 'point ouvert 21' not in t and 'point ouvert 26' not in t and 'point ouvert 3)' not in t
# 5. coupe à la frontière d'écran : E3.8 et la suite vont dans ecrans-2
i = t.index('\n### E3.8 ')
un, deux = t[:i + 1], t[i + 1:]
deux = ("# Tableau de bord de l'établissement · écrans et boutons, suite\n\n"
        "Suite de `tableau-de-bord.ecrans.md` (catalogue des gestes, conventions et écarts communs là) : les écrans E3.8 à N9.8, chacun avec ses boutons du relevé sous le code de leur geste et ses gestes dessinés hors du relevé.\n\n" + deux)
open(f'{S}/tableau-de-bord.ecrans.md', 'w', encoding='utf-8').write(un)
open(f'{S}/tableau-de-bord.ecrans-2.md', 'w', encoding='utf-8').write(deux)
print(len(un), len(deux))
