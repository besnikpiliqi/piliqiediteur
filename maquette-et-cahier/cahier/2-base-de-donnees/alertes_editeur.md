# alertes_editeur

- Niveau : Éditeur
- Partie : editeur/a-traiter
- Reprend : nouvelle
- Rôle : une alerte de l'éditeur, une par cas, ouverte jusqu'à « Marquer traitée » ; née hors de son espace, seule la fonction de la base faite pour elle l'écrit, et elle rend l'uuid de l'alerte de même nature et de même référence qui existe déjà, ouverte ou traitée.
- Règles : administration-de-l-editeur.md:27,29,31,36,72,91, tables-de-la-base.md:31,147,159, developpement.md:31, ecrans.md:24, commission-paiement-en-ligne.md:30,33, caisse-et-clotures.md:64, inscription-et-verification.md:56,58, demandes-repetees.md:30, administration-de-l-editeur.md:38
- Droits : modifier (traitee_le, traitee_par_id)
- Formulaire : aucune
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(remboursement_commission, commission_sans_passage, paiement_illisible, ecart_commission, total_en_ecart, integrite_rompue, isolation, ecart_repertoire, adresse_ip_nouvelle, echecs_de_connexion, lectures_nombreuses, geste_hors_heures, dernier_administrateur, commande_de_secours) | non | — | cas : quatre de la commission d'un paiement en ligne ; total refait ou en correction ; chaînage, signature ou archive rompus, journal de l'éditeur compris ; contrôle de l'isolation ; revérification négative ou autre territoire au répertoire Sirene ; connexion depuis une adresse IP nouvelle de la liste ; cinq échecs de suite ; plus de cinquante pages lues en une heure ; geste préparé hors des heures ouvrées ; dernier administrateur à revoir ou sans connexion ; commande de secours du serveur |
| reference | texte(1,255) | oui | — | `fr_` du remboursement ou `fee_` de la commission chez Stripe ; jamais montrée pour un remboursement ; vide pour tout autre cas |
| societe_id | → societes | oui | — | société touchée, montrée par son uuid et son SIREN ; vide pour l'espace de l'éditeur et pour un « compte inconnu » |
| etablissement_id | → etablissements | oui | — | établissement touché, de cette société, montré par son uuid |
| operateur_id | → operateurs_editeur | oui | — | opérateur dont vient une alerte de sécurité |
| details | json | non | '{}'::jsonb | ce que dit l'entrée : date du paiement ou du remboursement, montant rendu, sommes retenues par PILIQI et par Stripe, journée, total en écart ; références json : commissions → commissions_paiement_en_ligne, chacune par son uuid et celui de sa société ; ni donnée d'une personne, ni adresse IP, que garde le seul journal de l'éditeur, ni identifiant de Stripe |
| traitee_le | instant | oui | — | instant de « Marquer traitée » |
| traitee_par_id | → operateurs_editeur | oui | — | opérateur qui l'a marquée |

- Unique : (nature, reference)
- Contrôle : `alertes_editeur_reference_de_sa_nature` : `CASE WHEN nature = 'remboursement_commission' THEN reference IS NOT NULL AND reference ~ '^fr_[A-Za-z0-9]+$' WHEN nature IN ('commission_sans_passage', 'paiement_illisible', 'ecart_commission') THEN reference IS NOT NULL AND reference ~ '^fee_[A-Za-z0-9]+$' ELSE reference IS NULL END` — seul un cas de la commission a une référence, qui ne fait jamais une seconde entrée
- Contrôle : `alertes_editeur_etablissement_de_sa_societe` : `etablissement_id IS NULL OR societe_id IS NOT NULL`
- Contrôle : `alertes_editeur_details_objet` : `jsonb_typeof(details) = 'object'` — des clés et des valeurs
- Contrôle : `alertes_editeur_traitee_entiere` : `(traitee_le IS NULL) = (traitee_par_id IS NULL)` — une alerte traitée a son opérateur et son instant
- Index : (created_at DESC, id DESC) où `traitee_le IS NULL` — « À traiter » et « Alertes », la dernière d'abord, et leur compteur
- Figé : toujours : nature, reference, societe_id, etablissement_id, operateur_id, details — un cas constaté ne se réécrit pas
- Figé : quand `traitee_le IS NOT NULL` : toute la ligne — une alerte traitée ne se rouvre pas
- Déclencheur : `alertes_editeur_20_traitee_par_la_session` : refuse « Marquer traitée » au nom d'un autre opérateur que celui de la session, d'un opérateur qui n'est pas actif ou d'un compte limité à l'approbation
