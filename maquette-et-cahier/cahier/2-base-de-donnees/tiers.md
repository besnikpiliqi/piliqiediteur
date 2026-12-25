# tiers

- Niveau : Société
- Partie : societe/tenue-de-l-exercice
- Reprend : nouvelle
- Rôle : un compte auxiliaire de la société : un client d'un établissement, un fournisseur, avec ou sans fiche, les rachats et dépôts de particuliers d'un établissement, ou un tiers repris ou ouvert par qui tient la comptabilité.
- Règles : comptabilite.md:31,41,46-49,72, charges-et-tva.md:33, comptabilite-cloture-banque-et-tresorerie.md:25,27, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (nom)
- Formulaire : numero, nom
- Conservation : dix ans depuis la clôture du dernier exercice qui l'emploie
- Lecture : comptable

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(client, fournisseur, fournisseur_sans_fiche, particuliers, autre) | non | — | fournisseur sans fiche : nom libre d'une charge, « Fournisseurs divers » quand elle n'en a pas ; particuliers : « Rachats et dépôts de particuliers [code de l'établissement] » ; autre : repris d'un bilan d'ouverture, ou ouvert à la saisie |
| numero | texte(1,17) | non | — | numéro du compte auxiliaire (`CompAuxNum`) |
| nom | texte(1,255) | non | — | nom (`CompAuxLib`), repris de la fiche ou de la charge |
| nom_cle | clé(nom) | non | — | nom comparé sans casse ni accents |
| tiers_etablissement_id | → etablissements | oui | — | établissement du client, ou des rachats et dépôts de particuliers |
| client_id | → clients | oui | — | client de cet établissement, client comptoir compris |
| fournisseur_id | → fournisseurs | oui | — | fournisseur de la société |

- Unique : (societe_id, numero)
- Unique : (tiers_etablissement_id, client_id)
- Unique : (societe_id, fournisseur_id)
- Unique : `tiers_un_compte_des_particuliers` : (societe_id, tiers_etablissement_id) où `sorte = 'particuliers'`
- Unique : `tiers_un_fournisseur_sans_fiche` : (societe_id, nom_cle) où `sorte = 'fournisseur_sans_fiche'`
- Clé : (tiers_etablissement_id, client_id) → clients (etablissement_id, id)
- Contrôle : `tiers_numero_lisible` : `numero ~ '^[0-9A-Z]+$'`
- Contrôle : `tiers_de_sa_sorte` : `(sorte = 'client') = (client_id IS NOT NULL) AND (sorte = 'fournisseur') = (fournisseur_id IS NOT NULL) AND (sorte IN ('client', 'particuliers')) = (tiers_etablissement_id IS NOT NULL)`
- Index : (societe_id, nom_cle) trigrammes — recherche d'un compte auxiliaire, grand livre, lettrage et saisie
- Figé : toujours : sorte, numero, tiers_etablissement_id, client_id, fournisseur_id
- Déclencheur : `tiers_20_nom_fige` : refuse de changer le nom d'un tiers qui porte une écriture d'un exercice clos
