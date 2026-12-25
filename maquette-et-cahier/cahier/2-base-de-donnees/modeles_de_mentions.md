# modeles_de_mentions

- Niveau : Site (globale)
- Partie : etablissement/chantiers
- Reprend : nouvelle
- Rôle : texte, mot pour mot, des mentions du taux réduit des travaux dans un logement ; le document copie le texte et sa référence.
- Règles : outillage.md:53-57, hebergement-chantiers-location.md:70,81-89, isolation-et-lectures.md:53, tables-de-la-base.md:30
- Droits : ajout seul
- Formulaire : aucune — une migration ou une commande de l'éditeur écrit la table
- Conservation : sans effacement

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| sorte | liste(certification_devis, certification_facture, reparation_entretien, travaux_urgence) | non | — | certification du client sur un devis ou sur une facture, ou mention qui en tient lieu |
| taux | taux(550,1000) | oui | — | taux de la certification, 5,5 % ou 10 % ; vide pour une mention qui en tient lieu |
| texte | texte(1,10000) | non | — | texte de la mention, mot pour mot |
| reference | texte(1,200) | non | — | référence imprimée sous la mention |
| publie_le | jour | non | — | date de publication au BOFiP |
| du | jour | non | — | premier jour d'effet, comparé à la date du devis, ou de la facture sans devis |
| au | jour | oui | — | dernier jour d'effet ; vide : jusqu'à la ligne qui la suit |
| source | texte(1,500) | non | — | adresse ou fichier de la source |
| lu_le | jour | non | — | date de lecture de la source ; de deux lignes du même jour d'effet, la dernière lue vaut |

- Unique : (sorte, taux, du, lu_le) nuls égaux
- Contrôle : `modeles_de_mentions_taux_d_une_certification` : `(sorte IN ('certification_devis', 'certification_facture')) = (taux IS NOT NULL)`
- Contrôle : `modeles_de_mentions_taux_permis` : `taux IS NULL OR taux IN (550, 1000)`
- Contrôle : `modeles_de_mentions_periode` : `au IS NULL OR au >= du`
