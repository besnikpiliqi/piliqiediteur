---
paths:
  - "app/Domain/Comptabilite/**/Controle*"
  - "app/Domain/Production/**/Revision*"
  - "app/Filament/Societe/**/Controles*"
  - "app/Filament/Cabinet/**/Dossier/Controles*"
  - "tests/**/Controles*"
---

# Contrôles de la comptabilité

Les contrôles de la société sont ceux du dossier d’un cabinet, calculés par le même code et de la même façon, sans cycles ni visas. Lu par `societe/controles`, `cabinet/controles` et `societe/cloture-de-l-exercice`.

## Règles

### Comptabilité de la société : clôture, banque et trésorerie

- [CCB47] Contrôles de la comptabilité de la société (décision de Claude, option recommandée) : la comptabilité de la société a une page « Contrôles », pour qui la tient, la même pour tous ceux qui la tiennent, calculée sur ses soldes, sans cycles ni visas, qui restent la révision du cabinet ; ils se calculent à l'ouverture de la page après un changement, au figement d'un mois et par « Relancer les contrôles », jamais à chaque écriture, et se gardent avec la date de leur calcul (« Contrôles calculés le JJ/MM/AAAA à HH:MM, sur les soldes au [date]. ») ; un contrôle en anomalie n'empêche la clôture que là où une règle de clôture le dit (compte 4711, voir « Banque »), un compte bancaire sans état de rapprochement justifié ne demandant que la confirmation écrite de « Rapprochement et lettrage ».
