---
paths:
  - "app/Domain/Comptabilite/**/PlanDeComptes*"
  - "app/Domain/Comptabilite/**/GrandLivre*"
  - "app/Domain/Comptabilite/**/Balance*"
  - "app/Domain/Production/**/PlanStandard*"
  - "app/Domain/Production/**/Edition*"
  - "app/Filament/Societe/**/GrandLivre*"
  - "app/Filament/Societe/**/Balance*"
  - "app/Filament/Cabinet/**/Dossier/Comptes*"
  - "tests/**/GrandLivre*"
  - "tests/**/Balance*"
---

# Plan de comptes et éditions

Plan de comptes de la société, subdivisions et désignations des comptes de PILIQI. Lu par « Grand livre » et « Balance » de la société, par la saisie des écritures, et par les onglets « Comptes » et « Écritures » du dossier et « Méthodes du cabinet ». Les éditions du livre-journal et du grand livre sont dans `commun/ecritures-comptables`.

## Règles

### Comptabilité de la société : clôture, banque et trésorerie

- [CCB55] Plan de comptes de la société (PCG, art. 1121-1, qui laisse à l'entité les subdivisions dont elle a besoin) : la liste datée des comptes de PILIQI (voir « Comptabilité de la société », « Comptes de PILIQI »), gardée entière, que qui tient la comptabilité complète de subdivisions propres à la société ; l'administrateur de tous les établissements le lit ; il reste à la société, quel que soit son comptable.
  - [CCB56] Une subdivision a un numéro de chiffres seulement, douze au plus, qui prolonge celui de son compte parent, le plus long compte de son plan, d'au moins trois chiffres, par lequel il commence, et un intitulé de 100 caractères au plus ; refus : « Ce numéro ne prolonge aucun compte du plan comptable : une subdivision commence par le numéro d'un compte d'au moins trois chiffres. » ; « Ce numéro est déjà un compte de votre plan. »
  - [CCB57] Elle s'ouvre sur la page « Plan de comptes », que le bouton « Plan de comptes » du grand livre ouvre, ou depuis la saisie d'une écriture quand le numéro tapé n'est pas au plan : « Ce compte n'est pas encore dans votre plan : il s'ouvre sous [parent] « [intitulé du parent] ». », avec son intitulé et « Ouvrir ce compte » ; elle suit son parent dans la table de passage de la liasse et les comptes annuels, et le FEC porte son numéro et son intitulé.
  - [CCB58] Une subdivision sans écriture se supprime ; une subdivision qui porte une écriture ne se supprime ni ne se renumérote : elle s'archive, ne reçoit plus d'écriture et reste au grand livre, à la balance et au FEC ; une subdivision qui reçoit, ou recevra à une date à venir, les écritures générées d'un compte de PILIQI ne se supprime ni ne s'archive : « Cette subdivision reçoit les écritures générées du compte [numéro] : désignez d'abord un autre compte. » ; son intitulé se change tant qu'aucun exercice clos ne porte d'écriture sur elle, ensuite une nouvelle subdivision la remplace.
  - [CCB59] Pour chaque compte de PILIQI, qui tient la comptabilité peut désigner une de ses subdivisions non archivées, ou de nouveau le compte de PILIQI lui-même, comme compte des écritures générées, dans une table datée de la société, en ajout seul : chaque écriture générée prend le compte de la désignation en vigueur à sa date, la dernière ajoutée parmi celles dont la date la précède ou l'égale, sinon le compte de PILIQI ; une désignation ne change jamais une écriture enregistrée, et sa date n'est jamais avant le jour où elle s'ajoute : « Une désignation vaut à partir d'aujourd'hui au plus tôt : elle ne change aucune écriture passée. » ; la dernière désignation reste en vigueur à la fin d'un lien avec un cabinet (décision de Claude) ; toute règle qui nomme un compte de PILIQI vaut pour lui et ses subdivisions (le compte d'attente `4711`, par exemple).
  - [CCB60] Un bilan d'ouverture importé (CCB24, « Bilan d'ouverture ») ouvre à sa validation, comme subdivision avec son intitulé importé, chaque compte inconnu dont le numéro prolonge un compte du plan d'au moins trois chiffres ; un autre se range sur un compte du plan que choisit qui importe.
  - [CCB61] Les subdivisions et les désignations sont des tables de la société (`BelongsToSociete`), uniques par (societe_id, numéro), contrôlées par `app:verifier-isolation`, chaque ligne d'écriture visant son compte par (societe_id, compte_id) ; chaque geste (ouvrir, changer l'intitulé, archiver, supprimer, désigner) porte son jeton de demande répétée et s'inscrit au journal d'audit de la société (catégorie « opérations »).
