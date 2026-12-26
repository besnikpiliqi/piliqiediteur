import sys, re
p = sys.argv[1]
t = open(p, encoding="utf-8").read()
def rep(old, new):
    global t
    n = t.count(old)
    if n != 1:
        raise SystemExit("ECHEC (%d) : %s" % (n, old[:70]))
    t = t.replace(old, new)

rep("- Ordonnance n° 45-2138 du 19/09/1945, art. 2, 7, 22 et 24 : lue en entier, version en vigueur au 10/01/2022 (dernière mise à jour du texte au 06/11/2020), copie publiée par le ministère de l'Enseignement supérieur ; Légifrance refuse la lecture automatique. Copie : `sources/ord45/ordonnance-45-2138.txt`, lignes 632 à 727.",
    "- Ordonnance n° 45-2138 du 19/09/1945, art. 2, 22 et 24 : lus, version en vigueur au 10/01/2022 (dernière mise à jour du texte au 06/11/2020), copie publiée par le ministère de l'Enseignement supérieur ; Légifrance refuse la lecture automatique. Copie : `sources/ord45/ordonnance-45-2138.txt`, lignes 34 à 60 et 632 à 727. Les art. 22 et 24 se relisent dans leur version en vigueur avant le lot du code.")
rep("(WebLex, 07/05/2021, et Lexis Veille)", "(WebLex, 07/05/2021)")
rep("4. Honoraires (art. 24) : ils sont convenus par écrit avec le client, librement et avant la mission. Dans PILIQI, c'est la lettre de mission (décret 2012-432, art. 151), qui joue donc le rôle d'un devis. Les honoraires complémentaires (liés à un objectif) sont permis, mais jamais pour la tenue, la révision, la présentation des comptes (art. 2, 1er et 2e alinéas), ni pour une mission qui sert à fixer l'assiette fiscale ou sociale du client. Les règles de PILIQI ne le disent pas encore : production-comptable-du-cabinet.md:28 et equipe-du-cabinet.md:67 proposent les honoraires complémentaires sans cette limite.",
    "4. Honoraires (art. 24) : ils sont convenus par écrit avec le client, librement et avant la mission. Dans PILIQI, c'est la lettre de mission (décret 2012-432, art. 151), qui joue donc le rôle d'un devis. Les « honoraires complémentaires » de l'art. 24 s'ajoutent aux honoraires de diligence et dépendent de la réalisation d'un objectif fixé à l'avance (honoraires de résultat). Ils sont permis, mais jamais pour la révision, l'attestation ou la tenue des comptes (art. 2, 1er et 2e alinéas), ni pour une mission qui sert à fixer l'assiette fiscale ou sociale du client. Un travail en plus, convenu par écrit, reste un honoraire de diligence et se facture toujours. Les règles de PILIQI ne font pas cette différence : production-comptable-du-cabinet.md:28 et equipe-du-cabinet.md:67 parlent d'« honoraires complémentaires » sans dire s'il s'agit de résultat ou de travail en plus, ni poser cette limite.")
rep("- Acomptes : garder. C'est la « provision sur honoraires » des cabinets, facturée en facture d'acompte.",
    "- Acomptes : adapter (selon Q2). Un acompte désigne toujours le devis qu'il paie (documents-de-vente.md:109). Sans devis, la « provision sur honoraires » d'un cabinet désigne la lettre de mission du dossier, se propose dans « Honoraires à facturer » et donne une facture d'acompte (un reçu d'acompte à un particulier) que la facture de la période déduit.")
rep("- Chantiers, location, hébergement, restauration, livre de police et objets d'occasion : ne pas proposer. Ce sont les cinq cases qu'un cabinet n'a pas (partie 4). Elles n'ont aucun lien avec la profession, et la location fait garder au cabinet des fonds pour un tiers (dépôts de garantie), ce que l'art. 22, 4e alinéa, exclut.",
    "- Les six cases d'activité (« Revente d'articles », « Objets d'occasion », « Restauration », « Hébergement », « Chantiers », « Location ») : ne pas proposer (question Q5). La création d'un établissement du cabinet n'en montre aucune, « La société » dit « Aucune activité », et la base refuse toute activité dans une société de type cabinet. Aucune n'a de lien avec la profession, et la location ferait garder au cabinet des fonds pour un tiers (dépôts de garantie), ce que l'art. 22, 4e alinéa, exclut.\n- Avec elles disparaît ce qu'elles ouvrent : chantiers, location, hébergement, restauration, livre de police et objets d'occasion (ne pas proposer).")
rep("« Honoraires à facturer » s'adapte à l'art. 24 : un honoraire complémentaire ne se propose pas sur une mission comptable ou déclarative.",
    "« Honoraires à facturer » s'adapte à l'art. 24 : un honoraire de résultat (lié à un objectif) ne se propose pas sur une mission comptable ou déclarative ; un travail en plus, convenu par écrit, se propose toujours.")
rep("c'est aussi ce que le lot W27 prévoit pour tout établissement sans caisse.",
    "c'est aussi ce que propose le lot W27 pour tout établissement sans caisse (« Sans caisse active » : une espèce se note depuis sa fiche, sous ses plafonds, et va dans « Hors des caisses » de la clôture du jour) ; à aligner sur la version que l'éditeur acceptera.")
rep("- a (recommandée) : pas de devis dans un établissement du cabinet, car la lettre de mission tient lieu d'accord écrit sur les honoraires. L'Essentielle,",
    "- a (recommandée) : pas de devis dans un établissement du cabinet, car la lettre de mission tient lieu d'accord écrit sur les honoraires ; une provision sur honoraires (acompte) désigne alors la lettre de mission, au lieu d'un devis. L'Essentielle,")
rep("Il y a 50 fonctions étudiées dans le fichier JSON : 18 « garder », 15 « adapter » et 17 « ne pas proposer ».",
    "Il y a 50 fonctions étudiées dans le fichier JSON : 17 « garder », 16 « adapter » et 17 « ne pas proposer ».")

debut = t.index("## 5. Règles à changer")
fin = t.index("## 6. Questions à l'éditeur")
s5 = '''## 5. Règles à changer (textes proposés)

Chaque ligne donne l'endroit, puis le texte proposé, court, avec sa marque. « Selon Qn » : le texte suit l'option a de la question n et change avec la réponse.

Caisse et validation
1. `caisse-et-clotures.md:17` : à la fin, ajouter « Un établissement d'un cabinet d'expertise comptable n'a jamais de caisse, ni caisse personnelle, ni ticket, ni comptage, ni ticket Z à imprimer : il garde le registre signé de ses factures, avoirs, paiements et événements et ses clôtures automatiques, comme tout établissement sans caisse ; la base refuse toute caisse dans un établissement d'un cabinet (décision de l'éditeur, précisée par Claude, option recommandée). » Le reste de la ligne suit le lot W27.
2. `caisse-et-clotures.md:18` : « … une caisse personnelle à son nom, jamais dans un établissement d'un cabinet (décision de l'éditeur). »
3. `inscription-et-verification.md:67` : ajouter « À la validation d'un cabinet, à la création ou à la réouverture d'un de ses établissements et dans « Changer votre formule et vos options », la case « Caisse au comptoir » ne se montre pas, ni l'« À faire » « n'a pas de caisse », ni « Activer la caisse » (décision de l'éditeur, précisée par Claude, option recommandée). »
4. `caisse-et-clotures.md:119` (selon Q1) : ajouter « Dans un établissement d'un cabinet, un paiement en espèces se note sur la facture, sans caisse, et entre dans la clôture automatique du jour (décision de Claude, option recommandée). »
5. `comptabilite-cloture-banque-et-tresorerie.md:49` (selon Q1) : ajouter « Dans un cabinet, la ligne des espèces des caisses devient « Espèces notées, non remises en banque » (décision de Claude, option recommandée). »
6. `societe-et-etablissements.md:96` : « Chacun garde sa caisse quand il en a une (jamais dans un cabinet), ses stocks… (décision de l'éditeur). »
7. `inscription-et-verification.md:72` : « Factures et mentions, registre sécurisé, clôtures, e-reporting et archivage valent pour tout établissement, cabinet compris ; un cabinet n'a jamais de caisse (décision de l'éditeur, précisée par Claude, option recommandée). »

Activités et menus
8. `cabinets.md:24` (selon Q5) : « … y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation, calcul ligne par ligne, avoirs, paiements, relances, registre sécurisé et clôtures automatiques, facture électronique), sans aucune activité et jamais de caisse (décision de l'éditeur, précisée par Claude, option recommandée). »
9. `inscription-et-verification.md:71` (selon Q5) : même changement (« sans aucune activité et jamais de caisse »).
10. `activites-et-limites.md:18` (selon Q5) : ajouter « Un établissement d'un cabinet d'expertise comptable n'a aucune activité : sa création ne montre aucune case, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée). »
11. `activites-et-limites.md:34` (selon Q2 pour les devis) : ajouter « Un établissement d'un cabinet n'a ni caisse, ni ticket, ni article fabriqué, ni devis, ni facture récurrente, ni remise de fidélité, ni poste reconnu (décision de l'éditeur, précisée par Claude, option recommandée). »
12. `ecrans.md:101` (selon Q2 pour « Devis ») : retirer « « Les caisses » » pour un cabinet : « … celui d'un cabinet n'a ni « Caisse », ni « Les caisses », ni « Réglages de la caisse », ni « Devis », ni « Produits », ni « Postes reconnus » (décision de l'éditeur, précisée par Claude, option recommandée). »
13. `ecrans.md:102` : ajouter « … ni « Les caisses », ni « Achats et dépenses » (décision de l'éditeur, précisée par Claude, option recommandée). »

Équipe et clients
14. `cabinets.md:25` (selon Q3) : « Y facturent son propriétaire, là où il coche « J'émets les factures d'honoraires ici », et les membres du cabinet à qui il y coche les autorisations de facturation ; aucun compte d'un cabinet ne vend jamais chez un client (décision de Claude, option recommandée). »
15. `comptes-et-equipe.md:33` (selon Q3) : ajouter « Dans un établissement d'un cabinet, la case se dit « J'émets les factures d'honoraires ici » et ne donne aucune caisse personnelle (décision de Claude, option recommandée). »
16. `equipe-du-cabinet.md:15` : ajouter « Dans un établissement du cabinet, la fenêtre des autorisations ne montre que celles qui y ont un objet (clients, factures, avoirs, paiements, relances, services, factures reçues, notes de frais, téléchargements), jamais celles de la caisse, de la vente sans stock, du bon d'avoir, des articles fabriqués ni des postes reconnus (décision de Claude, option recommandée). »
17. `connexion-et-securite.md:76` : ajouter « Un établissement d'un cabinet n'a pas de postes reconnus (décision de Claude, option recommandée). »
18. `cabinets.md:26` : ajouter « Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier » (décision de Claude, option recommandée). »
19. `catalogue.md:89` : ajouter « Dans la société d'un cabinet, la page « Fournisseurs » ne montre pas les colonnes des achats validés et des avoirs fournisseur (décision de Claude, option recommandée). »
20. `catalogue.md:57` : ajouter « Dans un établissement d'un cabinet, « Prestation immatérielle » est cochée d'office (décision de Claude, option recommandée). »

Documents et honoraires
21. `devis.md:32` (selon Q2) : « Un cabinet n'a pas de devis : le médiateur de la consommation s'imprime sur la lettre de mission d'un client particulier (décision de Claude, option recommandée). »
22. `documents-de-vente.md:109` (selon Q2) : ajouter « Dans un établissement d'un cabinet, un acompte (provision sur honoraires) désigne la lettre de mission du dossier au lieu d'un devis (décision de Claude, option recommandée). »
23. `abonnements-formules.md:24` : « … les factures récurrentes sont dans chaque formule, hors un établissement d'un cabinet, où « Honoraires à facturer » les remplace (décision de Claude, option recommandée). »
24. `production-comptable-du-cabinet.md:28` et `equipe-du-cabinet.md:67` : « Un honoraire de résultat (honoraire complémentaire lié à la réalisation d'un objectif fixé à l'avance) ne se propose ni ne se facture sur une mission de tenue, de révision ou d'attestation des comptes, ni sur une mission qui fixe l'assiette fiscale ou sociale du client ; un travail en plus, convenu par écrit, se facture toujours (ordonnance n° 45-2138, art. 24) (décision de Claude, option recommandée). »

Abonnement
25. `abonnements-formules.md:27` : ajouter « Un cabinet n'a jamais l'option « Caisses » ; sa fenêtre « Changer votre formule et vos options » dit ce que chaque formule apporte à un cabinet (décision de l'éditeur, précisée par Claude, option recommandée). » et, selon Q2, « Un cabinet choisit entre la Simple, l'Étendue et la Complète ; l'Essentielle ne lui est pas proposée (décision de Claude, option recommandée). »
26. `abonnements-formules.md:33` : à l'option « Caisses » écrite par le lot W27, ajouter « jamais pour un cabinet d'expertise comptable (décision de l'éditeur). »

Tableau de bord et comptabilité
27. `tableau-de-bord.md:17` : ajouter « Le tableau de bord d'un établissement du cabinet montre les honoraires facturés, encaissés, à encaisser et en retard, avec « Nouvelle facture » ; ni ticket, ni panier moyen, ni carte « Caisses » ; son « À faire » n'a aucune entrée de caisse, de stock ni de poste reconnu (décision de l'éditeur, précisée par Claude, option recommandée). »
28. `tableau-de-bord.md:84` : ajouter « Dans un établissement d'un cabinet, seuls les chiffres et graphiques des factures se montrent (décision de Claude, option recommandée). »
29. `comptabilite.md:15` (selon Q4) : ajouter « Dans un cabinet, la tenue se choisit entre « Tenue dans PILIQI » et « Tenue hors de PILIQI », par le propriétaire seul ; un dossier au SIREN du cabinet est refusé (ordonnance n° 45-2138, art. 22) (décision de Claude, option recommandée). »

'''
t = t[:debut] + s5 + t[fin:]
open(p, "w", encoding="utf-8").write(t)
print("md OK")
