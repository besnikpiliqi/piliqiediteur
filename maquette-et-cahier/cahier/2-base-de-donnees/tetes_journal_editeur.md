# tetes_journal_editeur

- Niveau : Éditeur
- Partie : editeur/journal-de-l-editeur
- Reprend : nouvelle
- Rôle : la dernière ligne de chacune des deux chaînes du journal de l'éditeur, que verrouille le geste qui en ajoute une ; ses deux lignes naissent dans la migration qui crée la table.
- Règles : administration-de-l-editeur.md:37,38, tables-de-la-base.md:163,165,173
- Droits : modifier (sequence, empreinte)
- Formulaire : aucune
- Conservation : sans effacement
- Sans uuid

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| nature | liste(acte, connexion) | non | — | chaîne |
| sequence | grand(0,9223372036854775807) | non | 0 | rang de la dernière ligne ; 0 avant la première |
| empreinte | texte(64,64) | oui | — | empreinte de chaîne de la dernière ligne |

- Unique : (nature)
- Contrôle : `tetes_journal_editeur_empreinte_de_la_ligne` : `(sequence = 0) = (empreinte IS NULL)` — une chaîne commencée a son empreinte
- Figé : toujours : nature — une tête garde sa chaîne
- Déclencheur : `tetes_journal_editeur_20_avance_d_un_rang` : refuse tout rang qui ne suit pas celui d'avant
