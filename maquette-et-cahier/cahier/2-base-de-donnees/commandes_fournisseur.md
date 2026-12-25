# commandes_fournisseur

- Niveau : Établissement
- Partie : etablissement/commandes-aux-fournisseurs
- Reprend : nouvelle
- Rôle : commande préparée pour un fournisseur puis envoyée par e-mail, suivie jusqu'à sa réception par les achats validés ; elle ne fait ni stock, ni TVA, ni écriture, ni total.
- Règles : achats-et-stock.md:113, documents-de-vente.md:20, vitesse-et-tables-de-totaux.md:62
- Droits : ajouter, modifier (statut, fournisseur_id, numero, note, envoyee_le, envoyee_par_id, pdf_chemin, pdf_empreinte, annulee_le, annulee_par_id), supprimer
- Formulaire : fournisseur_id, note
- Conservation : dix ans, son PDF compris, sans effacement ; un brouillon se supprime avec ses lignes

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| fournisseur_id | → fournisseurs | non | — | fournisseur de la société |
| statut | liste(brouillon, envoyee, recue_en_partie, recue, annulee) | non | brouillon | état ; les achats validés qui reprennent ses lignes la disent reçue en partie ou reçue |
| numero | texte(1,40) | oui | — | numéro de la série « BC », donné à l'envoi |
| note | texte(1,1000) | oui | — | mot au fournisseur, imprimé sur le bon |
| cree_par_id | → users | non | — | compte qui a préparé la commande |
| envoyee_le | instant | oui | — | instant de l'envoi ; son jour est la date du bon |
| envoyee_par_id | → users | oui | — | compte qui l'a envoyée |
| pdf_chemin | texte(1,255) | oui | — | bon de commande gardé dans le stockage objet |
| pdf_empreinte | texte(64) | oui | — | empreinte SHA-256 du bon |
| annulee_le | instant | oui | — | instant de l'annulation |
| annulee_par_id | → users | oui | — | compte qui l'a annulée |

- Unique : (etablissement_id, numero)
- Contrôle : `commandes_fournisseur_numero_forme` : `numero IS NULL OR numero ~ '^BC-[A-Z0-9]{2,10}-[0-9]{4}-[0-9]{6}$'`
- Contrôle : `commandes_fournisseur_envoi_complet` : `num_nonnulls(numero, envoyee_le, envoyee_par_id, pdf_chemin, pdf_empreinte) = CASE WHEN statut = 'brouillon' THEN 0 ELSE 5 END`
- Contrôle : `commandes_fournisseur_annulation_complete` : `num_nonnulls(annulee_le, annulee_par_id) = CASE WHEN statut = 'annulee' THEN 2 ELSE 0 END`
- Contrôle : `commandes_fournisseur_empreinte_forme` : `pdf_empreinte IS NULL OR pdf_empreinte ~ '^[0-9a-f]{64}$'`
- Index : (etablissement_id, created_at DESC, id DESC) — liste des commandes aux fournisseurs
- Index : (etablissement_id, statut, created_at DESC, id DESC) — liste, filtre « État », et commandes à recevoir
- Index : (etablissement_id, fournisseur_id, created_at DESC, id DESC) — liste, filtre « Fournisseur », et « Reprendre une commande »
- Index : (etablissement_id, numero) trigrammes — recherche par numéro
- Figé : toujours : cree_par_id
- Figé : quand `statut <> 'brouillon'` : fournisseur_id, numero, note, envoyee_le, envoyee_par_id, pdf_chemin, pdf_empreinte — une commande envoyée ne change plus et ne se supprime pas
- Figé : quand `statut IN ('recue', 'annulee')` : annulee_le, annulee_par_id
- Déclencheur : `commandes_fournisseur_20_etablissement_qui_revend` : refuse une commande dans un établissement sans « Revente d'articles »
- Déclencheur : `commandes_fournisseur_20_envoi_permis` : refuse d'envoyer une commande sans ligne ou à un fournisseur archivé
- Déclencheur : `commandes_fournisseur_20_suite_de_l_etat` : refuse un état qui ne suit pas le sien, un état de réception que les quantités reçues de ses lignes ne donnent pas, et l'annulation d'une commande déjà reçue
