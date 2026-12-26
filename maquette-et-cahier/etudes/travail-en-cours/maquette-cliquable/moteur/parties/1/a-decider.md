# Éléments à décider · partie 1

312 éléments à décider en 35 gestes distincts (clé = `zone|libellé|data-a`, ou `menu|compte|libellé`).
Une décision de règle (`regles`) par clé règle tous les éléments de la clé ; une décision d'élément (`elements`) règle un seul élément.

## `contenu|rôle et autorisations|` · 40 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #37 « Rôle et autorisations »
  - suggestion : `B-autorisations-observateur` (1.0) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (1.0) · Rôle et autorisations · vendeur
  - suggestion : `B-autorisations-vendeur-occasion` (1.0) · Rôle et autorisations · établissement « Objets d’occasion »

## `contenu|retirer de la société|` · 39 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #41 « Retirer de la société »
  - suggestion : `N1-retirer-compte-societe-confirmation` (1.0) · Retirer de la société
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.5) · Compte retiré de la société

## `contenu|redonner l’accès|` · 36 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #39 « Redonner l’accès »
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection

## `contenu|suspendre|` · 36 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #40 « Suspendre »
  - suggestion : `N1-suspendre-compte-etablissement-confirmation` (1.0) · Équipe · suspendre un compte

## `contenu|nommer responsable|` · 24 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #44 « Nommer responsable »
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir` (1.0) · Équipe · nommer responsable
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (0.5) · Équipe · créer un compte
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir-apres` (0.5) · Équipe · responsable nommé

## `contenu|créer un compte n|` · 14 élément(s) · 14 page(s)
- motif : résultat à nommer
- premier : `B-equipe` #31 « Créer un compte N »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (1.0) · Équipe · créer un compte
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire

## `contenu|établissements|` · 12 élément(s) · 12 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-1` #18 « Établissements »
  - suggestion : `A-etablissements` (1.0) · Établissements
  - suggestion : `A-modification-decocher-occasion` (1.0) · Décocher « Objets d’occasion »
  - suggestion : `C5-refus-activites-administrateur` (1.0) · Refus · administrateur d’une sélection

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|comptes` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `A-etablissements` #8 « Comptes »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant-apres` · Équipe · compte créé
  - suggestion : `N1-suspendre-compte-etablissement-confirmation-apres` · Équipe · compte suspendu
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` · Compte retiré de la société

## `menu|CF C. Ferrand Propriétaire · SAS Maison Ferrand|prix de vente` · 11 élément(s) · 11 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `B-equipe` #28 « Prix de vente »
  - suggestion : `C4-refus-occasion-sans-revente` · Refus · « Objets d’occasion » sans « Revente d’articles »

## `contenu|céder l’établissement|` · 9 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #31 « Céder l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|fermer l’établissement|` · 9 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #30 « Fermer l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|changer de siret|` · 8 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #29 « Changer de SIRET »

## `contenu|continuer|` · 6 élément(s) · 6 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-1` #23 « Continuer »

## `contenu|enregistrer|` · 5 élément(s) · 5 page(s)
- motif : résultat à nommer
- premier : `A-modification` #25 « Enregistrer »

## `contenu|gérer|` · 5 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #27 « Gérer »

## `contenu|annuler|` · 4 élément(s) · 4 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `A-creation-etape-1` #22 « Annuler »

## `contenu|enregistrer les activités|` · 4 élément(s) · 4 page(s)
- motif : résultat à nommer
- premier : `A-modification` #27 « Enregistrer les activités »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités

## `contenu|indiquer comme principal|` · 4 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #35 « Indiquer comme principal »
  - suggestion : `B-autorisations-observateur` (0.33) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (0.33) · Rôle et autorisations · vendeur
  - suggestion : `C5-refus-activites-administrateur` (0.33) · Refus · administrateur d’une sélection

## `contenu|modifier|` · 4 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `A-creation` #19 « Modifier »

## `fenetre|annuler|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `B-autorisations-vendeur-occasion` #52 « Annuler »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` (0.88) · Équipe · compte réactivé
  - suggestion : `B-equipe` (0.391) · Équipe de l’établissement
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.375) · Compte retiré de la société

## `fenetre|fermer|` · 4 élément(s) · 4 page(s)
- motif : fermer la fenêtre : aucun fond identique unique, voir les pages proches
- premier : `B-autorisations-vendeur-occasion` #47 « Fermer »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` (0.88) · Équipe · compte réactivé
  - suggestion : `B-equipe` (0.391) · Équipe de l’établissement
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.375) · Compte retiré de la société

## `contenu|retour|` · 3 élément(s) · 3 page(s)
- motif : retour / annuler hors fenêtre : page d'où l'on vient
- premier : `A-creation` #22 « Retour »

## `contenu|réactiver|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `N1-suspendre-compte-etablissement-confirmation-apres` #44 « Réactiver »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation` (1.0) · Équipe · réactiver un compte

## `fenetre|enregistrer|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `B-autorisations-vendeur` #59 « Enregistrer »

## `fenetre|revenir au modèle|` · 3 élément(s) · 3 page(s)
- motif : résultat à nommer
- premier : `B-autorisations-vendeur` #57 « Revenir au modèle »
  - suggestion : `B-autorisations-observateur` (0.5) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur-occasion` (0.5) · Rôle et autorisations · établissement « Objets d’occasion »

## `fenetre|décocher et retirer ces autorisations|` · 2 élément(s) · 2 page(s)
- motif : résultat à nommer
- premier : `A-modification-decocher-revente` #30 « Décocher et retirer ces autorisations »
  - suggestion : `A-modification-decocher-occasion` (0.33) · Décocher « Objets d’occasion »
  - suggestion : `B-autorisations-observateur` (0.33) · Rôle et autorisations · observateur
  - suggestion : `B-autorisations-vendeur` (0.33) · Rôle et autorisations · vendeur

## `contenu|créer l’établissement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-creation-etape-4` #22 « Créer l’établissement »
  - suggestion : `A-creation` (1.0) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (1.0) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (1.0) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|créer un établissement n|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #18 « Créer un établissement N »
  - suggestion : `A-creation` (1.0) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (1.0) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (1.0) · Créer un établissement · étape 1, Répertoire Sirene

## `contenu|rouvrir l’établissement|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `A-etablissements` #46 « Rouvrir l’établissement »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `fenetre|créer le compte|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-creer-compte-dans-etablissement-role-identifiant` #56 « Créer le compte »
  - suggestion : `A-creation` (0.5) · Créer un établissement · étape 2, Activités
  - suggestion : `A-creation-bulle` (0.5) · Créer un établissement · bulle du territoire
  - suggestion : `A-creation-etape-1` (0.5) · Créer un établissement · étape 1, Répertoire Sirene

## `fenetre|nommer responsable|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-nommer-responsable-vendeur-ou-observateur-confir` #56 « Nommer responsable »
  - suggestion : `N1-creer-compte-dans-etablissement-role-identifiant` (0.5) · Équipe · créer un compte
  - suggestion : `N1-nommer-responsable-vendeur-ou-observateur-confir-apres` (0.5) · Équipe · responsable nommé

## `fenetre|retirer de la société|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-retirer-compte-societe-confirmation` #56 « Retirer de la société »
  - suggestion : `C5-refus-activites-administrateur` (0.5) · Refus · administrateur d’une sélection
  - suggestion : `N1-retirer-compte-societe-confirmation-apres` (0.5) · Compte retiré de la société

## `fenetre|réactiver|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-reactiver-compte-suspendu-confirmation` #49 « Réactiver »

## `fenetre|suspendre|` · 1 élément(s) · 1 page(s)
- motif : résultat à nommer
- premier : `N1-suspendre-compte-etablissement-confirmation` #56 « Suspendre »

## `menu|SH S. Haddad Propriétaire · SAS Mobile Express|comptes` · 1 élément(s) · 1 page(s)
- motif : menu : aucune page de ce compte pour cette entrée, mais ce compte a des pages d'un autre espace (société, cabinet…) qui portent ce mot : l'entrée change peut-être d'espace
- premier : `A-modification-decocher-occasion` #8 « Comptes »
  - suggestion : `N1-reactiver-compte-suspendu-confirmation-apres` · Équipe · compte réactivé
