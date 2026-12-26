import json
JM='JM J. Morel Propriétaire · SAS Atelier Morel'; NB='NB N. Bernard Administrateur · SAS Atelier Morel'
regles=[
 {"cle":f"menu|{JM}|fournisseurs","decision":"hors","cible_hors":"04:N4.1-fournisseurs-de-la-societe","raison":"entrée « Fournisseurs » du menu de la société : la liste des fournisseurs, dessinée en partie 04 pour une autre société d'exemple (la page de cette partie est une page « introuvable »)"},
 {"cle":f"menu|{JM}|données personnelles","decision":"hors","cible_hors":"21:N21.1-donnees-personnelles-demandes","raison":"entrée « Données personnelles » : les demandes de la société, partie 21 (autre société d'exemple, même rôle)"},
 {"cle":f"menu|{NB}|données personnelles","decision":"hors","cible_hors":"21:N21.1-donnees-personnelles-compte-sans-acces","raison":"entrée « Données personnelles » vue par un administrateur de tous les établissements : l'écran « compte sans accès », partie 21"},
 {"cle":"contenu|ouvrir la paie|go","decision":"hors","cible_hors":"18:E18.1-paie-pieces-deposees-et-dsn-a-deposer","raison":"« Ouvrir la paie » : la page Paie de J. Morel (même compte), partie 18"},
 {"cle":"contenu|noter le dépôt de la dsn|","decision":"hors","cible_hors":"18:E18.1-paie-dsn-deposee-et-historique","raison":"DSN notée comme déposée : l'écran « Paie · DSN déposée et historique », partie 18 (pour une autre société d'exemple)"},
]
json.dump({"partie":"26c","commencer":"E18.3-remunerations-atelier-morel","regles":regles,"elements":[]},open('parties/26c/decisions.json','w'),ensure_ascii=False,indent=1)
