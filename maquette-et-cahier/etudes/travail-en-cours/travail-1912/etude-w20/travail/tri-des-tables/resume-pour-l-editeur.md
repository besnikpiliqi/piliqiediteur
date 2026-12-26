# Le tri de toutes les tables

**Résultat : 291 tables aujourd'hui, autant qu'avant.** Le tri en retire 36, mais le plan en oubliait 36 que vos règles demandent déjà. Ce compte peut encore bouger de quelques tables quand j'écrirai le détail de chaque activité (hébergement, chantiers, location).

## Pourquoi le nombre ne baisse pas

Deux mouvements se compensent :

- **36 tables partent.** Ce sont des doublons, ou des tables qui ne tiennent qu'une valeur et deviennent une simple colonne d'une autre table. Exemple : l'identifiant de connexion, le secret du code de connexion et le lien « Mot de passe oublié » vont tous dans la fiche du compte, au lieu d'avoir chacun leur table.
- **36 tables manquaient.** Vos règles décrivent déjà ces données, mais le plan n'avait aucune table pour les garder :
  - l'hébergement (hébergements, séjours et leurs lignes, taxe de séjour) ;
  - les chantiers ;
  - la location ;
  - les commandes aux fournisseurs ;
  - le dépôt-vente ;
  - la commission de 0,22 € (une ligne par paiement, le total du mois, les remboursements) ;
  - les comptes annuels, le bilan d'ouverture et les pièces internes de la comptabilité de la société ;
  - les appareils reconnus à la connexion, l'inscription au guichet unique de TVA, et d'autres encore.

Sans ces tables, le code ne pourrait pas faire ce que vos règles demandent.

## Les 36 tables qui partent

- **11 en double entre le cabinet et l'expert-comptable** (le travail d'hier) : les échanges de l'expert-comptable déclaré, la banque et les soldes du dossier, la CA3 et l'estimation de l'impôt en copie, et les « propositions d'écriture » (les écritures que PILIQI génère sont déjà le livre-journal : une vente ne compte pas deux fois).
- **15 doublons fondus dans une autre table.** Exemples :
  - les annulations avec la ligne qu'elles annulent ;
  - les pièces de l'établissement dans une seule table ;
  - les trois listes des fermetures de caisse en une ;
  - quatre listes d'autorisations en une seule.
- **10 qui deviennent une colonne d'une autre table.** Exemples : la clôture d'un exercice va dans la ligne de l'exercice, et les réglages d'un compte dans la fiche du compte.

Le détail, table par table et chacune avec sa raison, est dans le fichier tri-detail.md.

## Ce qui reste, et pourquoi c'est normal

PILIQI couvre beaucoup de choses à la fois :
- la facture, la caisse sécurisée, le stock et le livre de police ;
- la comptabilité complète et la TVA ;
- l'hébergement, les chantiers et la location ;
- le cabinet comptable et l'espace de l'éditeur.

Les logiciels de gestion qui en font autant ont aussi plusieurs centaines de tables.

Chaque table gardée a une raison écrite :
- elle tient une liste qui grandit, avec sa propre vie ;
- ou la loi l'impose, comme le registre de la caisse, le journal d'audit ou le livre de police ;
- ou un écran doit s'afficher vite, et la table garde déjà les totaux.

## Une seule question : simplifier 5 règles pour retirer 5 tables de plus

Cinq de vos règles demandent une table à part là où une colonne suffirait :

1. la réponse du client à un devis : elle peut s'écrire une seule fois dans la ligne du devis envoyé, au lieu d'avoir sa propre table ;
2. le visa de la détaxe : il peut se noter dans la ligne du bordereau ;
3. les paiements en ligne pas encore versés par Stripe : ils peuvent se lire directement dans les paiements, au lieu d'être recopiés ;
4. les prix des fonctions : ils peuvent aller dans la même table que les autres prix de l'abonnement ;
5. une table technique de Laravel pour les « lots de tâches » : PILIQI n'en lance aucun.

- **Option a, que je recommande** : simplifier ces 5 règles, ce qui donne **286 tables**. Rien ne se perd : la base refuse toujours de changer ce qui est écrit.
- **Option b** : garder ces 5 règles telles quelles, avec 291 tables.

Sans réponse de votre part, j'applique l'option a.
