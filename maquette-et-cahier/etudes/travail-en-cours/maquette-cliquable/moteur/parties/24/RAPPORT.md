# Rapport — partie 24 « Abonnement » : reprise du 20/12/2026 puis version d'origine

## Reprise du 20/12/2026 (politique Autre exemple)

### Durée

Début 02:38:36 UTC, fin 02:47:13 UTC (dernier `construire.py` / `verifier.py`) : **8 min 37 s** (heure du mur, `date -u`). Méthode : copie de `decisions.json` en `outils/decisions.avant-reprise.json`, puis script `outils/reprise.py` (idempotent : il repart de la copie « avant reprise » et réécrit `decisions.json` ; une table « écran à dessiner → page qui le montre pour un autre compte »), `construire.py`, `verifier.py`, contrôle des pixels, parcours cliqué `outils/parcours-reprise.js`.

### Avant → après

| | Avant la reprise | Après |
|---|---|---|
| Liens (page → page de la partie) | 490 | **581**, dont **62 « Autre exemple »** (pointillés bleus) |
| « Hors » (autre partie, grisé) | 1 966 | 1 982 (+15 « Gérer » → `1:A-modification`, +1 « Ouvrir PILIQI » → `11:E11.5-accueil-de-la-societe`) |
| « À dessiner » | 197 boutons, 51 écrans | **90 boutons, 20 écrans** |
| dont « manque pour le code » | non classé | **9 boutons, 1 écran** (« Indiquer comme principal ») |
| dont « manque pour la maquette seulement » | non classé | 81 boutons, 19 écrans |
| « Au plus proche » | 43 | 75 |
| Affichage / sans effet | 403 / 2 | 403 / 2 |
| Pages atteignables depuis « Commencer » par les seuls liens | **4 / 114** | **28 / 114** |
| `verifier.py 24` | OK | **OK** (3 058 éléments, 0 « à décider », 115/115 depuis l'index) |

Éléments : 1 864 mécaniques, 524 décidés par règle de clé, 670 par élément (avant : 539 et 655). 113 éléments réécrits (107 « à dessiner » reliés + 6 « Fermer »/« Annuler » des aperçus PDF).

### Ce qui a été relié (107 boutons sur 197)

- **Parcours de l'éditeur, cliquable de bout en bout** (vérifié avec Playwright, 1280 et 390 px, sans erreur de script ni défilement horizontal) : « Commencer » → N24.11 « Votre formule » (premières étapes d'É. Garnier) → menu « Vérification » → E24.1 (Brasserie du Quai validée) → « Voir votre abonnement » → page « Abonnement » (`N24.1-abonnement-actif`, **Autre exemple** : S. Haddad) ; ou « Ajouter un moyen de paiement » → `N24.3-fenetre-carte` (Autre exemple) → « Annuler » → page « Abonnement » → « Changer votre formule et vos options » → `N24.10-changer-votre-formule-fenetre` → « Enregistrer le changement » → `N24.1-abonnement-baisse-a-venir` → « Annuler ce changement » → page « Abonnement » → « Passer à l'année » → `N24.13-passer-a-l-annee-fenetre` → confirmer → `N24.1-abonnement-a-l-annee` (Autre exemple : Hôtel des Tilleuls, payé à l'année) → « Revenir au paiement chaque mois » → `N24.13-revenir-au-mois-fenetre` → confirmer → page « Abonnement » payée chaque mois (Autre exemple) → retour.
- Fenêtre « Régler maintenant » (Atelier Morel, Troc Multimédia) → celle de S. Haddad ; onglet « Factures de PILIQI » (Atelier Morel, Hôtel des Tilleuls, Logistique Rivage, Troc, L. Fontaine) → celui de S. Haddad ; « Changer le moyen de paiement » (Hôtel des Tilleuls, Atelier Morel, Logistique Rivage, Brasserie) → celle de S. Haddad ; « Résilier l'abonnement » (Atelier Morel, Logistique Rivage, Maison Ferrand) → celle de S. Haddad ; page « Abonnement » vue par M. Bailly → celle de L. Fontaine ; résultats de « Réactiver », « Confirmer la résiliation », « Passer à l'année », « Revenir au mois » → la page d'un autre compte qui montre cet état.
- Même compte, autre donnée (« au plus proche ») : aperçus PDF de factures (…000010, …000006 à …000009 de S. Haddad → …000012 ; …000002 de l'Hôtel des Tilleuls → …000003), retour du prestataire carte •••• 4242 → retour SEPA, « Fermer l'établissement » de Lyon, Fort-de-France et Saint-Pierre → la fenêtre dessinée pour Marigot, « Changer votre formule » de l'Hôtel des Tilleuls après 40 factures → la fenêtre à 20 factures en plus ; « Fermer » et « Annuler » des trois aperçus PDF de l'Hôtel des Tilleuls → la liste « Factures de PILIQI » de S. Haddad (la page sous la fenêtre, non dessinée pour ce compte).
- « Gérer » (15) → fiche d'un établissement de la Maison Ferrand, dessinée en partie 1 (`1:A-modification`) ; « Ouvrir PILIQI » de l'e-mail de réactivation → tableau de bord de la société, partie 11.
- « Hors » ou « au plus proche » choisis seulement parce que la fenêtre n'existait que pour une autre société : aucun autre cas trouvé que ceux ci-dessus ; les « hors » restants renvoient à une autre partie pour le même compte ou pour un compte du même côté (cabinet, administrateur) ; les entrées de menu restent au même compte (règle 7).

### Écrans encore « à dessiner » (20 écrans, 90 boutons)

Aucune page d'aucune partie ne montre ces résultats, pour aucun compte. Classement : **C** = manque pour le code (aucune règle ni aucun écran ne dit ce que fait le geste) ; **M** = manque pour la maquette seulement (une règle ou un écran voisin le dit).

| # | Écran à dessiner | Boutons | Pages | Classe |
|---|---|---|---|---|
| 1 | Confirmation « Vérifié après appel » d'une alerte | 9 | cartes « À faire » (E24.4, E24.6-*, N24.8-*) | M (catalogue.md l. 105 ; vitesse-et-tables-de-totaux.md l. 64) |
| 2 | Annulation de la nomination d'un administrateur | 8 | idem | M (comptes-et-equipe.md l. 43) |
| 3 | Nomination d'un administrateur gardée | 8 | idem | M (comptes-et-equipe.md l. 43) |
| 4 | Création de la démonstration de la société | 5 | idem | M : `26:F26.17` retire la carte « Ma démonstration » ; ces pages montrent encore l'ancienne carte (ecrans.md l. 19) |
| 5 | Chiffres détaillés d'un graphique du tableau de bord | 15 | idem | M (tableau-de-bord.md l. 79) |
| 6 | Liste des établissements après création, société validée | 1 | E24.5-creation-derniere-etape-apres-la-validation | M |
| 7 | Liste des établissements après création, société à valider | 1 | E24.5-creation-derniere-etape-avant-la-validation | M |
| 8 | Changement de SIRET d'un établissement | 12 | E24.5-etablissements-compte-ce-mois et ses fenêtres | M (societe-et-etablissements.md l. 105 ; champs de la fenêtre non dessinés) |
| 9 | Établissement indiqué comme principal (siège) | 9 | idem | **C** (aucune règle ne dit comment le principal change ni ce qu'il change) |
| 10 | Liste après la fermeture de Marigot (Fermés 2) | 1 | E24.5-fermer-un-etablissement-fenetre | M |
| 11 | Liste après la réouverture de Gustavia (Ouverts 5) | 1 | E24.5-rouvrir-un-etablissement-fenetre | M |
| 12 | Aperçu du PDF des CG, version du 03/12/2027 | 1 | E24.9-conditions-changent-prix | M (le texte est celui de `2b:N11-conditions-generales`) |
| 13 | Aperçu du PDF de la version acceptée (01/09/2027) | 1 | idem | M |
| 14 | Aperçu du PDF d'une version des CG | 4 | E24.9-conditions-generales-abonnement | M |
| 15 | Retrait d'une invitation envoyée par le cabinet (confirmation) | 3 | R24.1-dossiers-invitations-envoyees-qui-paie | M (cabinets.md l. 45) |
| 16 | Cabinet Exemple : fenêtre « Changer le moyen de paiement » | 3 | N24.1-abonnement-cabinet*, R24.2-accueil-du-cabinet-menu-et-a-faire | M (même fenêtre que celle d'une société ; abonnements-formules.md l. 27) |
| 17 | Cabinet Exemple : fenêtre « Changer votre formule et vos options » | 2 | N24.1-abonnement-cabinet* | M |
| 18 | Cabinet Exemple : fenêtre « Passer à l'année » | 2 | idem | M |
| 19 | Cabinet Exemple : onglet « Factures de PILIQI » | 2 | idem | M |
| 20 | Cabinet Exemple : fenêtre « Résilier l'abonnement » | 2 | idem | M |

Les écrans 16 à 20 ne se relient pas à la fenêtre d'une société : le moteur refuse (à juste titre) un lien de contenu du cabinet vers un compte de société. Détail page par page : `ecrans-a-dessiner.json`.

### Contrôle visuel et parcours

Pixels : `N24.11-premieres-etapes-votre-formule` et `N24.3-fenetre-carte`, 390 et 1280 px, clair et sombre : 8 paires, 6 identiques, 2 avec 21 à 35 pixels différents (zone du bouton d'en-tête, écart max 3). Parcours Playwright (`outils/parcours-reprise.js`, sous `flock`) : 15 étapes OK à 1280 et à 390 px.

### Ce qui m'a gêné

- `construire.py` affiche les erreurs de `decisions.json` en fin de sortie et ne reconstruit rien ; si on enchaîne `verifier.py` sans lire, on contrôle les anciennes pages (erreurs « marque manque au lieu de lien »).
- Un « Autre exemple » ne couvre pas « même compte, autre donnée » (autre facture, autre établissement) : j'ai utilisé `au_plus_proche: true` sur une décision `page`, ce que le LISEZMOI ne décrit que pour « Fermer » ; ces 75 liens ne sont pas marqués visuellement.
- Pas de moyen de dire « état non dessiné » pour un bouton de confirmation (liste après fermeture, par exemple) sans soit mentir par un lien, soit garder « à dessiner » : j'ai gardé « à dessiner » quand l'état d'arrivée (compteurs, ligne ajoutée) n'est dessiné nulle part.
- Les pages d'état (retard, suspension, cartes du tableau de bord, e-mails) ne s'atteignent que par l'index : « 28 / 114 depuis Commencer » est le maximum naturel sans inventer de liens entre états.

---

# Version d'origine (avant la reprise, politique « même compte »)

## Rapport d'origine — partie 24 « Abonnement » rendue cliquable

## 1. Durée

- Début : 02:12:38 UTC (20/12/2026) ; fin : 02:30:33 UTC ; durée : 17 min 55 s (heure du mur, `date -u`). Le temps de réflexion du modèle n'est pas reflété finement par l'horloge (elle a peu avancé pendant que je lisais et décidais).
- Étapes : inventaire (1 commande), lecture des 1 194 éléments « à décider » (161 gestes), écriture d'un générateur (`outils/generer.py`) qui contient ma table de décisions, construction, vérification, contrôle des pixels, parcours Playwright, rapport.

## 2. Éléments : mécanique et décidés

| | Nombre |
|---|---|
| Éléments au total (114 pages) | 3 058 |
| Mécaniques (règles 2 à 7 du moteur) | 1 864 (61 %) |
| « À décider » (161 gestes distincts) | 1 194 |
| Décidés par moi par **règle de clé** (83 règles dans `decisions.json`) | 539 |
| Décidés par moi **élément par élément** (655 entrées avec libellé) | 655 |

Par règle mécanique : règle 5 (affichage) 395 ; règle 3 (route ou menu d'une autre partie, grisé) 1 375 ; règle 7 (menu/en-tête, même compte) 68 ; règle 2 (lien ou onglet de la même partie) 2 ; règle 6 (désactivé) 2 ; règle 4 (« Fermer » à fond identique) 22 — comptes de l'inventaire (les « à décider » en contiennent une partie de chacune).

Méthode de décision : chaque entrée suit la politique fixe du LISEZMOI.md : même compte (même société, même facture, même date) ; « Fermer »/« Annuler »/« Retour » → la page sous la fenêtre (état dessiné le plus proche, marqué « au plus proche », 43 cas) ; résultat dessiné dans une autre partie → « hors » avec cible trouvée dans `_global.json` ou dans les galeries `images-module-*` ; « à dessiner » seulement si aucune page n'existe. Les décisions sont dans `decisions.json`, chacune avec sa `raison`. Auto-contrôle ajouté (hors moteur) : sur **toutes** les décisions « page », y compris mécaniques, 0 lien vers un autre compte (le vérificateur ne contrôle le compte que pour les entrées de menu/en-tête).

## 3. Marques obtenues (`construire.py 24`)

| Marque | Nombre |
|---|---|
| Liens (page → page de la partie) | 490 |
| « Hors » (grisés, route vers une autre partie) | 1 966 (dont 591 décidés par moi) |
| « Écran à dessiner » | 197 gestes = **51 écrans distincts** |
| Affichage (gestes qui ne changent que l'affichage) | 403 |
| Sans effet | 2 |
| Dont « au plus proche » | 43 |

## 4. Écrans à dessiner (51)

Ceux qui cassent le parcours décrit par l'éditeur sont le n° 3 (page « Abonnement » du propriétaire de la Brasserie du Quai juste après la validation) et le n° 2 (sa fenêtre « Ajouter un moyen de paiement ») : la société qui vient de créer son compte et d'être validée n'a aucun écran « Abonnement » de son propre compte. Le n° 1 est la même page vue en lecture seule par l'administrateur.

1. **Page « Abonnement » de la Brasserie du Quai vue par M. Bailly, administrateur (lecture seule, sans bouton)** — bouton(s) : « Voir votre abonnement » (1 geste(s)) — depuis : E24.1-verification-validee-abonnement-administrateur
2. **Fenêtre « Changer le moyen de paiement » de SAS Brasserie du Quai** — bouton(s) : « Ajouter un moyen de paiement » (1 geste(s)) — depuis : E24.1-verification-validee-abonnement-proprietaire
3. **Page « Abonnement » de la Brasserie du Quai juste après la validation (aucune facture, formule choisie, moyen de paiement à ajouter)** — bouton(s) : « Voir votre abonnement » (1 geste(s)) — depuis : E24.1-verification-validee-abonnement-proprietaire
4. **Fenêtre « Régler maintenant » de SAS Atelier Morel (reste dû, société suspendue ou facture due)** — bouton(s) : « Régler maintenant » (4 geste(s)) — depuis : E24.2-societe-suspendue-pour-impaye-proprietaire, EM24.5-email-mise-en-demeure-resolution, EM24.6-email-societe-suspendue-pour-impaye, N24.1-abonnement-suspendue-pour-impaye
5. **Onglet « Factures de PILIQI » de SAS Atelier Morel** — bouton(s) : « Voir les factures de PILIQI » (8 geste(s)) — depuis : E24.2-societe-suspendue-pour-impaye-proprietaire, E24.3-societe-resiliee-factures-et-reactivation, N24.1-abonnement-resiliee, N24.1-abonnement-suspendue-par-l-editeur …
6. **Confirmation « vérifié après appel » d’une alerte** — bouton(s) : « Vérifié après appel » (9 geste(s)) — depuis : E24.4-menu-societe-abonnement, E24.6-a-faire-changement-de-prix, E24.6-a-faire-moyen-de-paiement, E24.6-a-faire-retard-et-suspension …
7. **Annulation de la nomination d’un administrateur** — bouton(s) : « Annuler la nomination » (8 geste(s)) — depuis : E24.4-menu-societe-abonnement, E24.6-a-faire-changement-de-prix, E24.6-a-faire-moyen-de-paiement, E24.6-a-faire-retard-et-suspension …
8. **Nomination d’un administrateur gardée** — bouton(s) : « Garder » (8 geste(s)) — depuis : E24.4-menu-societe-abonnement, E24.6-a-faire-changement-de-prix, E24.6-a-faire-moyen-de-paiement, E24.6-a-faire-retard-et-suspension …
9. **Création de la démonstration de la société** — bouton(s) : « Créer ma démonstration » (5 geste(s)) — depuis : E24.4-menu-societe-abonnement, N24.8-changement-de-prix, N24.8-prelevement-rejete, N24.8-sans-moyen …
10. **Chiffres détaillés d’un graphique du tableau de bord** — bouton(s) : « Voir les chiffres » (15 geste(s)) — depuis : E24.4-menu-societe-abonnement, N24.8-changement-de-prix, N24.8-prelevement-rejete, N24.8-sans-moyen …
11. **Liste des établissements de la Maison Ferrand avec le nouvel établissement créé (société validée : compté dès aujourd'hui)** — bouton(s) : « Créer l’établissement » (1 geste(s)) — depuis : E24.5-creation-derniere-etape-apres-la-validation
12. **Liste des établissements de la Maison Ferrand avec le nouvel établissement créé (société à valider : rien n'est facturé)** — bouton(s) : « Créer l’établissement » (1 geste(s)) — depuis : E24.5-creation-derniere-etape-avant-la-validation
13. **Gestion d'un établissement de la Maison Ferrand (bouton « Gérer »)** — bouton(s) : « Gérer » (15 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
14. **Changement de SIRET d'un établissement de la Maison Ferrand** — bouton(s) : « Changer de SIRET » (12 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
15. **Fenêtre « Fermer l’établissement » de Lyon · Les Halles** — bouton(s) : « Fermer l’établissement » (3 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
16. **Établissement indiqué comme principal (siège) de la Maison Ferrand** — bouton(s) : « Indiquer comme principal » (9 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
17. **Fenêtre « Fermer l’établissement » de Fort-de-France · Martinique** — bouton(s) : « Fermer l’établissement » (3 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
18. **Fenêtre « Fermer l’établissement » de Saint-Pierre · Gîte** — bouton(s) : « Fermer l’établissement » (3 geste(s)) — depuis : E24.5-etablissements-compte-ce-mois, E24.5-fermer-un-etablissement-fenetre, E24.5-rouvrir-un-etablissement-fenetre
19. **Liste des établissements de la Maison Ferrand après la fermeture de Marigot (Fermés 2)** — bouton(s) : « Fermer l’établissement » (1 geste(s)) — depuis : E24.5-fermer-un-etablissement-fenetre
20. **Liste des établissements de la Maison Ferrand après la réouverture de Gustavia (Ouverts 5)** — bouton(s) : « Rouvrir l’établissement » (1 geste(s)) — depuis : E24.5-rouvrir-un-etablissement-fenetre
21. **Fenêtre « Résilier l’abonnement » de SAS Maison Ferrand (depuis « Les conditions changent »)** — bouton(s) : « Résilier l’abonnement » (1 geste(s)) — depuis : E24.9-conditions-changent-prix
22. **Aperçu du PDF des conditions générales (version du 03/12/2027)** — bouton(s) : « Télécharger (PDF) » (1 geste(s)) — depuis : E24.9-conditions-changent-prix
23. **Aperçu du PDF de la version acceptée des conditions générales (01/09/2027)** — bouton(s) : « Version acceptée (PDF) » (1 geste(s)) — depuis : E24.9-conditions-changent-prix
24. **Aperçu du PDF d'une version des conditions générales** — bouton(s) : « PDF », « Télécharger (PDF) » (4 geste(s)) — depuis : E24.9-conditions-generales-abonnement
25. **Fenêtre « Régler maintenant » de SARL Troc Multimédia (reste dû, société suspendue ou facture due)** — bouton(s) : « Régler maintenant » (1 geste(s)) — depuis : E24.10-apres-votre-depart-factures-de-piliqi
26. **Onglet « Factures de PILIQI » de SARL Troc Multimédia (société résiliée, reste dû 50,40 €)** — bouton(s) : « Voir les factures de PILIQI » (1 geste(s)) — depuis : E24.10-apres-votre-depart-factures-de-piliqi
27. **Retrait d'une invitation envoyée par le cabinet (confirmation)** — bouton(s) : « Retirer » (3 geste(s)) — depuis : R24.1-dossiers-invitations-envoyees-qui-paie
28. **Fenêtre « Changer le moyen de paiement » de Cabinet Exemple** — bouton(s) : « Ajouter un moyen de paiement », « Changer » (3 geste(s)) — depuis : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet, R24.2-accueil-du-cabinet-menu-et-a-faire
29. **Fenêtre « Changer votre formule et vos options » de Cabinet Exemple** — bouton(s) : « Changer votre formule et vos options » (2 geste(s)) — depuis : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet
30. **Fenêtre « Passer à l’année » de Cabinet Exemple** — bouton(s) : « Passer à l’année : 15 % de moins » (2 geste(s)) — depuis : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet
31. **Onglet « Factures de PILIQI » de Cabinet Exemple** — bouton(s) : « Voir les factures de PILIQI » (2 geste(s)) — depuis : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet
32. **Fenêtre « Résilier l’abonnement » de Cabinet Exemple** — bouton(s) : « Résilier l’abonnement » (2 geste(s)) — depuis : N24.1-abonnement-cabinet, N24.1-abonnement-cabinet-espace-du-cabinet
33. **Fenêtre « Changer le moyen de paiement » de SAS Atelier Morel** — bouton(s) : « Changer » (6 geste(s)) — depuis : N24.1-abonnement-resiliee, N24.1-abonnement-suspendue-par-l-editeur, N24.1-abonnement-suspendue-pour-impaye, N24.5-reactiver-fenetre …
34. **Fenêtre « Résilier l’abonnement » de SAS Atelier Morel** — bouton(s) : « Résilier l’abonnement » (2 geste(s)) — depuis : N24.1-abonnement-suspendue-par-l-editeur, N24.1-abonnement-suspendue-pour-impaye
35. **Onglet « Factures de PILIQI » de SAS Mobile Express (L. Fontaine)** — bouton(s) : « Voir les factures de PILIQI » (1 geste(s)) — depuis : N24.1-abonnement-vue-de-l-administrateur
36. **Onglet « Factures de PILIQI » de SARL Hôtel des Tilleuls** — bouton(s) : « Factures de PILIQI », « Voir les factures de PILIQI » (14 geste(s)) — depuis : N24.1-abonnement-a-l-annee, N24.1-abonnement-annee-qui-se-renouvelle, N24.1-abonnement-au-dela-du-nombre, N24.1-abonnement-nombre-de-factures-proche …
37. **Fenêtre « Changer votre formule et vos options » de l'Hôtel des Tilleuls après la hausse à 40 factures (payé à l'année, 20 factures en plus)** — bouton(s) : « Changer votre formule et vos options » (4 geste(s)) — depuis : N24.1-abonnement-a-l-annee, N24.1-abonnement-annee-qui-se-renouvelle, N24.13-revenir-au-mois-fenetre, N24.4-resilier-a-l-annee
38. **Fenêtre « Changer le moyen de paiement » de SARL Hôtel des Tilleuls** — bouton(s) : « Changer » (7 geste(s)) — depuis : N24.1-abonnement-a-l-annee, N24.1-abonnement-annee-qui-se-renouvelle, N24.1-abonnement-au-dela-du-nombre, N24.1-abonnement-nombre-de-factures-proche …
39. **Fenêtre « Changer le moyen de paiement » de SAS Logistique Rivage** — bouton(s) : « Changer » (2 geste(s)) — depuis : N24.1-abonnement-formule-propre, N24.10-changer-votre-formule-formule-propre
40. **Onglet « Factures de PILIQI » de SAS Logistique Rivage** — bouton(s) : « Voir les factures de PILIQI » (2 geste(s)) — depuis : N24.1-abonnement-formule-propre, N24.10-changer-votre-formule-formule-propre
41. **Fenêtre « Résilier l’abonnement » de SAS Logistique Rivage** — bouton(s) : « Résilier l’abonnement » (2 geste(s)) — depuis : N24.1-abonnement-formule-propre, N24.10-changer-votre-formule-formule-propre
42. **Aperçu du PDF de la facture K7Q2XD9M4PTH8WRC-000010 de S. Haddad (octobre 2027, corrigée par l'avoir 000011)** — bouton(s) : « Télécharger le PDF » (3 geste(s)) — depuis : N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du, N24.6-avoir-de-piliqi, N24.6-facture-de-piliqi-deux-territoires
43. **Aperçu du PDF d'une facture mensuelle payée de S. Haddad (K7Q2XD9M4PTH8WRC-000006 à -000009, même modèle)** — bouton(s) : « Télécharger le PDF » (12 geste(s)) — depuis : N24.2-factures-de-piliqi-avec-factures-avoir-et-reste-du, N24.6-avoir-de-piliqi, N24.6-facture-de-piliqi-deux-territoires
44. **Retour du prestataire : carte •••• 4242 enregistrée** — bouton(s) : « Continuer sur la page de Prestataire d’encaissement (fictif) » (1 geste(s)) — depuis : N24.3-fenetre-carte
45. **Page « Abonnement » de l'Hôtel des Tilleuls après la résiliation (effet à la fin de l'année payée, 05/02/2028)** — bouton(s) : « Confirmer la résiliation » (1 geste(s)) — depuis : N24.4-resilier-a-l-annee
46. **Page « Abonnement » d'Atelier Morel réactivée (société de nouveau active)** — bouton(s) : « Réactiver » (1 geste(s)) — depuis : N24.5-reactiver-fenetre
47. **Aperçu du PDF de la facture T4W8HN2Q6ZKD9R3V-000002 de l'Hôtel des Tilleuls (factures au-delà, octobre 2027)** — bouton(s) : « Télécharger le PDF » (3 geste(s)) — depuis : N24.6-facture-de-l-annee, N24.6-facture-factures-au-dela, N24.6-facture-hausse-en-cours-d-annee
48. **Page « Abonnement » de S. Haddad après le passage à l'Étendue (perte des fonctions de la Complète, fin du lien avec le cabinet)** — bouton(s) : « Enregistrer le changement » (1 geste(s)) — depuis : N24.10-changer-votre-formule-sous-la-complete
49. **Page « Abonnement » de S. Haddad payée à l'année, après « Passer à l'année » (prend effet le 01/01/2028)** — bouton(s) : « Passer à l’année » (1 geste(s)) — depuis : N24.13-passer-a-l-annee-fenetre
50. **Page « Abonnement » de l'Hôtel des Tilleuls après « Revenir au paiement chaque mois » (dès le 06/02/2028)** — bouton(s) : « Revenir au paiement chaque mois » (1 geste(s)) — depuis : N24.13-revenir-au-mois-fenetre
51. **Tableau de bord d'Atelier Morel, société de nouveau active après paiement** — bouton(s) : « Ouvrir PILIQI » (1 geste(s)) — depuis : EM24.7-email-societe-de-nouveau-active


(Détail complet, avec page et bouton de chaque geste : `ecrans-a-dessiner.json`.)

## 5. Le parcours demandé : ce qui est cliquable et ce qui ne l'est pas

Playwright, `chromium.launch()`, 1280 px et 390 px, `deviceScaleFactor` 1, script `outils/parcours.js` :

- Segment A : index → « Commencer » → `N24.11-premieres-etapes-votre-formule` (« Votre formule ») → menu « Vérification » → `E24.1-verification-validee-abonnement-proprietaire` : OK aux deux largeurs. Ensuite « Voir votre abonnement » (Brasserie du Quai) est une marque « Écran à dessiner » : **la chaîne se rompt ici**. Aucune page de la partie ne montre l'onglet « Abonnement » de la Brasserie du Quai juste après validation (aucune facture, formule choisie, moyen de paiement à ajouter). « Saisir le code » de N24.11 est grisé (cible hors partie : `2:V2-verification-attente`).
- Segment B (SAS Mobile Express, S. Haddad) : `N24.1-abonnement-actif` → « Changer votre formule et vos options » → `N24.10-changer-votre-formule-fenetre` → « Annuler » → retour à `N24.1-abonnement-actif` ; puis « Enregistrer le changement » → `N24.1-abonnement-baisse-a-venir` → « Annuler ce changement » → `N24.1-abonnement-actif` ; « Passer à l'année » → `N24.13-passer-a-l-annee-fenetre` → fermer → `N24.1-abonnement-actif`. Tout OK à 1280 et 390 px, aucun défilement horizontal, aucune erreur de script.
- Conséquence pour l'éditeur : « choisir / changer la formule, la passer à l'année ou revenir au mois » existe en écrans pour **SAS Mobile Express, l'Hôtel des Tilleuls et Logistique Rivage** seulement ; les autres sociétés (Atelier Morel, Brasserie du Quai, Maison Ferrand, Troc Multimédia, le cabinet) y arrivent en « Écran à dessiner ». Le choix initial de la formule se fait (N24.11) avant la validation, puis se change dans l'onglet « Abonnement » du compte propriétaire (N24.10 : une baisse prend effet le 1er du mois suivant, une hausse le jour même ; N24.13 pour l'année). L'écran du changement de formule « juste après la fin du mois/de l'année » (échéance, choix à la reconduction) n'est dessiné que pour SH et SR.

## 6. Contrôle visuel (pixels)

3 pages (`N24.1-abonnement-actif`, `E24.5-etablissements-compte-ce-mois`, `N24.10-changer-votre-formule-fenetre`) × 390/1280 px × clair/sombre = 12 paires. 8 identiques ; 4 diffèrent de 8 à 35 px sur environ 1,9 à 3,0 millions (écart de couleur max 9/765), localisés dans la zone du bouton d'en-tête (≈ 1004,10–1263,53) et d'un petit cadre de E24.5 (990,707–1221,710) : sans effet visible. Aucune alerte de défilement horizontal.

## 7. Contradictions vues entre pages

1. **Dates** : N24.11 (« Votre formule ») est daté 03/12/2027 et E24.1 (validation) 06/12/2027 : écart de trois jours dans la maquette (choisir la formule dans les premières étapes du compte propriétaire est cohérent avec l'abonnement fait connecté).
2. **Société suspendue** : F24.1 dit que le dépôt de la TVA n'est plus promis ; les pages E24.2 d'Atelier Morel (suspendue) disent encore « déposer et faire valider vos déclarations de TVA » et « Payer votre abonnement… ».
3. **SAS Mobile Express** : la seule page « Factures de PILIQI » (N24.2) montre un reste dû de 270 € alors que `N24.1-abonnement-actif` n'en montre aucun.
4. **N24.10 « Prendre plus de factures »** daté 03/12 (4 sur 20) alors que la page source `nombre-de-factures-proche` est datée 24/11 (16 sur 20).
5. **Compte du même administrateur** (N24.1-vue-de-l-administrateur) : libellés « Administrateur de tous les établissements » et « Administrateur · SAS Mobile Express » ; le moteur les prend pour deux comptes (les gestes de menu sont donc « hors » vers 15:F15.7-089-administrateur).
6. **E-mails** : 294 € dans les e-mails, 270 € dans la fenêtre « Régler maintenant » (après l'avoir du 22/11).
7. (Vérifié, pas une contradiction : « de 180 à 130 » dans `N24.1-abonnement-baisse-a-venir` compte les factures en plus du forfait de 20, soit 200 → 150 au total, comme la fenêtre N24.10.)
8. Le texte de la note de E24.1 dit que « Ajouter un moyen de paiement » ouvre la fenêtre N24.3, mais cette fenêtre est celle de SAS Mobile Express, pas celle de la Brasserie du Quai.
9. Aperçus PDF des conditions générales (E24.9) : dessinés nulle part.

## 8. Vérificateur

`python3 -I verifier.py 24` → **RÉSULTAT : OK**, 3 058 éléments contrôlés, 0 « à décider », 115/115 pages atteignables depuis `index.html`. Atteignables depuis « Commencer » par les seuls liens : 4/114 (les liens vers un autre compte ou une autre partie sont grisés, c'est la politique).

## 9. Ce qui m'a ralenti dans le moteur et la politique

- `verifier.py` ne vérifie « même compte » que pour les entrées de menu/en-tête (règle 7), pas pour les liens de contenu : j'ai dû écrire mon propre auto-contrôle.
- L'identité du compte est la chaîne du libellé de compte : la même personne peut y apparaître sous deux libellés (administrateur LF) ; cela produit de faux « autre compte ».
- `au_plus_proche` n'est documenté que pour « Fermer » ; je l'ai aussi utilisé pour « Annuler », pour les refus et pour les pages d'une autre société quand la fenêtre n'existe que pour SH.
- La politique « même compte » produit beaucoup d'« à dessiner » pour la même fenêtre d'une autre société (« Régler maintenant », « Changer le moyen de paiement », « Résilier », « Factures de PILIQI » pour JM, CAB, DEL, SR, MAS, EG, CF) : 197 gestes mais 51 écrans.
- `a-decider.md` ne propose pas de cibles « hors » selon le compte ; `chercher` sur `_global.json` ne cherche que dans les titres. Les gestes des cartes du tableau de bord se répètent une dizaine de fois par page.
- Le moteur n'a pas été modifié ; je n'ai pas rencontré de bogue bloquant.

## 10. Fichiers (tous dans `parties/24/`)

`decisions.json`, `inventaire.json`, `a-decider.md`, `sortie/` (115 pages dont `index.html`), `ecrans-a-dessiner.json`, `liens-entre-parties.json`, `controle/*.png`, `outils/` (générateur, scripts d'aide, `parcours.js`).

## W16 (20/12/2026)

Liens des pages nouvelles et des pages à part posés par `outils/w16.py` (entrées marquées `"lot": "W16"`) ; détail dans `../../../RAPPORT-W16.md`.
