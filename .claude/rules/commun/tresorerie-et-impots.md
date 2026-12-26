---
paths:
  - "app/Domain/Comptabilite/**/Tresorerie*"
  - "app/Domain/Comptabilite/**/ImpotsEtTaxes*"
  - "app/Filament/Societe/**/Tresorerie*"
  - "app/Filament/Societe/**/ImpotsEtTaxes*"
  - "tests/**/Tresorerie*"
  - "tests/**/ImpotsEtTaxes*"
---

# Trésorerie, impôts et taxes

Page « Trésorerie » et son onglet « Semaines à venir », page « Impôts et taxes », ce que le comptable note des mêmes échéances et l’estimation de l’impôt sur les sociétés. Lu par `societe/tresorerie` et `societe/impots-et-taxes`, qui gardent chacune leurs écrans.

## Règles

### Comptabilité de la société : clôture, banque et trésorerie

- [CCB48] Trésorerie, impôts et taxes (décision de Claude, option recommandée) :
  - [CCB49] La page « Trésorerie », avec cette fonction, pour qui voit les finances de la société (voir « Comptes et équipe »), ne montre que ce que PILIQI tient : le solde de la banque tiré des relevés importés, les espèces des caisses et les factures à encaisser des établissements de sa portée, la TVA estimée par `TvaDeLaPeriode`, avec « TVA en temps réel », et les échéances que PILIQI connaît (la CA3, au jour saisi).
  - [CCB50] Son onglet « Semaines à venir », avec la fonction « Trésorerie » (voir « Abonnements, forfait et fonctions »), montre treize semaines du lundi au dimanche, la semaine en cours d'abord, sans aucun montant saisi à la main : au départ, le solde du dernier relevé importé de chaque compte et les espèces des caisses, et, sans relevé, aucune courbe ; en entrée, les factures à encaisser à leur échéance, lues dans `totaux_a_encaisser` ; en sortie, les factures d'achat à payer à leur échéance, lues dans `totaux_a_payer`, celles sans échéance en une ligne à part, avec « Charges », les charges validées dont la date de paiement tombe dans ces semaines, lues sur l'index de cette date, et les échéances connues de la page ; ce qui est en retard compte dans la semaine en cours ; chaque montant ne vient que des établissements de la portée de la personne où elle voit ces documents, et des charges de « Toute la société » qu'elle voit (décision de Claude, option recommandée).
  - [CCB51] La page « Impôts et taxes » montre les échéances de la société, avec ou sans comptable (voir « Production comptable du cabinet », « Échéances de la société ») (décision de Claude) ; PILIQI n'estime pas la cotisation foncière des entreprises.
    - [CCB52] Le comptable, cabinet lié ou expert-comptable déclaré, lit les mêmes échéances dans « Échéancier », dans l'espace comptable : il y ajoute celles qu'il suit et y note les dépôts qu'il fait hors de PILIQI, comme le propriétaire ; une échéance passée sans dépôt y dit « Échéance passée : aucun dépôt n'est enregistré dans PILIQI. » (voir « Cabinets d'expertise comptable ») (décision de Claude, option recommandée).
    - [CCB53] Elle montre aussi la dernière estimation enregistrée de l'impôt sur les sociétés et de ses acomptes, avec son auteur et sa date, les précédentes restant lisibles. Avec « Comptabilité », une société sans comptable a ce calcul : par « Estimer l'impôt », le propriétaire la prépare et l'enregistre lui-même pour un exercice « Tenue dans PILIQI », avec le même calcul, les mêmes champs et les mêmes règles que le comptable, sans message ni remise (voir « Autres missions du cabinet », « Impôt sur les sociétés ») (décision de l'éditeur) ; avec un comptable, il garde ce geste en « Tenue dans PILIQI » et lit l'estimation de son comptable en « Tenue par mon expert-comptable » (décision de Claude, option recommandée).
