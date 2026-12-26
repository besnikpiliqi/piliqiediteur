# Écart entre le relevé W29 refait et l'ancien

- Ancien relevé : `W29-proprietaire-vend/releve-maquette.tsv`, écrit le 22/12/2026 à 11:22 sur l'arbre de travail de la maquette, avant le commit du lot W26 (9e5a6807, 24/12/2026 à 01:52).
- Relevé refait : `ecrans-vagues/w29-releve/releve-maquette.tsv`, mêmes outils copiés tels quels dans `ecrans-vagues/w29-outils/` (extraire, menus, classer, ecrire, rapport), lancés sur l'arbre du commit 9e5a6807 (`git archive`, `ecrans-vagues/arbre-9e5a6807/`) ; les 24 fichiers non commités (essai-factures-recues, etudes/controles) n'y sont pas.

## Même logique, nouvel arbre

- Lignes : ancien 308, refait 308.
- Pages entrées : 0.
- Pages sorties : 0.
- Pages dont la nature ou le changement diffère : 0.

Le relevé refait est identique à l'ancien, ligne pour ligne (et `releve-maquette.md` aussi) : l'arbre lu le 22/12 portait déjà les pages de W26 qui comptent pour W29.

## Changement recalé sur les règles actuelles (84734c3d)

70 lignes diffèrent de l'ancien relevé : 33 par leur changement (lignes recalées sur les règles actuelles) et 37 par leur seul statut, le changement restant le même (exclu : copie depart-*, jamais touchée 19, à faire avec W28 (cabinet) 6, à retirer 12). Détail : `releve-recale.md`.

- `images-module-04/N4.13-transmission-propriete-societe-administrateur-fo.html` : à faire
- `images-module-06/F6.10-fiche-ticket-sans-bouton-avoir.html` : à faire
- `images-module-06/N6.10-avoirs-etablissement-montreuil-vu-s-haddad-propr.html` : à faire
- `images-module-06/N6.10-caisses-etablissement-montreuil-vu-s-haddad-prop.html` : à faire
- `images-module-06/index.html` : à faire
- `images-module-08/depart-E8.8-creer-un-etablissement.html` : exclu : copie depart-*, jamais touchée
- `images-module-1/A-creation-etape-3.html` : à retirer
- `images-module-1/B-cocher-je-vends.html` : à retirer
- `images-module-1/C1-refus-caisse-ouverte.html` : à retirer
- `images-module-1/C2-refus-mot-de-passe.html` : à retirer
- `images-module-11/depart-E11.1-tableau-de-bord-du-proprietaire.html` : exclu : copie depart-*, jamais touchée
- `images-module-12/depart-E12.4-livre-de-police-de-nantes.html` : exclu : copie depart-*, jamais touchée
- `images-module-12/depart-E12.4-nouveau-depot-nantes.html` : exclu : copie depart-*, jamais touchée
- `images-module-12/depart-E12.6-creer-un-etablissement.html` : exclu : copie depart-*, jamais touchée
- `images-module-12/depart-E12.6-tableau-de-bord-de-nantes.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T1-transmission-proposition.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T2-transmission-refus.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T5-transmission-adresse-changee.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T5-transmission-adresse-prise.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T5-transmission-mot-de-passe.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T6-transmission-mot-de-passe-identifiant.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/depart-images-module-2-T7-transmission-caisse-ouverte.html` : exclu : copie depart-*, jamais touchée
- `images-module-1c/images-module-2-T1-transmission-proposition.html` : à faire
- `images-module-1c/images-module-2-T2-transmission-refus.html` : à faire
- `images-module-1c/images-module-2-T5-transmission-adresse-changee.html` : à faire
- `images-module-1c/images-module-2-T5-transmission-adresse-prise.html` : à faire
- `images-module-1c/images-module-2-T5-transmission-mot-de-passe.html` : à faire
- `images-module-1c/images-module-2-T6-transmission-mot-de-passe-identifiant.html` : à faire
- `images-module-1c/images-module-2-T7-transmission-caisse-ouverte.html` : à faire
- `images-module-1d/REF-13-menu-proprietaire-panneau-du-cabinet.html` : à faire avec W28 (cabinet)
- `images-module-1d/depart-images-module-12-E12.6-a-faire-depots.html` : exclu : copie depart-*, jamais touchée
- `images-module-1d/depart-images-remises-p1-p2-B-autorisations-vendeur-occasion.html` : exclu : copie depart-*, jamais touchée
- `images-module-1d/images-module-04-E4.3-fiche-client-reprendre-l-identite.html` : à faire avec W28 (cabinet)
- `images-module-1d/images-module-1-A-creation-etape-3.html` : à retirer
- `images-module-1d/images-module-2-T1-transmission-proposition.html` : à faire
- `images-module-1d/images-module-2-T2-transmission-refus.html` : à faire
- `images-module-1d/images-module-2-T5-transmission-adresse-changee.html` : à faire
- `images-module-1d/images-module-2-T5-transmission-adresse-prise.html` : à faire
- `images-module-1d/images-module-2-T5-transmission-mot-de-passe.html` : à faire
- `images-module-1d/images-module-2-T6-transmission-mot-de-passe-identifiant.html` : à faire
- `images-module-1d/images-module-2-T7-transmission-caisse-ouverte.html` : à faire
- `images-module-1d/images-module-23-N23.1-compte-societe-suspendue.html` : à faire
- `images-module-1d/images-module-2c-PR6-postes-reconnus-etablissement-cabinet.html` : à faire avec W28 (cabinet)
- `images-module-1d/images-remises-p1-p2-A-creation-etape-3.html` : à retirer
- `images-module-1d/images-remises-p1-p2-B-cocher-je-vends.html` : à retirer
- `images-module-1d/images-remises-p1-p2-C1-refus-caisse-ouverte.html` : à retirer
- `images-module-1d/images-remises-p1-p2-C2-refus-mot-de-passe.html` : à retirer
- `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-cede.html` : à faire
- `images-module-1d/images-remises-p1-p2-PR5-lecture-seule-suspendu.html` : à faire
- `images-module-1d/images-remises-p1-p2-PR6-postes-reconnus-etablissement-cabinet.html` : à faire avec W28 (cabinet)
- `images-module-2/L2-lien-vente-mot-de-passe.html` : à retirer
- `images-module-2/L2-lien-vente.html` : à retirer
- `images-module-2/T1-transmission-proposition.html` : à faire
- `images-module-2/T2-transmission-refus.html` : à faire
- `images-module-2/T5-transmission-adresse-changee.html` : à faire
- `images-module-2/T5-transmission-adresse-prise.html` : à faire
- `images-module-2/T5-transmission-mot-de-passe.html` : à faire
- `images-module-2/T6-transmission-mot-de-passe-identifiant.html` : à faire
- `images-module-2/T7-transmission-caisse-ouverte.html` : à faire
- `images-module-22/N22.2-api-et-webhooks-etablissement-webhooks.html` : hors vague (API refusée)
- `images-module-22/N22.3-creer-un-jeton-proprietaire-sans-vente.html` : à retirer
- `images-module-23/N23.1-compte-societe-suspendue.html` : à faire
- `images-module-23/depart-E23.9-a-faire-etablissement-proprietaire.html` : exclu : copie depart-*, jamais touchée
- `images-module-24/depart-E24.5-creation-derniere-etape-apres-la-validation.html` : exclu : copie depart-*, jamais touchée
- `images-module-24/depart-E24.5-creation-derniere-etape-avant-la-validation.html` : exclu : copie depart-*, jamais touchée
- `images-module-26/N26.1-panneau-etablissement-cabinet-ou-il-facture-ses.html` : à faire avec W28 (cabinet)
- `images-module-26/depart-F26.20-menu-du-compte-panneau-proprietaire.html` : exclu : copie depart-*, jamais touchée
- `images-module-2c/PR5-lecture-seule-cede.html` : à faire
- `images-module-2c/PR5-lecture-seule-suspendu.html` : à faire
- `images-module-2c/PR6-postes-reconnus-etablissement-cabinet.html` : à faire avec W28 (cabinet)

## Pages du relevé changées par W26

3 pages du relevé sont dans le diff de W26 (5de4a098 → 9e5a6807) ; texte visible changé : 1 ; marques de W29 (« Je vends moi-même ici », « Votre vente », « Caisse », « Fermer ma caisse », « Nouveau paiement », « Nouvelle facture », « sauf celui de vendre », « se décoche », « Retiré · « Caisse » ») dont le compte change : 0. Détail : `ecart-avec-l-ancien.tsv`.

Aucune page du relevé n'a vu ses marques de W29 changer avec W26.
