# Partie 11 · Banque de la société

Les relevés bancaires de la société entrent par l'import de ses fichiers (CAMT.053, OFX, CFONB 120 ou CSV), sans aucun service extérieur (`comptabilite.md`, « Banque ») ; le cabinet lié et l'expert-comptable déclaré les lisent quand la société partage sa banque, en lecture seule (S73). Une connexion à un agrégateur attend le choix de l'éditeur (S116) : `connexions_bancaires` reste vide d'ici là (C16.6 de l'étude de la partie 16). Les relevés importés, les états de rapprochement arrêtés, les lettrages et les pièces internes de la société s'écrivent avec les tables de sa comptabilité, que ce cahier ne décrit pas encore (R242).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`connexions_bancaires`](connexions_bancaires.md) | Société | nouvelle | La connexion de la société à un agrégateur bancaire agréé ; vide tant que l'éditeur n'a pas choisi le service (S116). |
| [`comptes_bancaires_societe`](comptes_bancaires_societe.md) | Société | nouvelle | Un compte bancaire de la société. |
| [`operations_bancaires`](operations_bancaires.md) | Société | nouvelle | Une opération d'un relevé de la société, en ajout seul. |
