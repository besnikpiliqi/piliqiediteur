# series_factures_editeur

- Niveau : Société
- Partie : editeur/abonnements
- Reprend : nouvelle
- Rôle : série de numéros des factures et avoirs de PILIQI d'une société : son code tiré au hasard et son dernier numéro.
- Règles : abonnements.md:47
- Droits : ajouter, modifier (dernier_numero)
- Lecture : hors établissement
- Formulaire : aucune
- Conservation : jamais supprimée
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| code | texte(16,16) | non | — | code tiré au hasard à la première facture (80 bits), sans unicité dans tout le logiciel, jamais montré à une autre société |
| dernier_numero | entier(0,999999999) | non | 0 | dernier numéro donné, verrouillé et avancé dans la transaction qui émet la pièce |

- Unique : (societe_id)
- Contrôle : `series_factures_editeur_code_forme` : `code ~ '^[2-9A-HJ-NP-Z]{16}$'` — ni 0, ni 1, ni I, ni O
- Figé : toujours : code — une société garde sa série
- Déclencheur : `series_factures_editeur_20_sans_trou` : refuse une série qui ne naît pas à 0 ou à 1, et tout changement qui n'ajoute pas exactement 1 au dernier numéro
