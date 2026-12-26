import sys
sys.path.insert(0, "/tmp/claude-0/s/776445562285/scratchpad/consolidation/scripts-B")
from lib import construire, lire, mention, add_mention, sub

NOM = "outillage.md"
A = lire(NOM)
L = lambda n: A[n - 1]

ops = {}
apres = {}

# S255 (et S250) : état de chaque service extérieur, l. 30 fondue dans l. 28
ops[28] = ("repl", [(
    "    - chaque service extérieur du cahier se soumet à l'éditeur, un par un, avant le début du code ; leur état se lit ici : "
    "acceptés, SUPER PDP (plateforme agréée) et Stripe (paiement d'une facture par un lien, voir « Intégrations et paiement en "
    "ligne ») ; refusés, l'API publique, ses webhooks et OAuth 2.0, les connecteurs vers d'autres outils et la lecture automatique "
    "des pièces (OCR), qui restent hors de PILIQI, leurs écrans sortis de la maquette (décision de l'éditeur du 15/12/2026) ; "
    "ouverts, la signature électronique eIDAS, l'agrégateur bancaire, la réception d'e-mails, les plateformes agréées autres que "
    "SUPER PDP, l'authentification unique (SSO) et les outils de l'éditeur (Q25.7, ci-dessous) ; un service ouvert reste hors de "
    "PILIQI, simulé seulement dans la maquette ; le site de chaque service accepté s'inscrit dans la règle des formulaires "
    "(`ecrans.md`) " + mention(["S250", "S255"]) + ".", [28], [30])],
    ["S250", "S255"], "« le plan de construction en tient la liste » : l'état de chaque service se lit ici")
ops[30] = ("drop", ["S255"], None, "rien : la décision du 15/12/2026 est dans la ligne « chaque service extérieur du cahier »")

# S266 : collation du fournisseur intégré
ops[41] = ("repl", [add_mention(sub(L(41), [(
    "avec la collation déterministe C.UTF-8, en production comme en test et en CI ;",
    "avec la collation déterministe C.UTF-8 du fournisseur intégré de PostgreSQL (`LOCALE_PROVIDER builtin`, `BUILTIN_LOCALE 'C.UTF-8'`), la même en production, en test et en CI, sous Windows comme sous Linux, contrôlée par `caisse:diagnostiquer` ;")]),
    mention(["S266"]))], ["S266"], "rien : seul le fournisseur de la collation est précisé")

# S256 : paquets à jour au premier lot, puis versions correctives des failles
M256 = mention(["S256"], editeur=True)
ops[70] = ("repl", ["  - Paquets : au premier lot du code (L01), avant tout écran nouveau, les paquets passent à leur dernière version, "
    "version majeure comprise (Filament 5, Livewire 4, Pest 5 avec PHPUnit 13), après l'analyse de ce qui change, et la CI passe "
    "tout ; `ecrans.md` (« En-têtes de sécurité ») se relit au même lot pour Livewire 4. Ensuite, pendant le développement, aucune "
    "mise à jour, sauf à la demande de l'éditeur ou une version corrective qui corrige une faille publiée, appliquée dans un commit "
    "à part ; hors ces mises à jour, seul `composer install` sert, jamais `composer update`, et un `composer.lock` ou des fichiers "
    "publiés de Filament changés par l'environnement se remettent tels qu'ils sont commités " + M256 + "."],
    ["S256"], "« aucune mise à jour pendant le développement » sans exception, et l'écriture des écrans sur Filament 3, sans correctif après le 01/01/2027")
ops[71] = ("repl", ["  - Une CI rouge ne se répare que si elle vient du code de PILIQI : la faille d'un paquet laisse « Audit des "
    "dépendances » rouge, comme alerte, sans blocage, jusqu'à la version corrective du paquet qui la corrige (ci-dessus, "
    "« Paquets ») ; tant qu'il n'y en a pas, rien ne se répare, et chaque compte rendu la signale en une ligne " + M256 + "."],
    ["S256"], "« sans réparation » d'une faille même quand sa version corrective existe")

# S265 : articles 19 et 20 de l'ordonnance n° 2025-1247
ops[78] = ("repl", [add_mention(L(78) + " Les articles 19 et 20 de l'ordonnance n° 2025-1247 (directives (UE) 2025/516 et "
    "2025/1539) entrent en vigueur le 01/07/2028 et le 01/07/2030 : le lot qui code la TVA de chaque partie touchée relit leurs "
    "articles du CIBS et les écrit en versions des règles fiscales datées (`developpement.md`, « Versions des règles fiscales »), "
    "appliquées d'elles-mêmes à leur date.", mention(["S265"]))], ["S265"], "")

# S264 : où se sert la page de l'état du service
apres[80] = [([
    "  - Ce serveur est une petite instance Scaleway, dans une autre zone de disponibilité de fr-par que le logiciel, sous son "
    "propre sous-domaine, qui sert une page statique ; un contrôle de cette instance appelle chaque minute une adresse de santé "
    "de PILIQI et écrit la disponibilité du jour ; les incidents s'écrivent depuis l'espace de l'éditeur, par un opérateur, et "
    "s'inscrivent au journal de l'éditeur ; la page ne porte aucune donnée d'une société " + mention(["S264"], editeur=True) + "."
], ["S264"])]

notes = [
    "S256 : la synthèse vise « remplacer l. 72 » et « ajouter » ; la règle contredite est l. 70 (aucune mise à jour) et l. 71 (faille sans réparation) ; l. 72 (dernières versions à la mise en production) reste vraie et reste inchangée.",
    "S264 : écrit après l. 80 comme suite de « La page de l'état du service est servie par un serveur à part », sans répéter son début.",
]
construire(NOM, ops, apres, notes)
