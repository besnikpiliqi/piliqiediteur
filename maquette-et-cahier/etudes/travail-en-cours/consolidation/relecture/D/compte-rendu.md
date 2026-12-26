# Relecture du groupe D : compte rendu

Fichiers relus : activites-et-limites.md, administration-de-l-editeur.md, comptes-et-equipe.md, connexion-et-securite.md, donnees-personnelles.md, emails-audit-fichiers.md, inscription-et-verification.md, societe-et-etablissements.md, tableau-de-bord.md. J'ai relu chaque ligne réécrite, supprimée ou ajoutée, avec les éléments S, les rapports G3/G4/G5 et les lignes voisines des autres fichiers.

## Vérificateur

- Sur les 9 fichiers du groupe : **0 erreur**.
- Au dernier passage, le vérificateur ne montre plus aucune erreur. Au premier, il en montrait une seule, `api-et-webhooks.md : front matter changé` (groupe B), corrigée depuis par ce groupe.
- Les 8 alertes sont justifiées :
  - S185 dans comptes-et-equipe : changement de l'orchestrateur, vrai pour S185.
  - S251 dans comptes l. 94 et connexion l. 44 et 51 : avec S252, la ligne commence directement par sa règle, comme le veut S251.
  - S131 dans comptes : choix 2 du rédacteur, il tient.
  - S151 « appliqué nulle part » dans emails : la cible de la synthèse est fausse. G3-65 nomme `inscription-et-verification.md`, et la règle y est écrite.
  - S099 dans administration-de-l-editeur : ma correction 5, pour aligner la ligne sur la règle de S099.
- Tailles (caractères) : toutes sous 40 000. La plus grosse est emails-audit-fichiers (32 928) ; administration-de-l-editeur passe à 27 842 après mes corrections.
- Les 16 renvois « ci-dessus / ci-dessous / voir « thème », « ancre » » des lignes changées retrouvent leur ancre.

## Fautes corrigées (journaux mis à jour, JSON relus)

1. **inscription-et-verification.md, « Vérification de la société » (S094)**
   - Avant : « … parmi les sociétés qui ne sont ni effacées ni révoquées (index unique partiel) ».
   - Après : « … parmi les sociétés dont l'inscription n'est pas close et qui ne sont ni effacées ni révoquées (index unique partiel ; une inscription close libère son SIREN, ci-dessous, « Clôture de l'inscription ») ».
   - Pourquoi : à la clôture de l'inscription, la société garde sa ligne mais « le SIREN [est] libéré ». Un index bâti sur l'ancien texte aurait refusé toute nouvelle inscription après une clôture : la règle de la clôture était perdue.

2. **administration-de-l-editeur.md, sous « Gestes à deux personnes », nouvelle ligne (S133)**
   - Ajout : « Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (… S133). »
   - Pourquoi : l'option a de S133, dont la seule cible est cette ligne, porte aussi ces phrases d'isolation. Le rédacteur n'avait écrit que « gestes à deux », et ces phrases n'étaient écrites nulle part dans `nouveau/`.

3. **administration-de-l-editeur.md, « De l'abonnement d'une société » (S101)**
   - Avant : « … par tout opérateur, avec leurs lignes… ».
   - Après : « … par tout opérateur, jamais par un compte limité à l'approbation (ci-dessus, « L'éditeur a toujours deux personnes »), avec leurs lignes… ».
   - Pourquoi : un compte limité à l'approbation ne lit que le geste et ce qu'il touche. Lu au plus large, « tout opérateur » lui ouvrait toutes les factures de PILIQI et leurs montants.

4. **journal de comptes-et-equipe.md, ancienne l. 104 (S175)**
   - Le `disparait` disait à tort qu'« aucune attestation de la société n'existe ».
   - Il dit maintenant que la règle est en double et reste écrite dans `caisse-et-clotures.md`, « Le volet 2 de chacune », et dans `cabinets.md`, « il signe les attestations à la main ».
   - La suppression de la ligne tient, puisque rien ne se perd. Mais la prémisse de S175 (et de G3-97) est fausse : le volet 2 de l'attestation se signe par la société.

5. **administration-de-l-editeur.md, « Récupération de l'accès du propriétaire », première ligne (S099)**
   - Avant : « Les pièces se gardent chiffrées et s'effacent 30 jours après la décision. »
   - Après : « … s'effacent 30 jours après la décision des deux opérateurs, l'abandon ou la clôture de la procédure (voir « E-mails, journal d'audit, téléchargements, fichiers reçus », « Pièces d'une demande de récupération ») (… S099). »
   - Pourquoi : S099 (19/12/2026) écrit cette règle dans `emails-audit-fichiers.md`. Lue seule, la ligne de l'administration ne donnait aucun terme aux pièces d'une procédure abandonnée ou close, ce qui affaiblissait l'effacement.
   - Le journal marque la ligne « réécrite », avec S099. L'alerte « ne vise pas ce fichier » qui en découle est justifiée.

## Fautes signalées dans d'autres groupes

- **api-et-webhooks.md** (groupe B) : l'erreur « front matter changé » de mon premier passage a disparu. Il reste un point pour l'orchestrateur.
  - G5-35 (option a) demande de retirer tous les `paths` de ce fichier, pour qu'un contrôleur des notifications de Stripe (`…Webhook…`) ou une ressource Laravel ne charge plus les règles de l'API refusée.
  - La consigne interdit de changer le front matter, et S250 dit que le fichier « garde ses `paths` … voir G5-35 ».
  - À trancher par l'orchestrateur.
- **abonnements-formules.md** : S133 demande aussi ces phrases « à la fin de formules », mais sa cible `ou` ne nomme que l'administration.
  - La ligne « Devis de 500 factures ou plus » dit seulement « écrite par deux opérateurs ».
  - Proposition : y ajouter « ; elle porte l'identifiant de cette société, et la page publique, l'écran « Changer votre formule et vos options » et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé (voir « Administration de l'éditeur », « Une formule propre à une société ») ».
- **lois-a-relire.md** : l'option a de S161 laisse « à relire » les références du livre des recettes et du registre des achats. Ces références ne figurent pas dans `lois-a-relire.md`.
  - Proposition d'entrée : « **S161** · C. com., L. 123-28 et D. 123-205-1 (la page de service-public cite le CGI, art. 286, et le C. com., R. 123-203 à D. 123-208-01) : références du livre des recettes et du registre des achats du micro-entrepreneur. Règle : `emails-audit-fichiers.md`, « Le livre des recettes distingue » ».
- **Synthèse** (pour mémoire) :
  - S151 vise `emails-audit-fichiers.md` l. 47 au lieu de `inscription-et-verification.md` l. 47.
  - S175 repose sur une prémisse fausse (voir la correction 4).
- **Doublon entre deux groupes, sans contradiction** : la règle de S103 (faute de la société, jours comptés, remboursement à l'année d'une suspension sans faute) est écrite en entier à deux endroits, `abonnements.md` (« suspension par l'éditeur, de la société ») et `administration-de-l-editeur.md`. Les deux textes concordent ; un seul suffirait, l'autre renvoyant.

## Questions à l'éditeur

1. **Export de « Voir les chiffres » (S260, `tableau-de-bord.md`, « Rapports exportables »)**
   - Le problème : S260 fait l'export dans le navigateur, « sans appel au serveur pour la mise en forme », l'entrée au journal d'audit venant d'un second appel. Or la règle « Exports » (`emails-audit-fichiers.md`) veut que les éditions et les listes s'exportent « avec le même outil que l'état des charges », qui est fait par le serveur.
   - Option a (recommandée) : le serveur fait le fichier avec l'outil des exports. Il relit les tables de totaux pour la même période et les mêmes établissements, et inscrit l'export au journal d'audit dans la même requête. Ce que l'option a change : dans la ligne, « sans appel au serveur pour la mise en forme (les totaux sont déjà dans la page) » devient « par le serveur, avec l'outil des exports (voir « Exports »), qui relit les mêmes tables de totaux et inscrit l'export au journal d'audit dans la même requête ». Le journal est sûr et l'apostrophe devant une formule ne se code qu'une fois.
   - Option b : garder l'export du navigateur et lire « même outil » comme « mêmes formats et mêmes colonnes ».

2. **Pièces de la vérification sans décision, après le nouveau dépôt (S152, `inscription-et-verification.md`)**
   - Le problème : le texte ne dit pas ce qui se passe si le second dépôt reste lui aussi sans décision 30 jours.
   - Option a (recommandée) : un seul nouveau dépôt ; sans décision au 30ᵉ jour de ce second dépôt, l'inscription se clôt comme sans code et le SIREN se libère. Ce que l'option a change : la ligne ajoute « un seul nouveau dépôt ; s'il reste lui aussi sans décision au 30ᵉ jour, l'inscription se clôt comme sans code ».
   - Option b : chaque nouveau dépôt relance 30 jours, sans limite.

## Choix du rédacteur

1. S151 posé dans `inscription-et-verification.md` : **tient**. G3-65 vise ce fichier ; la cible de la synthèse était fausse.
2. S131 étendu à `comptes-et-equipe.md` (gestes réservés au propriétaire) : **tient**. Il réserve ces gestes au propriétaire seul, comme `abonnements-formules.md`, « Changer la formule, les options ».
3. S094 écrit à trois places (inscription l. 18, nouvelle ligne à la fin de « Vérification de la société », `societe-et-etablissements.md` l. 28) : **tient**, une fois la clôture de l'inscription ajoutée à l. 18 (correction 1).
4. S274, le propriétaire seul coche « Tableau de bord : voir les graphiques » : **tient**. L'option a aurait donné ce droit à un administrateur, contre `comptes-et-equipe.md` (« seul le propriétaire la coche »).
5. S145, exception pour l'e-mail d'un échange de l'expert-comptable déclaré : **tient**. La règle de cet e-mail (« dans les plafonds de la société ») reste écrite, et G3-103, qui fait partie de S145, donne son sens au plafond de la société.
6. S164, liste fixe de 33 caractères spéciaux : **tient**.
   - La délibération CNIL n° 2022-100 demande un ensemble d'au moins 11 caractères ; l'espace est compris.
   - À la lecture du Markdown, l'espace de tête du bloc de code tombe, mais le texte nomme « l'espace » à part (1 + 32 = 33).

Risques signalés par le rédacteur :
- **S262** : levé par le renvoi « ci-dessous, « Graphiques du tableau de bord » ».
- **S260** : l'appel au serveur pour le journal ne viole pas `ecrans.md`, puisqu'il change une donnée retenue (« tout geste qui appelle le serveur change des données retenues »). Il reste la question 1 ci-dessus.
- **S147** : concorde avec « Comptes du forfait » (créer un compte l'ajoute le jour même ; un compte retiré s'arrête après son dernier jour).
- **S185** (orchestrateur) : tient et resserre la lecture. Le foyer fiscal n'est plus lu depuis la société ; `isolation-cabinets.md` et `missions-du-cabinet.md` concordent.

Aucune autre ligne n'élargit un droit, une lecture ou un geste. Aucune n'affaiblit la double authentification, les mots de passe, les sessions, les alertes, le journal d'audit ou l'effacement. Aucune ne révèle une autre société ou un autre établissement. S177, S102, S143, S144 et S200 renforcent la protection.

## Ce que je n'ai pas pu vérifier

- Légifrance a répondu 403. Je n'ai donc relu à la source ni le regroupement des moins de 76 € limité aux ventes au détail et services à des particuliers, ni le registre des achats dû en franchise en base (S161, d'après service-public F23266, cité par G3-79), ni les références L. 123-28 et D. 123-205-1.
- Je n'ai pas relu le texte de la délibération CNIL n° 2022-100 (S164). Je m'appuie sur la lecture de G3-83.

Sauvegarde des trois fichiers d'avant mes corrections et de leurs journaux : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/D/sauvegarde/`. Scripts : `/tmp/claude-0/s/776445562285/scratchpad/consolidation/relecture/D/scripts/`.
