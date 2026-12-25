# maintenances

- Niveau : Éditeur
- Partie : editeur/maintenances
- Reprend : nouvelle
- Rôle : une maintenance annoncée par un administrateur de l'éditeur, ou une intervention urgente ; les trois espaces, les pages de connexion et les liens reçus par e-mail lisent le début et la fin de la prochaine, ou de celle en cours, par une fonction de la base ouverte sans contexte.
- Règles : administration-de-l-editeur.md:76-81, isolation-et-lectures.md:56
- Droits : ajouter, modifier (fin, annulee_le)
- Formulaire : debut, fin, texte
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| urgente | booléen | non | false | intervention sans délai ni plage, faille ou panne |
| debut | instant | non | — | début |
| fin | instant | non | — | fin annoncée, que montre la page de maintenance |
| texte | texte(1,500) | non | — | ce qui se fait, lu dans l'espace de l'éditeur, sans donnée d'une société ni donnée personnelle |
| annulee_le | instant | oui | — | annulation, avant le début |

- Contrôle : `maintenances_fin_apres_debut` : `fin > debut`
- Contrôle : `maintenances_annoncee_avant` : `urgente OR debut >= created_at + interval '48 hours'` — au moins 48 heures avant
- Contrôle : `maintenances_annulee_avant_le_debut` : `annulee_le IS NULL OR annulee_le < debut`
- Contrôle : `maintenances_texte_ecrit` : `texte ~ '\S'` — jamais des espaces seuls
- Index : (fin) où `annulee_le IS NULL` — prochaine maintenance ou maintenance en cours, lue par chaque page
- Index : (debut DESC, id DESC) — page « Maintenances »
- Figé : toujours : urgente, debut, texte — un décalage est une annulation suivie d'une nouvelle annonce
- Figé : quand `annulee_le IS NOT NULL` : toute la ligne — une annulation est définitive
- Déclencheur : `maintenances_20_plage_permise` : refuse une maintenance planifiée qui touche un jour ouvré de 7 h à 22 h, heure de Paris, ou un jour du 1er avril au 20 mai
- Déclencheur : `maintenances_20_fin_avancee` : refuse tout changement de la fin, hors l'avance de celle d'une maintenance en cours, et une annulation après le début
