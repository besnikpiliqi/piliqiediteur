# Rapport · maquette cliquable · partie 23 (essai « moyen »)

**Début** 2026-12-20 01:25:58 UTC · **fin** 01:36 UTC environ · **durée** ≈ 10 minutes (lecture des LISEZMOI, écriture de la table de règles, génération, vérification).

## Chiffres
- 89 pages courantes (45 « pages à part » de `images-module-1d` remplacent l'original, 44 originales), 28 écrans (codes), dont 10 pages retirées au lot W7 (voir plus bas).
- 2 753 boutons/liens au total ; 2 375 hors pages retirées :
  - liés : **303** (249 automatiques : menu, Fermer/Annuler/X, liens déjà présents, onglets, Accepter/Refuser, Payer… ; **54 par jugement** : ex. « Lien de paiement » → fenêtre « Nouveau lien », « Envoyer » → fiche avec lien, « Voir » de l'« À faire », « Couper », « Valider » du cabinet) ;
  - grisés « Hors de l'essai » : 1 561 (en-tête, menu, pied de page légal) ;
  - contour en tirets « Écran à dessiner » : **364**, dont **44 de la partie 23** (19 écrans distincts, ci-dessous) et 320 qui relèvent d'autres parties (Encaisser, Télécharger le PDF, Avoir, lignes de banque, tickets…) ;
  - gestes d'affichage laissés tels quels (filtres, tris, pagination, « Afficher », « Copier le lien ») : 147 ;
  - 378 boutons des 10 pages retirées : non touchés.
- Pages retirées (W7 : « ne se suivent plus ») : copiées avec une étiquette « page retirée », listées à part dans l'index, aucun lien n'y mène.

## Écrans de la partie 23 manquants (bouton → écran à dessiner)
1. E23.1 « Retirer le lien » → fenêtre de confirmation du retrait.
2. E23.1 (devis signé hors établissement) « Fermer » → fiche de cette facture, fenêtre fermée.
3. E23.1 (compte non connecté) « Fermer » → fiche d'une facture sans lien, fenêtre fermée.
4. E23.2 relance « Fermer » → réglages « Relances » sans fenêtre.
5. E23.3 envoyer « Annuler » → fiche d'une facture sans lien.
6. E23.3 relancer « Annuler » → fiche de la facture, fenêtre fermée.
7. E23.7 / N23.10 « Affecter » (VERS-9K4D-1130) → même fenêtre pour ce versement.
8. N23.10 « Affecter » (VERS-4K9D-1206, compte de la société) → fenêtre dédiée.
9. E23.8 « Annuler/Fermer » → fiche d'un avoir, fenêtre « Rembourser » fermée.
10. E23.8 « Noter le remboursement » (2 pages) → fiche d'avoir avec remboursement noté.
11. E23.9 « Voir » (trop-perçu FAC-MTR-2027-000388) → fiche de cette facture.
12. E23.9 société « Voir » → notification de Stripe gardée (Créteil).
13. N23.8/N23.11/N23.12 onglet « Notifications » → notifications du compte de la société.
14. N23.12 « Couper le compte » → fenêtre de coupure d'un compte d'établissement.
15. N23.13 « Contre-passer » (confirmation) → fiche après contre-passation.
16. N23.3 « En savoir plus sur ces traceurs » → explication.
17. N23.5/N23.8 « Ouvrir » Vincennes (en erreur) → page du compte.
18. N23.5/N23.8 « Ouvrir » Créteil (coupé) → page du compte.
19. N23.8 « Connecter un autre compte » → fenêtre de connexion d'un établissement.

États sans bouton d'entrée (atteints seulement depuis l'index) : refus E23.1 (3), E23.7 « frais en attente » / « frais vers la charge », N23.4 retour en attente/refusé, pages publiques (expirée, introuvable, payée…), états N23.1 sauf branché, e-mails, pages cabinet R23.1 depuis un autre écran.
Manque aussi : la double authentification avant **couper** le compte de la société (celle dessinée précède la connexion) ; « Couper » mène donc directement à « non connecté ».

## Contradictions relevées
- N23.6 (5 fenêtres, établissement : « Brancher / Couper le compte », onglets) contredit N23.1/W7 (l'établissement ne lit que l'état ; connexion dans « Intégrations ») : pages marquées retirées, non suivies.
- N23.8/N23.11 gardent les onglets « Notifications / Versements » alors que W7 les retire côté établissement : « Notifications » n'a pas d'écran.
- E23.2 « Envoi » affiche 295,10 € alors que la page client N23.3 affiche 177,06 € (restant dû après paiements) : à confirmer.
- Vocabulaire « branché/débranché » encore dans les noms de fichiers et titres (« connecté » dans les textes W7).
- Les menus de la société n'ont pas tous « Banque » : N23.5/N23.8 n'ont pas cette entrée.

## Vérification
`python3 -I verifier.py` : résultat dans `verifier.txt` copié ci-dessous.

    pages HTML : 90
    href lus   : 672
    href cassés: 0
    pages non atteignables depuis index.html : 0
    RÉSULTAT : OK

Playwright (chromium, 390 et 1280 px, facteur 1) sur N23.1-compte-branche, E23.1-fiche-facture-paiement-en-attente, N23.3-page-publique-a-payer : pas de défilement horizontal (scrollWidth = largeur), aucune erreur JS, rendu identique à l'original, la bande de notes repliée en haut ; clics réels testés : Refuser, Payer ×2 (→ retour réussi), Nouveau lien. Ajout visible unique : une petite étiquette « ↩ Index de l'essai » en bas à droite.

## Estimation pour tout le reste
Ici : ~10 min pour 89 pages, 28 écrans, ~300 liens, soit ~35 s par page. Pour ~3 900 pages : ≈ 35-40 h de calcul d'agent en série avec la même méthode (≈ 4-6 h avec 8-10 agents en parallèle sur les 36 dossiers), car la partie 23 était déjà bien décrite. Le coût dominant est le jugement (≈ 54 décisions ici, ≈ 12 % des liens) : pour ~10 900 paires écran+bouton hors menus, compter ≈ 1 300 jugements et ≈ 400-500 boutons « Écran à dessiner » de la partie même, plus beaucoup de renvois vers d'autres parties. Le moteur (balayage, grisage du menu, notes repliées, index, vérificateur) se réutilise tel quel ; seule la table de règles par partie est à écrire (≈ 1 h par partie moyenne).
