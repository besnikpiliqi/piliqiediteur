# cles_securite_editeur

- Niveau : Éditeur
- Partie : editeur/connexion
- Reprend : nouvelle
- Rôle : une clé de sécurité FIDO2 d'un opérateur, second facteur de sa connexion ; à la connexion, avant tout opérateur de session, elle se lit et avance son compteur par la fonction de la base de la connexion.
- Règles : administration-de-l-editeur.md:24-26, tables-de-la-base.md:31,143
- Droits : ajouter, modifier (nom, compteur, retiree_le)
- Formulaire : nom
- Conservation : sans effacement ; une clé perdue se retire

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| operateur_id | → operateurs_editeur | non | — | opérateur à qui elle appartient |
| nom | texte(1,60) | non | — | nom qu'il lui donne, pour distinguer ses deux clés |
| identifiant_cle | texte(1,1400) | non | — | identifiant que donne la clé, en base64url |
| cle_publique | texte(1,2000) | non | — | clé publique COSE, en base64url |
| compteur | grand(0,4294967295) | non | 0 | compteur de signatures de la clé ; une clé copiée se voit à un compteur qui n'avance pas |
| retiree_le | instant | oui | — | retrait de la clé |

- Unique : (identifiant_cle)
- Contrôle : `cles_securite_editeur_en_base64url` : `identifiant_cle ~ '^[A-Za-z0-9_-]+$' AND cle_publique ~ '^[A-Za-z0-9_-]+$'`
- Figé : toujours : operateur_id, identifiant_cle, cle_publique — une clé ne change pas de personne
- Figé : quand `retiree_le IS NOT NULL` : toute la ligne — une clé retirée ne revient pas
- Déclencheur : `cles_securite_editeur_20_compteur_croissant` : refuse un compteur qui baisse
- Déclencheur : `cles_securite_editeur_20_une_cle_reste` : refuse de retirer la dernière clé d'un opérateur
