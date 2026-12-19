# Notes du rédacteur du groupe D (activites-et-limites.md, administration-de-l-editeur.md, comptes-et-equipe.md, connexion-et-securite.md, donnees-personnelles.md, emails-audit-fichiers.md, inscription-et-verification.md, societe-et-etablissements.md, tableau-de-bord.md)

38 lignes réécrites, 10 supprimées, 40 ajoutées ; 0 erreur au vérificateur.

Choix du rédacteur (à juger) :
1. S151 (compte d'une inscription close : ce qu'il voit une fois connecté) posé dans inscription-et-verification.md au lieu d'emails-audit-fichiers.md, sa cible.
2. S131 étendu à comptes-et-equipe.md (anc. l. 96).
3. S094 (SIREN d'une société effacée, classe editeur) écrit dans inscription-et-verification.md (anc. l. 18), dans une ligne nouvelle après « Vérification de la société », et dans societe-et-etablissements.md (anc. l. 28).
4. S274 : garde le propriétaire seul pour « Tableau de bord : voir les graphiques ».
5. S145 : garde une exception pour l'e-mail d'un échange de l'expert-comptable déclaré.
6. S164 : fixe une liste de 33 caractères spéciaux (OWASP) pour les mots de passe.

Risques signalés :
- S262 : « chiffre clé du mois en cours » est ambigu.
- S260 : inscrire un export au journal d'audit demande un petit appel au serveur (règle : un geste qui ne change que l'affichage n'appelle jamais le serveur).
- S147 dépend de la façon de compter les comptes.

Changement de l'orchestrateur, après le rédacteur : S185 (le foyer fiscal d'un dirigeant ne se lit jamais depuis une société) appliqué à comptes-et-equipe.md, nouvelles lignes 66 (« Dans « Mon cabinet », l'administrateur de tous les établissements… ») et 70 (« Paie : côté société… »). À relire comme le reste.
