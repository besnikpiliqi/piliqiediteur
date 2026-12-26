# Relecture du groupe E : compte rendu

Fichiers relus : comptabilite.md et comptabilite-cloture-banque-et-tresorerie.md (partage), caisse-et-clotures.md, charges-et-tva.md, declaration-de-tva.md, tva-exigible-et-regimes.md, facture-electronique.md, livre-de-police-et-occasion.md, avec leurs journaux. Copies d'avant mes corrections : `relecture/E/avant/`. Script des corrections : `relecture/E/corriger.py`.

## Vérificateur

`python3 -I verifier.py` sur les huit fichiers, après corrections : **0 erreur pour le groupe E**. Restent :
- l'ERREUR hors groupe du premier passage (`api-et-webhooks.md : front matter changé`, groupe B) n'apparaît plus au dernier passage complet (0 erreur en tout) ;
- 1 alerte jugée : `comptabilite.md l. 50 : S042 ne vise pas ce fichier`. S042 n'y fixe que le sens de l'écart (`658`/`758`), le même que dans `declaration-de-tva.md` : c'est juste ;
- les alertes « aucun journal ne le réclame » visent les fichiers des autres groupes.

Tailles (`wc -m`) : comptabilite.md 26 991 ; comptabilite-cloture-banque-et-tresorerie.md 16 963 ; caisse-et-clotures.md 39 691 (je ne l'ai pas touché) ; charges-et-tva.md 36 136 ; declaration-de-tva.md 24 259 ; tva-exigible-et-regimes.md 22 733 ; facture-electronique.md 34 704 ; livre-de-police-et-occasion.md 28 268.

Le partage de comptabilite.md ne perd ni ne double aucune règle :
- les anciennes l. 69 à 88 et 90 à 109 sont passées telles quelles dans le nouveau fichier, sauf la l. 93 (réécrite par S252) ;
- l. 89 (micro-entrepreneur) reste dans comptabilite.md, réécrite par S067 ;
- l. 110 est supprimée par S051, son texte réécrit à la place de l. 12 ;
- l. 111 passe dans le nouveau fichier, réécrite par S070.

La ligne du tableau de `CLAUDE.md` pour le nouveau fichier est déjà dans `nouveau/CLAUDE.md` (l. 67).

## Fautes corrigées (journal mis à jour)

1. **comptabilite.md, « indemnités kilométriques validées »**
   - Avant : « `4216` au crédit, comme toute note de frais ».
   - Après : « `4216` au crédit, ou `4682` pour un compte que la société déclare « dirigeant non salarié », comme toute note de frais », avec la mention S071.
   - Pourquoi : la ligne « charge validée » (S071) dit « jamais en `4216` » pour un dirigeant non salarié, ce qui contredisait la ligne des indemnités. G2-32 vise les deux lignes. Ancienne l. 48 : inchangée → réécrite, S071.
2. **comptabilite.md, « Tenue hors de PILIQI » (S065)**
   - Avant : la phrase « Hors de la Complète, l'export se télécharge par le propriétaire seul… » était au bout du sous-point « Tenue hors de PILIQI par mon expert-comptable ». Ce sous-point dépend de la ligne « Dans la Complète, le propriétaire choisit… » (S051) : une règle hors de la Complète se trouvait sous une règle de la Complète.
   - Après : la phrase, mot pour mot, passe au bout de la ligne « Dans les autres formules… » (l. 13).
   - Journal : l'ancienne l. 17 redevient inchangée, et l. 13 porte S051 et S065.
3. **comptabilite.md, « déclaration de TVA notée ou copiée »**
   - Avant : « l'écart d'arrondi à l'euro va en `658` quand la TVA déclarée est la plus haute ».
   - Après : « l'écart (arrondi à l'euro et taxe portée à la base × le taux, voir « Déclaration de TVA », « Arrondi ») va en `658` quand la TVA déclarée est la plus haute, un crédit comptant en négatif ».
   - Même précision dans `declaration-de-tva.md`, « l'écart entre la TVA nette en centimes ».
   - Pourquoi, d'abord : l'écart y était plus étroit que dans `declaration-de-tva.md` (S042, S054 disent « l'écart »).
   - Pourquoi, ensuite : sans signe, un crédit se lit à l'envers. Exemple : crédit enregistré 500,40 €, crédit déclaré 500 €. L'écriture demande 0,40 € au débit de `658` (une perte), alors qu'en lisant le crédit comme un montant positif, « la plus haute » donne `758`.
4. **charges-et-tva.md, « Les charges, leur tableau… » (S047)**
   - Avant : « dans la Complète, avec un cabinet lié … qui a « Charges … », lui seul valide ».
   - Après : la même phrase, plus « sauf un cabinet lié sans signataire valable, qui ne compte pas comme comptable qui valide », et la mention S047, S064.
   - Pourquoi : la ligne rendait au cabinet sans signataire la validation que S064 lui retire (ligne « Le propriétaire ne valide que quand »).
5. **Renvois vers des sections passées dans le nouveau fichier** (« S »: citation) :
   - comptabilite.md, « Remboursement noté d'un avoir » : « comme le dit « Banque » » devient `comptabilite-cloture-banque-et-tresorerie.md`, « Banque » ;
   - charges-et-tva.md, « La liste de PILIQI compte » : « Comptabilité de la société », « Travaux d'inventaire » devient `comptabilite-cloture-banque-et-tresorerie.md`, « Travaux d'inventaire » ;
   - declaration-de-tva.md, « La CA3, comme toute déclaration » : « Comptabilité de la société », « Liasse fiscale » devient `comptabilite-cloture-banque-et-tresorerie.md`, « Liasse fiscale ».

6. **livre-de-police-et-occasion.md, « Un objet volé, perdu ou détruit »** (point venu du relecteur du groupe F ; il tient)
   - Avant : « aucun comptage ni aucun transfert ne le vise ».
   - Après : « aucun comptage ne le vise », avec la mention S003.
   - Pourquoi : il n'existe aucun transfert de marchandises entre établissements (S003). G2-13 jugeait le reste sans effet, mais il laissait croire que le transfert existe.
   - Journal : ancienne l. 76 passée de inchangée à réécrite, S003. Le vérificateur donne l'alerte « S003 ne vise pas ce fichier », qui est jugée : S003 retire le transfert partout.

## Fautes signalées dans d'autres groupes

- `api-et-webhooks.md` (groupe B) : son front matter changé donnait une ERREUR au premier passage ; elle a disparu au dernier passage. À recontrôler : G5-35 garde ses `paths`.
- Renvois « Comptabilité de la société », « [section] » vers une section passée dans `comptabilite-cloture-banque-et-tresorerie.md`. Ils se retrouvent par le titre et la ligne de renvoi de comptabilite.md, mais il est mieux d'écrire `comptabilite-cloture-banque-et-tresorerie.md`, « [section] ». Lignes concernées :
  - achats-et-stock.md l. 24 (« Travaux d'inventaire ») ;
  - emails-audit-fichiers.md l. 91 (« Banque ») ;
  - missions-du-cabinet.md l. 43 (« Trésorerie, impôts et taxes ») ;
  - prix-et-tva-des-achats.md l. 22 (« Banque ») ;
  - production-comptable-du-cabinet.md l. 17 (« Banque » seulement ; « Écritures » et « FEC de la société » restent dans comptabilite.md), l. 34, 36 et 39 (« Comptes annuels ») ;
  - tableau-de-bord.md l. 53 (« Comptes annuels ») ;
  - integrations-et-paiement-en-ligne.md l. 12 (« banque, `5118` et `4711` » : `4711` et la banque sont passés dans le nouveau fichier).
- societe-et-etablissements.md, « Tant que le régime de TVA de la société n'est pas choisi ». Avec S050, une société à l'exercice décalé a dès le 01/01/2027 un régime daté (« Régime simplifié jusqu'à la clôture… ») et doit pourtant choisir le régime qui suit « pour que ses ventes se fassent ». Proposé : ajouter « ; pour une société au « Régime simplifié jusqu'à la clôture de l'exercice ouvert en 2026 », tant que le régime qui le suit n'est pas choisi ». Sinon, un code qui teste « régime en vigueur non vide » laisse vendre.

## Pour l'orchestrateur : où écrire les ventes exonérées des DOM au prorata (S016, S018)

- Ligne : charges-et-tva.md, « Le prorata d'une année civile est le rapport de deux sommes ». Le numérateur y est « celles qui ne portent pas un motif d'exonération sans droit à déduction, ce que dit le motif (export et livraison intracommunautaire comprises) ». Les ventes exonérées des DOM avec droit à déduction (pain et riz, produits de première nécessité ; BOI-TVA-GEO-20-20, § 3) s'ajoutent dans cette parenthèse.
- À voir aussi : la ligne « Est mixte une société au réel normal » dit mixte toute société « qui a déclaré au moins un motif d'exonération ». Une société des DOM qui ne vend que du pain exonéré avec droit à déduction deviendrait « mixte », avec un prorata de 100 %. Mieux : « au moins un motif d'exonération sans droit à déduction ».

## Questions à l'éditeur

1. **Seuil de 1 € par ligne de taux de la liquidation d'une CA3 notée ou copiée (S054).** La taxe déclarée d'une ligne de taux est la plus haute de la TVA enregistrée et de la base × le taux (`declaration-de-tva.md`, « Arrondi »). L'exemple du fichier (16 740 € déclarés pour 16 700 € enregistrés) fait 40 € d'écart sur une seule ligne : avec la règle telle qu'écrite, la liquidation d'un commerce à nombreux tickets ne se générerait presque jamais.
   - a (recommandée) : PILIQI calcule lui-même la CA3 de la période depuis `TvaDeLaPeriode` avec les règles d'« Arrondi ». L'écart entre ce calcul et les centimes enregistrés va toujours en `658`/`758`. Seul l'écart qui reste entre ce calcul et les lignes 26, 27 et 28 déclarées, au-delà de 1 € par ligne de taux, fait naître l'écriture au brouillard.
   - b : garder le texte, tout écart au-delà de 1 € par ligne de taux allant au brouillard.
   - Ce que a change : la fin de la ligne « déclaration de TVA notée ou copiée » de comptabilite.md.
2. **Espèces après la clôture manuelle du jour.** La clôture ferme d'office les caisses personnelles, S045 exige une caisse ouverte pour des espèces, et S057 permet encore « les paiements reçus hors de la caisse ».
   - a (recommandée) : aucune caisse ne se rouvre avant minuit ; un paiement en espèces est refusé avec « La journée est clôturée : ce geste se fera après minuit. ».
   - b : la caisse personnelle se rouvre pour un encaissement seul, compté dans la clôture suivante.
   - Ce que a change : ajouter « les paiements en espèces » à la liste des refus de la ligne « Après la clôture manuelle du jour » de caisse-et-clotures.md (environ 30 caractères sur les 309 de marge).
3. **« Qui tient la comptabilité » hors de la « Tenue dans PILIQI » (G2-58, que S065 n'a pas repris ; choix 1 du rédacteur).** En « Tenue par mon cabinet », la ligne « Tiennent la comptabilité » le dit déjà (« un cabinet lié qui la tient » reçoit les « À faire »). Le cas ouvert est celui de la Complète en « Tenue hors de PILIQI par mon expert-comptable ».
   - a (recommandée) : dans tout exercice « Tenue hors de PILIQI », personne ne tient la comptabilité dans PILIQI ; les gestes et les « À faire » qui le nomment n'existent pas, hors ceux de la banque, qui vont à qui voit la banque de la société.
   - b : n'écrire cela que hors de la Complète, comme S065.
   - Ce que a change : une phrase au bout du sous-point « Tenue hors de PILIQI par mon expert-comptable ».
4. **Cabinet lié suspendu ou résilié (G4-11, fondu dans S064 sans son texte).** S064 ne retire que le cabinet sans signataire valable. Un cabinet suspendu ou résilié, dont le lien reste actif, bloque encore la validation des charges.
   - a (recommandée) : le texte de G4-11, dans la parenthèse de « Le propriétaire ne valide que quand » : « (ni lien actif avec un cabinet vérifié, ni suspendu ni résilié, dont le dossier a un signataire valable, ni déclaration d'expert-comptable avec un compte actif, qui ont … ») ».
   - b : rien de plus que S064.
5. **Fiche d'immobilisation hors de la « Tenue dans PILIQI » (S068, et S093 sur la ligne « La case « Immobilisation »).** La fiche naît de toute charge cochée « Immobilisation » validée. Or, dans l'Étendue, rien ne se clôture et aucun amortissement ne se propose.
   - a (recommandée) : la fiche ne naît que dans un exercice « Tenue dans PILIQI » ; ailleurs, la case ne sert qu'à la ligne 19 de la CA3.
   - b : la fiche naît dans toute formule et attend une Complète.

## Choix du rédacteur

| Choix | Verdict | Commentaire |
|---|---|---|
| 1 (G2-58 non écrit) | Tient | L'option a de S065 ne le porte pas, et le texte contredirait la « Tenue par mon cabinet ». Sa question est la question 3 ci-dessus. |
| 2 (S057 sans texte pour l. 57) | Tient | La l. 57 dit déjà « ou la suivante ». |
| 3 (JET 130) | Tient | Le numéro n'est pas vérifié à sa source, et la ligne le dit. « Ou de la déclaration » est une précision juste : `isolation-cabinets.md` vise lien et déclaration. |
| 4 (ajouts à leur place) | Tient | |
| 5 (S051) | Tient | |
| 6 (G2-24 dans S056) | Tient | C'est le texte du rapport. |
| 7 (fusion des l. 43 et 44 de facture-electronique.md) | Tient | `44566` et `401` valent pour toute charge validée. |
| 8 (attestation gardée) | Tient | La supprimer aurait perdu une règle étrangère à l'API. |
| 9 (S042 aussi dans comptabilite.md) | Tient | Précisé par ma correction 3. |
| 10 (`4682`, `4684`) | Tient | Sous réserve du PCG, non relu. |
| 11 (S093 sur la l. 38 de charges-et-tva.md) | Tient | Voir la question 5. |
| 12 (versement Stripe) | Tient | Même règle que `integrations-et-paiement-en-ligne.md` l. 68 ; aucune lecture élargie. |
| 13 (véhicules) | Tient | BOI-TVA-DED-30-30-20 relu : § 36 (pick-up, au moins deux rangs) et § 110 (M2/M3, personnel) sont justes. Le § 320 sur la location est dans le cadre de l'auto-école, comme l'a lu G2-42. |
| 14 (S044 et S045 combinés) | Tient | |
| 15 (« jamais depuis les soldes des comptes ») | Tient | |
| 16 (ponctuation) | Tient | La phrase de S049 est bien remise d'aplomb. |

Les risques du rédacteur sont traités ainsi :
- caisse-et-clotures.md : je n'y ai rien ajouté ;
- indemnités kilométriques en `4216` : corrigé (correction 1) ;
- espèces après la clôture : question 2 ;
- fiche d'immobilisation dans l'Étendue : question 5 ;
- renvois vers les sections déplacées : corrigés dans le groupe, signalés ailleurs.

## Non vérifié

- Légifrance répond 403. ANC et service-public.fr ne sont pas dans les sources permises. Restent donc non relus :
  - que `4682` et `4684` soient libres dans le PCG 2025 ;
  - les intitulés de `120` et `129`, que le texte de S069 écrit avec un tiret différent (« - bénéfice », « – perte ») ;
  - `6811` et `28…` ;
  - l'art. 206 de l'ann. II au CGI ;
  - la conservation de cinq ans du livre papier (F39552, S076) ;
  - la source du code JET 130.
- Lignes 28, 29 et 32 de la CA3 (S090) : la page du formulaire sur impots.gouv.fr répond 404, donc relues de mémoire du formulaire, sans la notice. De mémoire, « Sommes à ajouter » (5B) entre dans la ligne 16, pas dans la 32 : S090 (« 32 = 28 + 29 ») ne contredit pas la ligne « la taxe de chaque ligne de taux » de `declaration-de-tva.md`.
- S050 et l'e-reporting : `facture-electronique.md` donne déjà un rythme au régime simplifié gardé jusqu'à la clôture de l'exercice ouvert en 2026 (par mois). Rien ne manque.
