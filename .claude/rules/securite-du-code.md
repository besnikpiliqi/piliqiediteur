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
- La protection des formulaires (CSRF) n'est jamais coupée, sauf pour les adresses qui reçoivent les avis signés d'un prestataire (paiement en ligne, plateforme agréée de la facture électronique), dont la signature se vérifie à la place.
- La vérification des connexions chiffrées (TLS) n'est jamais coupée : la CI refuse `verify => false` et ses variantes.
- Le mode débogage est toujours éteint en production ; aucun fichier `.env` n'est dans le dépôt.
- À chaque envoi, la CI cherche les secrets oubliés (`gitleaks`) et les failles connues des paquets (`composer audit`, `npm audit`).
- En production, les secrets sont dans le coffre de l'hébergeur, jamais dans un fichier lisible par tous.

## Textes affichés

- Sur tout texte tapé par un utilisateur ou reçu de l'extérieur, sont interdits `->html()`, `{!! !!}`, `HtmlString` et `->markdown()` : le HTML se fait dans une vue Blade avec `{{ }}`, qui neutralise tout.
- Les rares exceptions (un graphique dessiné par PILIQI lui-même) sont listées dans un fichier que la CI vérifie ; toute autre utilisation fait échouer la CI.
- PDF : le chargement de fichiers extérieurs et le PHP du moteur sont toujours coupés.
- La politique de contenu des en-têtes de sécurité (`ecrans.md`) fait refuser au navigateur tout script imprévu, même si une injection passait.

## Fichiers

- PDF, logos, fichiers reçus et sauvegardes vont dans un stockage objet compatible S3, chez l'hébergeur de PILIQI, en France (`outillage.md`) ; le disque du serveur ne garde que des fichiers temporaires.
- Les compartiments sont privés, sans adresse publique. Un fichier se télécharge seulement à travers PILIQI, qui vérifie les droits à chaque fois, au plus par un lien signé de quelques minutes créé après cette vérification.
- Chaque fichier porte un nom tiré au hasard (son uuid), jamais le nom du client ni du document.
- Les documents à garder dix ans sont dans un compartiment verrouillé (Object Lock, mode conformité) : personne, pas même un pirate qui aurait les clés du serveur, ne peut les effacer avant dix ans.
- Les pièces de la vérification de la société, effacées sous 30 jours, sont dans un compartiment à part, sans verrou.
- Les sauvegardes sont dans un autre compartiment, sur un autre site, avec des clés qui permettent d'écrire mais pas d'effacer.
- Tests : faux disque, aucun appel au réseau.

## Témoins de session

- Les témoins de session sont chiffrés, réservés au site et invisibles pour les scripts (`Secure`, `HttpOnly`, `SameSite`) ; le navigateur n'ouvre PILIQI qu'en HTTPS et refuse de l'afficher dans le cadre d'un autre site (`ecrans.md`, « En-têtes de sécurité »).
