# Éléments à décider · partie 1

379 éléments à décider en 38 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|rôle et autorisations|` · 49 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #38 « Rôle et autorisations »
  - suggestion : `B-autorisations-observateur` (1.0) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (1.0) · Rôle et autorisations · vendeur
  - suggestion : `B-autorisations-vendeur-occasion` (1.0) · Rôle et autorisations · établissement « Objets d’occasion »

## `contenu|retirer de la société|` · 48 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #42 « Retirer de la société »
  - suggestion : `N1-retirer-compte-societe-confirmation` (1.0) · Équipe · retirer de la société
  - suggestion : `A-modification-decocher-revente` (0.5) · Décocher « Revente d’articles »
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection

## `contenu|redonner l’accès|` · 45 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #40 « Redonner l’accès »
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection

## `contenu|suspendre|` · 45 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #41 « Suspendre »
  - suggestion : `N1-suspendre-compte-etablissement-confirmation` (1.0) · Équipe · suspendre un compte

## `contenu|nommer responsable|` · 30 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #45 « Nommer responsable »
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir` (1.0) · Équipe · nommer responsable
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (0.5) · Équipe · créer un compte
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir-apres` (0.5) · Équipe · responsable nommé

## `contenu|créer un compte n|` · 17 élément(s) · 17 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #30 « Créer un compte N »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (1.0) · Équipe · créer un compte
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|prix de vente` · 14 élément(s) · 14 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `B-equipe` #27 « Prix de vente »
  - suggestion : `A-creation-etape-3` · Créer un établissement · étape 3, Votre vente
  - suggestion : `C4-refus-occasion-sans-revente` · Refus · « Objets d’occasion » sans « Revente d’articles »

## `contenu|établissements|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-1` #26 « Établissements »
  - suggestion : `A-etablissements` (1.0) · Établissements
  - suggestion : `A-modification-decocher-occasion` (1.0) · Décocher « Objets d’occasion »
  - suggestion : `C5-refus-activites-administrateur` (1.0) · Refus · administrateur d’une sélection

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|comptes` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `A-etablissements` #7 « Comptes »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant-apres` · Équipe · compte créé
  - suggestion : `N1-suspendre-compte-etablissement-confirmation-apres` · Équipe · compte suspendu
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` · Équipe · compte retiré

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|les caisses` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `A-etablissements` #12 « Les caisses »
  - suggestion : `C1-refus-caisse-ouverte` · Refus · décocher « Je vends moi-même ici », caisse ouverte

## `contenu|céder l’établissement|` · 9 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #39 « Céder l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|fermer l’établissement|` · 9 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #38 « Fermer l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|changer de siret|` · 8 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #37 « Changer de SIRET »

## `contenu|continuer|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-1` #31 « Continuer »

## `contenu|modifier|` · 6 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `A-creation` #27 « Modifier »
  - suggestion : `A-creation-etape-4` (1.0) · Créer un établissement · étape 4, Récapitulatif

## `contenu|enregistrer|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-modification` #33 « Enregistrer »

## `contenu|gérer|` · 5 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #35 « Gérer »

## `contenu|enregistrer les activités|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `A-modification` #35 « Enregistrer les activités »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-etape-4` (0.5) · Créer un établissement · étape 4, Récapitulatif

## `contenu|indiquer comme principal|` · 4 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #43 « Indiquer comme principal »
  - suggestion : `B-autorisations-observateur` (0.33) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (0.33) · Rôle et autorisations · vendeur
  - suggestion : `C5-refus-activites-administrateur` (0.33) · Refus · administrateur d’une sélection

## `contenu|retour|` · 4 élément(s) · 4 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `A-creation` #30 « Retour »

## `contenu|équipe|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `A-modification` #37 « Équipe »
  - suggestion : `B-equipe` (1.0) · Équipe de l’établissement
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (1.0) · Équipe · créer un compte
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant-apres` (1.0) · Équipe · compte créé

## `fenetre|annuler|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `B-autorisations-vendeur-occasion` #53 « Annuler »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` (0.909) · Équipe · compte réactivé
  - suggestion : `B-equipe` (0.496) · Équipe de l’établissement
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.48) · Équipe · compte retiré

## `fenetre|fermer|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `B-autorisations-vendeur-occasion` #48 « Fermer »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` (0.909) · Équipe · compte réactivé
  - suggestion : `B-equipe` (0.496) · Équipe de l’établissement
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.48) · Équipe · compte retiré

## `contenu|annuler|` · 3 élément(s) · 3 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `A-creation-etape-1` #30 « Annuler »
  - suggestion : `A-modification-decocher-revente` (1.0) · Décocher « Revente d’articles »

## `contenu|réactiver|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N1-suspendre-compte-etablissement-confirmation-apres` #45 « Réactiver »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation` (1.0) · Équipe · réactiver un compte

## `fenetre|enregistrer|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `B-autorisations-vendeur` #60 « Enregistrer »

## `fenetre|revenir au modèle|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `B-autorisations-vendeur` #58 « Revenir au modèle »
  - suggestion : `B-autorisations-observateur` (0.5) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur-occasion` (0.5) · Rôle et autorisations · établissement « Objets d’occasion »

## `fenetre|cocher|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `B-cocher-je-vends` #57 « Cocher »

## `fenetre|décocher et retirer ces autorisations|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A-modification-decocher-revente` #40 « Décocher et retirer ces autorisations »
  - suggestion : `A-modification-decocher-occasion` (0.33) · Décocher « Objets d’occasion »
  - suggestion : `B-autorisations-observateur` (0.33) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (0.33) · Rôle et autorisations · vendeur

## `contenu|créer l’établissement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-4` #31 « Créer l’établissement »
  - suggestion : `A-creation` (1.0) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (1.0) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (1.0) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|créer un établissement n|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #26 « Créer un établissement N »
  - suggestion : `A-creation` (1.0) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (1.0) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (1.0) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|rouvrir l’établissement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #54 « Rouvrir l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `fenetre|créer le compte|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-creer-compte-dans-etablissement-role-identifiant` #57 « Créer le compte »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `fenetre|nommer responsable|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-nommer-responsable-vendeur-ou-observateur-confir` #57 « Nommer responsable »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (0.5) · Équipe · créer un compte
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir-apres` (0.5) · Équipe · responsable nommé

## `fenetre|retirer de la société|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-retirer-compte-societe-confirmation` #57 « Retirer de la société »
  - suggestion : `A-modification-decocher-revente` (0.5) · Décocher « Revente d’articles »
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection
  - suggestion : `N1-suspendre-compte-etablissement-confirmation-apres` (0.5) · Équipe · compte suspendu

## `fenetre|réactiver|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-reactiver-compte-suspendu-confirmation` #50 « Réactiver »
  - suggestion : `N1-suspendre-compte-etablissement-confirmation-apres` (1.0) · Équipe · compte suspendu

## `fenetre|suspendre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-suspendre-compte-etablissement-confirmation` #57 « Suspendre »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|comptes` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `A-modification-decocher-occasion` #7 « Comptes »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` · Équipe · compte réactivé
