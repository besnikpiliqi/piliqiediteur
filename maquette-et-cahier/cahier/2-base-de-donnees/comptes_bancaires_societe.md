# comptes_bancaires_societe

- Niveau : Société
- Partie : societe/banque
- Reprend : nouvelle
- Rôle : un compte bancaire de la société, dont elle importe les relevés, avec son compte du plan dès qu'une opération s'y affecte.
- Règles : comptabilite-cloture-banque-et-tresorerie.md:34-35,42, comptabilite.md:59, isolation-espace-de-la-societe.md:51, isolation-cabinets.md:37, abonnements-formules.md:24, developpement.md:45, production-comptable-du-cabinet.md:27, tables-de-la-base-suite.md:27
- Droits : ajouter, modifier (nom, banque, compte_id, ferme_le)
- Formulaire : nom, banque, compte_id, ferme_le
- Conservation : dix ans depuis la clôture du dernier exercice qui l'emploie
- Lecture : comptable
- Auteurs : ajoute_par

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| rang | entier(1,99) | non | — | rang dans la société ; il fait le code du journal, « BQ01 » |
| nom | texte(1,100) | non | — | nom donné au compte |
| banque | texte(1,100) | non | — | nom de la banque |
| iban_chiffre | texte(1,1000) | non | — | IBAN chiffré par la clé de l'application, sa clé contrôlée avant |
| iban_fin | texte(4,4) | non | — | quatre derniers caractères de l'IBAN, seuls montrés |
| iban_empreinte | texte(64,64) | non | — | empreinte de l'IBAN par une clé propre à la société, qui sert seule à le comparer |
| compte_id | → comptes | oui | — | `512` ou sa subdivision, propre à ce compte bancaire ; vide tant que rien ne s'y affecte |
| ferme_le | jour | oui | — | fermeture : aucun relevé qui commence après elle ne s'importe |
| ajoute_par_nom | texte(1,500) | non | — | nom de qui l'ajoute, à cet instant, suivi de son cabinet, ou de « expert-comptable déclaré par la société » |

- Unique : (societe_id, rang)
- Unique : (societe_id, iban_empreinte)
- Unique : (societe_id, compte_id)
- Contrôle : `comptes_bancaires_societe_iban_forme` : `iban_fin ~ '^[0-9A-Z]{4}$' AND iban_empreinte ~ '^[0-9a-f]{64}$'`
- Figé : toujours : rang, iban_chiffre, iban_fin, iban_empreinte, ajoute_par_id, ajoute_par_cabinet_id, ajoute_par_nom — un autre IBAN est un autre compte
- Déclencheur : `comptes_bancaires_societe_20_compte_du_plan` : refuse un compte qui n'est ni `512` ni une de ses subdivisions, un compte archivé, et de changer de compte après la première écriture de son journal
