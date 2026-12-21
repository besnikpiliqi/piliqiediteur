---
paths:
  - "app/**"
  - "bootstrap/**"
  - "config/**"
  - "resources/**"
  - "routes/**"
  - "tests/**"
  - ".github/**"
---
# Sécurité du code

Suite de « Développement » (`developpement.md`, « Sécurité »). Décisions de l'éditeur sur les secrets, la protection des formulaires, l'affichage des textes, le stockage des fichiers et les témoins de session ; la sécurité des tables est dans `tables-de-la-base.md`. Une nouvelle décision de ce thème s'écrit ici, à la place de celle qu'elle change.

## Secrets, formulaires et connexions chiffrées

- Aucune protection n'est jamais coupée « pour tester ».
- La protection des formulaires (CSRF) n'est jamais coupée, sauf pour les adresses qui reçoivent les avis signés d'un prestataire (paiement en ligne, plateforme agréée de la facture électronique), dont la signature se vérifie à la place, et pour l'adresse des rapports de violation de la politique de contenu (`ecrans.md`), qui n'écrit qu'un journal du système, bornée en taille et en nombre (décision de Claude).
- La vérification des connexions chiffrées (TLS) n'est jamais coupée : la CI refuse `verify => false` et ses variantes.
- En production, la connexion à la base vérifie le certificat de l'hébergeur (`sslmode=verify-full` et `sslrootcert`, le certificat racine de l'hébergeur, ou `system` s'il vient d'une autorité publique) ; `config/database.php` impose ces deux valeurs quand l'environnement est la production, sans les lire d'une variable, et la CI vérifie ce fichier (décision de Claude).
- Le mode débogage est toujours éteint en production ; aucun fichier `.env` n'est dans le dépôt.
- À chaque envoi, la CI cherche les secrets oubliés (`gitleaks`) et les failles connues des paquets (`composer audit`, `npm audit`).
- En production, les secrets sont dans le coffre de l'hébergeur, jamais dans un fichier lisible par tous.

## Textes affichés

- Sur tout texte tapé par un utilisateur ou reçu de l'extérieur, sont interdits `->html()`, `{!! !!}`, `HtmlString`, `->markdown()`, `Str::markdown()`, `Str::inlineMarkdown()` et `x-html` d'Alpine : le HTML se fait dans une vue Blade avec `{{ }}`, qui neutralise tout ; un tel texte n'entre jamais dans le corps Markdown d'un e-mail (précisée par Claude).
- Les rares exceptions (un graphique dessiné par PILIQI lui-même) sont listées dans un fichier que la CI vérifie ; toute autre utilisation fait échouer la CI.
- PDF : le chargement de fichiers extérieurs et le PHP du moteur sont toujours coupés, et le moteur ne lit des fichiers locaux que dans le dossier des ressources du PDF (précisée par Claude).
- La politique de contenu des en-têtes de sécurité (`ecrans.md`) fait refuser au navigateur tout script imprévu, même si une injection passait.

## Fichiers

- PDF, logos, fichiers reçus et sauvegardes vont dans un stockage objet compatible S3, chez l'hébergeur de PILIQI, en France (`outillage.md`) ; le disque du serveur ne garde que des fichiers temporaires.
- Les compartiments sont privés, sans adresse publique. Un fichier se télécharge seulement à travers PILIQI, qui vérifie les droits à chaque fois, au plus par un lien signé de quelques minutes créé après cette vérification.
- Chaque fichier se range sous `<préfixe tiré au hasard de sa société>/<uuid du fichier>`, jamais sous le nom du client, du document, de l'établissement ni de la société (`developpement.md`) ; une pièce de l'éditeur, sous le préfixe de l'éditeur (précisée par Claude).
- Les pièces à garder dix ans sont dans un compartiment verrouillé (Object Lock, mode conformité) : personne, pas même un pirate qui aurait les clés du serveur, ne peut les effacer avant leur terme (décision de Claude, option recommandée, pour l'entrée, la durée et le chiffrement) :
  - un fichier y entre quand sa pièce devient définitive : émission d'un document, validation d'un achat ou d'une charge, réception d'un fichier que `emails-audit-fichiers.md` garde dix ans, remise d'un livrable ou d'un document établi après la clôture ; un fichier d'un brouillon ou d'une charge pas encore validée reste dans un compartiment sans verrou ;
  - son verrou court jusqu'au terme de `conservation-et-effacements.md` : dix ans après la clôture de l'exercice qu'il concerne, ou après le jour où il est établi s'il l'est après elle ; posé à l'entrée pour dix ans, il est prolongé à la clôture ;
  - chaque fichier d'une société y est chiffré par une clé propre à sa société, gardée dans le coffre de l'hébergeur, hors du compartiment ; « Effacer maintenant » (`donnees-personnelles.md`) détruit cette clé, ce qui rend illisibles les fichiers de la société encore verrouillés, que le compartiment efface ensuite à leur terme ;
  - les pièces de l'éditeur (factures et avoirs de PILIQI, attestation de départ) y sont chiffrées par une clé de l'éditeur ; leur verrou court dix ans après la fin de l'exercice de l'éditeur où elles sont nées (`abonnements.md`), et « Effacer maintenant » ne les touche pas.
- Les pièces de la vérification de la société et celles d'une demande de récupération ou de transfert forcé, chiffrées par une clé de l'éditeur, sont dans un compartiment à part, sans verrou, et s'effacent à leur terme (`conservation-et-effacements.md`, `administration-de-l-editeur.md`).
- Les sauvegardes sont dans un autre compartiment, dans une autre zone de disponibilité de la région de Paris (`outillage.md`), versionné et verrouillé (Object Lock, mode conformité, 30 jours), avec des clés qui écrivent sans effacer ; chacune, avec ses versions anciennes, s'efface d'elle-même 30 jours après son écriture, par la règle de cycle de vie du compartiment, et une donnée effacée en disparaît à ce terme, ce que disent la liste fermée de `conservation-et-effacements.md` et la politique de confidentialité (décision de Claude, option recommandée).
- Tests : faux disque, aucun appel au réseau.

## Témoins de session

- Le témoin de session est réservé au site et invisible pour les scripts (`Secure`, `HttpOnly`, `SameSite=Lax`, `Path=/`, sans `Domain`, nom préfixé `__Host-`) ; le contenu de la session est chiffré en base ; `config/session.php` fixe ces valeurs et `encrypt` à `true` en production, sans les lire d'une variable, et la CI vérifie ce fichier (précisée par Claude). `Lax`, et non `Strict`, laisse arriver connecté le retour de Stripe Connect et les liens des e-mails.
- Le navigateur n'ouvre PILIQI qu'en HTTPS et refuse de l'afficher dans le cadre d'un autre site (`ecrans.md`, « En-têtes de sécurité »).
