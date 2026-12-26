# Documents des modules à mettre à jour avec les retraits de la vague A

Pour le coordinateur, quand il retire les seize pages de la vague A (lots W29b, W29c, W29d et W29i, champ `pages_a_retirer`), après le dessin des lots : questions.md Q27. Ces neuf documents décrivent les pages de leur module ; ils ne gardent ni page retirée ni la case « Je vends moi-même ici ». Les comptes rendus de lots passés (`images-module-1d/LISEZMOI-*.md`, `images-module-1c/LISEZMOI.md`) et `donnees-fixes-des-images.md` (vague C, lot W28a) ne sont pas dans cette liste.

Chemins relatifs à `maquette-et-cahier/en-cours/`. Chaque texte « Remplacer » est dans son document une seule fois, à la lettre (apostrophes droites ou courbes comprises) ; un remplaçant vide veut dire : ôter ce texte, saut de ligne compris quand le bloc en finit un. Les changements d’un document se font dans l’ordre donné.

Outil : `vague-a-outils/documents_a_jour.py` porte exactement ces changements. `--essai` les applique sur des copies et passe la porte avec les seize pages lues comme absentes (section D à 0 : bilan dans `vague-a-outils/essai-docs/bilan.txt`) ; `--appliquer` les fait dans la maquette, une fois les seize pages retirées, après avoir gardé chaque document dans `scratchpad/retires/vague-a/documents-avant/`. Après : `cd etude-w20 && flock verif/porte.lock python3 -I verif/porte-lot-w29.py`, section D à 0.

## `images-module-2/TEXTES.md`

1. Comptes : 1 texte du catalogue et 12 textes proposés s’ôtent (lignes ci-dessous).

Remplacer :

```text
495 textes distincts : 9 du catalogue (`maquette/demo/messages-fr.json`), 92 repris à l’identique du PILIQI existant (classe indiquée, vérifié dans `app/`, `resources/` et `lang/`), 13 adaptés du PILIQI existant, 381 proposés.
```

par :

```text
482 textes distincts : 8 du catalogue (`maquette/demo/messages-fr.json`), 92 repris à l’identique du PILIQI existant (classe indiquée, vérifié dans `app/`, `resources/` et `lang/`), 13 adaptés du PILIQI existant, 369 proposés.
```

2. Texte de la case, sur les seules pages retirées L2.

Remplacer :

```text
| `cat:confirmation.etablissement.proprietaire_vend.coche` | Je vends moi-même ici | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
```

par rien (texte ôté).

3. Page retirée L2-lien-vente-mot-de-passe ôtée de la liste.

Remplacer :

```text
| `cat:refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | `L2-lien-vente-mot-de-passe`, `P4-profil-mot-de-passe`, `T5-transmission-mot-de-passe` |
```

par :

```text
| `cat:refus.mot_de_passe.incorrect` | Le mot de passe est incorrect. | `P4-profil-mot-de-passe`, `T5-transmission-mot-de-passe` |
```

4. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |
```

par rien (texte ôté).

5. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |
```

par rien (texte ôté).

6. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |
```

par rien (texte ôté).

7. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |
```

par rien (texte ôté).

8. Les deux pages retirées L2 ôtées de la liste ; les 9 autres écrans ne changent pas (4 nommés et 9 autres : 13 écrans).

Remplacer :

```text
| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 9 autres |
```

par :

```text
| `prop` | Votre mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente`, `P3-profil-changer-adresse`, `P3-profil-adresse-lien-envoye` et 9 autres |
```

9. Texte de la case, sur la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |
```

par rien (texte ôté).

10. Étape « Votre vente » ôtée de la frise et bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9).

Remplacer :

```text
| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
```

par rien (texte ôté).

11. Texte des seules pages retirées L2.

Remplacer :

```text
| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
```

par rien (texte ôté).

12. Bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9).

Remplacer :

```text
| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
```

par rien (texte ôté).

13. Texte de T1, T2, T5, T6 et T7 (W29f-C5 à C18).

Remplacer :

```text
dans chacun de ses établissements, sauf celui de vendre, et votre adresse
```

par :

```text
dans chacun de ses établissements, vente comprise, et votre adresse
```

14. Phrase ôtée de T1, T2, T5, T6 et T7 (W29f).

Remplacer :

```text
| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant`, `T7-transmission-caisse-ouverte`, `T5-transmission-adresse-changee` et 1 autres |
```

par rien (texte ôté).

15. Entrée « À faire » ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |
```

par rien (texte ôté).

16. Entrée « À faire » ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |
```

par rien (texte ôté).

17. Lien de l’entrée ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Voir les établissements | `T3-transmission-acceptee` |
```

par rien (texte ôté).

18. Texte de T7 (W29f-C18).

Remplacer :

```text
une caisse personnelle de S. Haddad est encore ouverte. Elle passera
```

par :

```text
une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte. Elle passera
```

## `images-module-2/LISEZMOI.md`

1. Deux pages retirées (L2).

Remplacer :

```text
**Acceptées le 09/12/2026** : les 97 écrans et leurs textes
```

par :

```text
**Acceptées le 09/12/2026** : les 95 écrans et leurs textes
```

2. Deux pages retirées (L2).

Remplacer :

```text
97 écrans nouveaux (S139 de `CONTRADICTIONS.md`)
```

par :

```text
95 écrans nouveaux (S139 de `CONTRADICTIONS.md`)
```

3. Huit images de moins (quatre par page retirée).

Remplacer :

```text
- `index.html` montre les 388 images, groupées comme ci-dessous.
```

par :

```text
- `index.html` montre les 380 images, groupées comme ci-dessous.
```

4. Mêmes comptes que TEXTES.md.

Remplacer :

```text
- Textes : 9 du catalogue `maquette/demo/messages-fr.json`, 92 repris mot pour mot du PILIQI existant (retrouvés dans son code), 13 adaptés de l'existant, 381 proposés.
```

par :

```text
- Textes : 8 du catalogue `maquette/demo/messages-fr.json`, 92 repris mot pour mot du PILIQI existant (retrouvés dans son code), 13 adaptés de l'existant, 369 proposés.
```

5. Étape « Votre vente » ôtée (W29b).

Remplacer :

```text
Le message « vérifiez vos e-mails », puis les trois dernières étapes que le lien ouvre (établissements, « Je vends moi-même ici », confirmation) et le lien expiré ou déjà servi.
```

par :

```text
Le message « vérifiez vos e-mails », puis les deux dernières étapes que le lien ouvre (établissements, confirmation) et le lien expiré ou déjà servi.
```

6. Page retirée.

Remplacer :

```text
| `L2-lien-vente` · Le lien · étape 5, « Je vends moi-même ici » | public | Pour chaque établissement choisi, la case « Je vends moi-même ici » (cochée au siège, décochée à la Cave), ce qu’elle ouvre et le mot de passe redemandé. |
```

par rien (texte ôté).

7. Page retirée.

Remplacer :

```text
| `L2-lien-vente-mot-de-passe` · Le lien · étape 5, mot de passe incorrect | public | Le refus du catalogue sous le champ du mot de passe redemandé. |
```

par rien (texte ôté).

8. La confirmation devient l’étape 5 (W29b-C7, C10).

Remplacer :

```text
| `L3-lien-case-non-cochee` · Le lien · étape 6, la case
```

par :

```text
| `L3-lien-case-non-cochee` · Le lien · étape 5, la case
```

9. La confirmation devient l’étape 5 (W29b-C8, C10).

Remplacer :

```text
| `L3-lien-confirmation` · Le lien · étape 6, la confirmation
```

par :

```text
| `L3-lien-confirmation` · Le lien · étape 5, la confirmation
```

10. La confirmation devient l’étape 5 (W29b-C9, C10).

Remplacer :

```text
| `L3-lien-trop-de-courriers` · Le lien · étape 6, trop de courriers
```

par :

```text
| `L3-lien-trop-de-courriers` · Le lien · étape 5, trop de courriers
```

11. Légende de T3, comme l’index (W29b-C10, W29f-C9).

Remplacer :

```text
l’espace du nouveau propriétaire et ce qu’il lui reste à faire : cocher « Je vends moi-même ici » là où il vend. |
```

par :

```text
l’espace du nouveau propriétaire et ce qu’il lui reste à faire : signer les attestations à la main. |
```

12. Étape « Votre vente » et son mot de passe ôtés (W29b).

Remplacer :

```text
le code et les activités de chacun, « Je vends moi-même ici », le mot de passe redemandé, la case « définitif » du type,
```

par :

```text
le code et les activités de chacun, la case « définitif » du type,
```

13. Frise de cinq étapes (W29a, W29b).

Remplacer :

```text
L1 à L4 : une page à six étapes en deux temps
```

par :

```text
L1 à L4 : une page à cinq étapes en deux temps
```

14. Frise de cinq étapes dans le tableau des composants (W29a).

Remplacer :

```text
| 2. Parcours d’inscription | `.parcours`, `.parcours-court` | Six étapes en deux temps ; une barre simple à 390 px. |
```

par :

```text
| 2. Parcours d’inscription | `.parcours`, `.parcours-court` | Cinq étapes en deux temps ; une barre simple à 390 px. |
```

15. Mêmes comptes que TEXTES.md.

Remplacer :

```text
Les 13 textes adaptés de l’existant et les 381 textes proposés, avec leurs écrans. Les 9 du catalogue et les 92 repris mot pour mot sont dans `TEXTES.md`.
```

par :

```text
Les 13 textes adaptés de l’existant et les 369 textes proposés, avec leurs écrans. Les 8 du catalogue et les 92 repris mot pour mot sont dans `TEXTES.md`.
```

16. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Autorisations de vente et caisse personnelle dans cet établissement | `L2-lien-vente` |
```

par rien (texte ôté).

17. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Cochée, elle vous donne dans cet établissement les autorisations de vente : créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d’avoir, vendre sans stock. | `L2-lien-vente` |
```

par rien (texte ôté).

18. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Vos ventes sont à votre nom, comme celles de tout vendeur, et vous avez une caisse personnelle. | `L2-lien-vente` |
```

par rien (texte ôté).

19. Texte de la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Vous la décochez quand votre caisse y est fermée. Aucune vente réelle n’est possible avant la validation de la société. | `L2-lien-vente` |
```

par rien (texte ôté).

20. Les deux pages retirées L2 ôtées de la liste ; les 11 autres écrans ne changent pas (2 nommés et 11 autres : 13 écrans).

Remplacer :

```text
| `prop` | Votre mot de passe | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 11 autres |
```

par :

```text
| `prop` | Votre mot de passe | `P1-profil-proprietaire`, `P2-profil-adresse-en-attente` et 11 autres |
```

21. Texte de la case, sur la seule page retirée L2-lien-vente.

Remplacer :

```text
| `prop` | Redemandé pour cocher « Je vends moi-même ici ». | `L2-lien-vente` |
```

par rien (texte ôté).

22. Étape et bloc « Votre vente » ôtés (W29b).

Remplacer :

```text
| `prop` | Votre vente | `L2-lien-vente`, `L2-lien-vente-mot-de-passe`, `L3-lien-confirmation`, `L3-lien-case-non-cochee` et 1 autres |
```

par rien (texte ôté).

23. Texte des seules pages retirées L2.

Remplacer :

```text
| `prop` | Vendez-vous vous-même dans vos établissements ? Vous pourrez le changer plus tard, un établissement après l’autre. | `L2-lien-vente`, `L2-lien-vente-mot-de-passe` |
```

par rien (texte ôté).

24. Bloc « Votre vente » ôté du récapitulatif (W29b-C7 à C9).

Remplacer :

```text
| `prop` | « Je vends moi-même ici » cochée ; décochée à la Cave du Quai | `L3-lien-confirmation`, `L3-lien-case-non-cochee`, `L3-lien-trop-de-courriers` |
```

par rien (texte ôté).

25. Texte de T1, T2, T5, T6 et T7 (W29f).

Remplacer :

```text
dans chacun de ses établissements, sauf celui de vendre, et votre adresse
```

par :

```text
dans chacun de ses établissements, vente comprise, et votre adresse
```

26. Phrase ôtée (W29f).

Remplacer :

```text
| `prop` | Chaque « Je vends moi-même ici » se décoche : vous la cochez vous-même là où vous vendez. | `T1-transmission-proposition`, `T2-transmission-refus`, `T5-transmission-mot-de-passe`, `T6-transmission-mot-de-passe-identifiant` et 3 autres |
```

par rien (texte ôté).

27. Entrée « À faire » ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Cochez « Je vends moi-même ici » | `T3-transmission-acceptee` |
```

par rien (texte ôté).

28. Entrée « À faire » ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Dans chaque établissement où vous vendez : elle se décoche à chaque transmission. | `T3-transmission-acceptee` |
```

par rien (texte ôté).

29. Lien de l’entrée ôtée de T3 (W29f-C9).

Remplacer :

```text
| `prop` | Voir les établissements | `T3-transmission-acceptee` |
```

par rien (texte ôté).

30. Texte de T7 (W29f-C18).

Remplacer :

```text
une caisse personnelle de S. Haddad est encore ouverte. Elle passera
```

par :

```text
une caisse personnelle de S. Haddad, avec des ventes du jour, est encore ouverte. Elle passera
```

31. La confirmation devient l’étape 5.

Remplacer :

```text
Le récapitulatif de l’étape 6 (L3-lien-confirmation)
```

par :

```text
Le récapitulatif de l’étape 5 (L3-lien-confirmation)
```

32. Deux pages retirées.

Remplacer :

```text
- Les 97 pages et leurs 388 PNG ont été regardés
```

par :

```text
- Les 95 pages et leurs 380 PNG ont été regardés
```

33. Deux pages et huit images de moins.

Remplacer :

```text
- `index.html` : 97 liens de pages, 388 images,
```

par :

```text
- `index.html` : 95 liens de pages, 380 images,
```

## `images-module-1/LISEZMOI.md`

1. Quatre pages retirées (A-creation-etape-3, B-cocher-je-vends, C1, C2).

Remplacer :

```text
Vingt écrans nouveaux dans le style accepté le 08/12/2026 (`ecrans.md`) :
```

par :

```text
Seize écrans nouveaux dans le style accepté le 08/12/2026 (`ecrans.md`) :
```

2. Quatre pages retirées ; le récapitulatif devient l’étape 3 (W29c-C10).

Remplacer :

```text
- les quatorze du temps 2 : fiche d'un établissement, autorisations, « Je vends moi-même ici », étapes 3 et 4 de la création, Guyane, bulle du territoire, et cinq refus ;
```

par :

```text
- les dix du temps 2 : fiche d'un établissement, autorisations, récapitulatif de la création (étape 3), Guyane, bulle du territoire, et trois refus ;
```

3. Seize images de moins.

Remplacer :

```text
- `index.html` montre les 80 images.
```

par :

```text
- `index.html` montre les 64 images.
```

4. W29d (comptes-et-equipe.md l. 33).

Remplacer :

```text
  - « Caisse » n'est au menu de Lyon que là où le propriétaire y vend (C1) ;
```

par :

```text
  - « Caisse » est en tête de « Ventes » au menu du propriétaire, dans le panneau de chaque établissement ;
```

5. C1 retirée.

Remplacer :

```text
sauf les textes proposés, signalés (C1 et C3, puis les deux fenêtres du temps 3).
```

par :

```text
sauf les textes proposés, signalés (C3, puis les deux fenêtres du temps 3).
```

6. W29d-C4.

Remplacer :

```text
Le propriétaire ne vend pas à Lyon : l'interrupteur est éteint et « Caisse » n'est pas au menu.
```

par :

```text
La carte du propriétaire garde son nom, « Propriétaire » et « Tous les droits » ; « Caisse » est en tête de « Ventes » au menu.
```

7. Page retirée (W29c).

Remplacer :

```text
- `A-creation-etape-3` « Votre vente » :
  - le propriétaire coche pour lui-même « Je vends moi-même ici » dans Cave Ferrand ;
  - ce que la case ouvre est montré en pastilles : tickets et factures, encaissements, bons d'avoir, vente sans stock, caisse personnelle ;
  - le mot de passe est redemandé ;
  - la phrase « Le propriétaire seul la coche, pour lui-même » ; le détail est dans la bulle.
```

par rien (texte ôté).

8. W29c-C10.

Remplacer :

```text
- `A-creation-etape-4` « Récapitulatif » :
  - quatre cartes : Établissement, Activités, Votre vente, Numéros, chacune avec « Modifier » ;
```

par :

```text
- `A-creation-etape-4` « Récapitulatif », étape 3 sur 3 :
  - trois cartes : Établissement, Activités, Numéros, chacune avec « Modifier » ;
```

9. W29c-C10 (societe-et-etablissements.md l. 45 ; questions.md Q22).

Remplacer :

```text
  - le bouton « Créer l'établissement ».
- `A-creation-guyane`
```

par :

```text
  - le champ « Votre mot de passe * », avec l'aide « Redonnez votre mot de passe pour créer l'établissement. », juste avant le bouton « Créer l'établissement ».
- `A-creation-guyane`
```

10. Carte « Votre vente » ôtée de la fiche (W29c-C15).

Remplacer :

```text
- « Votre vente » : l'état de « Je vends moi-même ici » en lecture, avec un lien vers « Équipe » (voir les questions).
```

par rien (texte ôté).

11. Page retirée (W29d).

Remplacer :

```text
### « Je vends moi-même ici » : `B-cocher-je-vends`

Une fenêtre au-dessus de l'équipe : ce que la case ouvre, en pastilles ; « Votre mot de passe » ; « Annuler » et « Cocher ».
```

par rien (texte ôté).

12. Page retirée (W29d).

Remplacer :

```text
| `C1-refus-caisse-ouverte` | Supposée : le propriétaire vend à Lyon et sa caisse personnelle est ouverte depuis 08:30 ; il décoche. | Proposé, absent du catalogue : « Votre caisse personnelle est encore ouverte dans cet établissement : fermez-la avant de décocher « Je vends moi-même ici ». » |
```

par rien (texte ôté).

13. Page retirée (W29d).

Remplacer :

```text
| `C2-refus-mot-de-passe` | Mauvais mot de passe dans la fenêtre. | `refus.mot_de_passe.incorrect` : « Le mot de passe est incorrect. » Le champ est bordé de rouge. |
```

par rien (texte ôté).

14. Carte « Votre vente » ôtée (W29d-C15, légende du refus).

Remplacer :

```text
Il n'a ni « Établissement principal » ni « Votre vente ».
```

par :

```text
Il n'a pas « Établissement principal ».
```

15. C1 (carte du propriétaire) et C2 (sous le champ) retirées.

Remplacer :

```text
Chaque refus s'affiche en alerte à l'endroit du geste : dans la carte du propriétaire, sous le champ, ou en tête des activités.
```

par :

```text
Chaque refus s'affiche en alerte à l'endroit du geste.
```

16. La case n’existe plus.

Remplacer :

```text
`recapitulatif` | ce qu'ouvre « Je vends moi-même ici » ; récapitulatif de la création |
```

par :

```text
`recapitulatif` | pastilles (`avantages`) ; récapitulatif de la création |
```

17. C1 retirée.

Remplacer :

```text
  - C1 suppose que le propriétaire vend à Lyon et que sa caisse est ouverte, ce que `m01.js` n'a pas.
```

par rien (texte ôté).

18. Carte « Votre vente » ôtée de la fiche.

Remplacer :

```text
- « Votre vente » sur la fiche est en lecture, avec un lien vers « Équipe » : les règles ne nomment que la création et l'équipe comme endroits où la cocher.
```

par rien (texte ôté).

19. C1 retirée.

Remplacer :

```text
7. Le catalogue `messages-fr.json` n'a de message ni pour décocher « Je vends moi-même ici » caisse ouverte (C1), ni pour le déclencheur `etablissements_activite_gardee_par_ses_documents` (C3). Les deux textes de ces images sont des propositions.
```

par :

```text
7. Le catalogue `messages-fr.json` n'a pas de message pour le déclencheur `etablissements_activite_gardee_par_ses_documents` (C3). Le texte de cette image est une proposition.
```

20. A-creation-etape-3 retirée.

Remplacer :

```text
- Images · 13 pages recapturées sur 13 modifiées (52 images,
```

par :

```text
- Images · 12 pages recapturées sur 12 modifiées (48 images,
```

21. A-creation-etape-3 retirée.

Remplacer :

```text
A-creation-etape-1, A-creation-etape-3, A-creation-etape-4, A-creation-guyane, A-etablissements, A-modification,
```

par :

```text
A-creation-etape-1, A-creation-etape-4, A-creation-guyane, A-etablissements, A-modification,
```

## `images-module-1b/LISEZMOI.md`

1. A-creation-etape-3 des remises retirée (questions.md Q18).

Remplacer :

```text
## F1.4 : les douze pages corrigées à leur place dans `images-remises-p1-p2/`
```

par :

```text
## F1.4 : les onze pages corrigées à leur place dans `images-remises-p1-p2/`
```

2. A-creation-etape-3 retirée.

Remplacer :

```text
`A-creation-etape-1`, `A-creation-etape-3`, `A-creation-etape-4`
```

par :

```text
`A-creation-etape-1`, `A-creation-etape-4`
```

3. A-creation-etape-3 retirée.

Remplacer :

```text
Ces douze pages n’avaient pas de bande
```

par :

```text
Ces onze pages n’avaient pas de bande
```

## `images-module-06/LISEZMOI.md`

1. F6.10 vue par R. Diallo (W29i-C2 ; questions.md Q1 et Q23).

Remplacer :

```text
| Le propriétaire qui n’a pas coché « Je vends moi-même ici » ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. |
```

par :

```text
| R. Diallo, vendeur de Montreuil sans l’autorisation « Avoirs : créer », ne voit pas « Avoir » : le bouton suit l’autorisation de créer un avoir, non le rôle. |
```

2. Le propriétaire vend d’office (comptes-et-equipe.md l. 33).

Remplacer :

```text
- **« Annuler le bordereau » de détaxe**, l’écran 403 du propriétaire qui n’a pas coché « Je vends moi-même ici » et la fiche d’un enregistrement du registre sont déjà existants
```

par :

```text
- **« Annuler le bordereau » de détaxe** et la fiche d’un enregistrement du registre sont déjà existants
```

## `images-module-22/LISEZMOI.md`

1. N22.3-creer-un-jeton-proprietaire-sans-vente retirée (W29i).

Remplacer :

```text
### N22.3 (6 pages)
```

par :

```text
### N22.3 (5 pages)
```

2. Page retirée (W29i).

Remplacer :

```text
- `N22.3-creer-un-jeton-proprietaire-sans-vente`
  - Ajout : fenêtre « Créer un jeton » : nom (100 caractères au plus), portée, durée de 30, 90 (par défaut), 180 ou 365 jours avec la date d’expiration calculée en direct sans appel au serveur (api-et-webhooks.md l. 24).
  - Ajout : phrase « Vous ne vendez pas dans cet établissement : ce jeton ne pourra ni émettre ni noter un paiement. » : le propriétaire ne vend que là où il a coché « Je vends moi-même ici » (api-et-webhooks.md l. 32).
```

par rien (texte ôté).

3. La page ne reste pas dans le dossier : W29i la retire.

Remplacer :

```text
`N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-proprietaire-sans-vente.html`, `N22.3-creer-un-jeton-refus-du-nom.html`
```

par :

```text
`N22.3-creer-un-jeton-premier-jeton.html`, `N22.3-creer-un-jeton-refus-du-nom.html`
```

## `MODULE-1.md`

1. Le nombre d’étapes venait de la case.

Remplacer :

```text
Établissements (liste, fiche, activités, création en quatre étapes, fermer, rouvrir)
```

par :

```text
Établissements (liste, fiche, activités, création en étapes, fermer, rouvrir)
```

2. La case n’existe plus.

Remplacer :

```text
création en quatre étapes (Sirene ou « Saisir un NIC » en diffusion partielle, nom et code, activités, « Je vends moi-même ici »)
```

par :

```text
création en étapes (Sirene ou « Saisir un NIC » en diffusion partielle, nom et code, activités)
```

3. La case n’existe plus.

Remplacer :

```text
suspendre, réactiver, retirer, réintégrer, « Je vends moi-même ici »)
```

par :

```text
suspendre, réactiver, retirer, réintégrer)
```

4. La case n’existe plus.

Remplacer :

```text
le créer, le rouvrir ou le modifier (paramètres, activités, « Je vends moi-même ici ») est refusé
```

par :

```text
le créer, le rouvrir ou le modifier (paramètres, activités) est refusé
```

5. La case n’existe plus.

Remplacer :

```text
contrôle retiré de la modification, des activités et de « Je vends moi-même ici », ou ajouté à la fermeture (I1)
```

par :

```text
contrôle retiré de la modification ou des activités, ou ajouté à la fermeture (I1)
```

## `images-remises-p1-p2/LISEZMOI.md`

1. Quatre écrans de la partie 1 retirés (questions.md Q18).

Remplacer :

```text
- 44 écrans : 20 de la partie 1, 24 de la partie 2.
```

par :

```text
- 40 écrans : 16 de la partie 1, 24 de la partie 2.
```

2. Pages retirées.

Remplacer :

```text
- `B-cocher-je-vends` et `C2-refus-mot-de-passe` sont des écrans nouveaux, leur fenêtre est inchangée ; seul le fond est remis.
```

par rien (texte ôté).

## `images-remises-p1-p2/remise.json`

Fichier de données lu par aucun outil (ni le moteur de la maquette cliquable, ni etude-w20, ni dessin-1d) ; il est écrit par `scratchpad/rm/fin.py` à partir de `scratchpad/rm/remise_data.py` : relancer `fin.py` effacerait ces changements. La forme reste la même : dictionnaire `{dossier, base_maquette, ecrans}`, chaque écran avec les mêmes champs (`partie`, `titre`, `fond_maquette`, `differences`, `comparaison`, `images`, `page`), chaque différence `{difference, decision}` ; écrit par `json.dumps(d, ensure_ascii=False, indent=1)`, sans saut de ligne final. Les images des écrans ôtés partent avec leurs pages.

1. Écran `A-creation-etape-3` : ôter la clé de `ecrans` (page retirée (W29c, W29d ; questions.md Q18)).

2. Écran `B-cocher-je-vends` : ôter la clé de `ecrans` (page retirée (W29c, W29d ; questions.md Q18)).

3. Écran `C1-refus-caisse-ouverte` : ôter la clé de `ecrans` (page retirée (W29c, W29d ; questions.md Q18)).

4. Écran `C2-refus-mot-de-passe` : ôter la clé de `ecrans` (page retirée (W29c, W29d ; questions.md Q18)).

5. Écran `A-creation-etape-1` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

6. Écran `A-creation-etape-1` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

7. Écran `A-creation` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

8. Écran `A-creation` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

9. Écran `A-creation-guyane` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

10. Écran `A-creation-guyane` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

11. Écran `A-creation-bulle` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

12. Écran `A-creation-bulle` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

13. Écran `A-creation-etape-4` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

14. Écran `A-creation-etape-4` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

15. Écran `C4-refus-occasion-sans-revente` : dans la différence dont `difference` vaut

```text
Le parcours en 4 étapes (Répertoire Sirene, Activités, Votre vente, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

mettre (l’étape « Votre vente » n’existe plus) :

```text
Le parcours en étapes (Répertoire Sirene, Activités, Récapitulatif) revient à la page d’un seul formulaire, avec « Créer » et « Annuler ».
```

16. Écran `C4-refus-occasion-sans-revente` : la différence dont `difference` vaut

```text
Carte « Votre vente » : « Je vends moi-même ici » et mot de passe redemandé (dans le liseré « Ajout »)
```

devient (la case n’existe plus (comptes-et-equipe.md l. 33) ; le mot de passe de la création reste, juste avant « Créer » (W29c-C10, C20 à C24)), `difference` :

```text
Champ « Votre mot de passe * » juste avant « Créer », avec l’aide « Redonnez votre mot de passe pour créer l’établissement. »
```

et `decision` :

```text
gardé : societe-et-etablissements.md l. 45 (la création contrôle le mot de passe) ; questions.md Q20 et Q21
```

17. Écran `A-modification` : dans la différence dont `difference` vaut

```text
Le téléphone et la carte « Votre vente » de la fiche disparaissent : aucune règle ne les met sur la fiche.
```

mettre (la carte « Votre vente » n’existe plus) :

```text
Le téléphone de la fiche disparaît : aucune règle ne le met sur la fiche.
```

18. Écran `A-modification-decocher-revente` : dans la différence dont `difference` vaut

```text
Le téléphone et la carte « Votre vente » de la fiche disparaissent : aucune règle ne les met sur la fiche.
```

mettre (la carte « Votre vente » n’existe plus) :

```text
Le téléphone de la fiche disparaît : aucune règle ne le met sur la fiche.
```

19. Écran `A-modification-decocher-occasion` : dans la différence dont `difference` vaut

```text
Le téléphone et la carte « Votre vente » de la fiche disparaissent : aucune règle ne les met sur la fiche.
```

mettre (la carte « Votre vente » n’existe plus) :

```text
Le téléphone de la fiche disparaît : aucune règle ne le met sur la fiche.
```

20. Écran `C3-refus-activite-utilisee` : dans la différence dont `difference` vaut

```text
Le téléphone et la carte « Votre vente » de la fiche disparaissent : aucune règle ne les met sur la fiche.
```

mettre (la carte « Votre vente » n’existe plus) :

```text
Le téléphone de la fiche disparaît : aucune règle ne le met sur la fiche.
```

21. Écran `C5-refus-activites-administrateur` : dans la différence dont `difference` vaut

```text
Le téléphone et la carte « Votre vente » disparaissent : aucune règle.
```

mettre (la carte « Votre vente » n’existe plus) :

```text
Le téléphone disparaît : aucune règle.
```

22. Écran `B-equipe` : ôter la différence dont `difference` vaut (bloc ôté de B-equipe (W29d-C25 ; questions.md Q25)) :

```text
Carte « Votre vente » : interrupteur « Je vends moi-même ici » (dans le liseré « Ajout »)
```

## Contrôle

109 changements. Contrôle fait sur les copies (`--essai`) : la porte, avec les seize pages lues comme absentes, ne trouve rien en section D ; TEXTES.md et le LISEZMOI du module 2 gardent des comptes justes (en-tête égal aux lignes du tableau) ; remise.json reste lisible et de même forme ; aucun document ne contient plus « moi-même ici ».
