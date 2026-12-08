# Partie 11 · Banque de la société

Les relevés bancaires viennent d'une seule connexion bancaire, celle de la société (section 4.2 du cahier) ; le cabinet lié les lit quand la société partage sa banque, en lecture seule (S73). Le service d'agrégation se soumet à l'éditeur avant son lot (S116).

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`connexions_bancaires`](connexions_bancaires.md) | Société | nouvelle | La connexion de la société à un agrégateur bancaire agréé. |
| [`comptes_bancaires_societe`](comptes_bancaires_societe.md) | Société | nouvelle | Un compte bancaire de la société. |
| [`operations_bancaires`](operations_bancaires.md) | Société | nouvelle | Une opération d'un relevé de la société, en ajout seul. |
