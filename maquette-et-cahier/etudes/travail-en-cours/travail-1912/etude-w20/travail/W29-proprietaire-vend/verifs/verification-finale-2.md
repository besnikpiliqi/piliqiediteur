# W29 · Vérification finale 2 : cohérence avec les décisions de l'éditeur du 23/12 (lot W30)

**Verdict : ok = faux.** Un défaut bloque l'application de W29 : l'entrée 36 (`missions-du-cabinet.md`, l. 47). Les autres points sont classés (b) : W30 les reprend juste après, sur les lignes nommées plus bas. Rien dans W29 ne change un prix, l'abonnement du cabinet ou la fonction « Paiement par lien ». Rien n'affaiblit la caisse sécurisée.

## Ce qui a été lu

- La proposition :
  - lues en entier : les 39 entrées de `proposition.json` (avant, après, raison) et `proposition.md` ;
  - cherchés par mots (W30, foyer, particulier, « hors de PILIQI », gratuit, commission) : `relecture-1.md`, `relecture-2.md`, `reponses-aux-relectures.md` et `releve-regles.md`.
- Les décisions de l'éditeur : `../W28-abonnement/decision-editeur-23-12-gratuit-et-commission.md`, lu en entier. Les dernières sections font foi : « tout est gratuit pour le cabinet, et seulement avec les clients sur PILIQI », « membres et place du cabinet », et la précision du 24/12 sur les dépôts du cabinet.
- Le travail de W30 :
  - lu en entier : `../W30-cabinet-gratuit-commission/decisions-de-claude.md` ;
  - lus en partie : `critique-du-releve.md` (§ B1, 2.6 à 2.9 et questions Q7 à Q13) et le début de `releve-regles.md` ;
  - cherché par mots : le reste de `releve-regles.md`, pour les lignes que W30 prévoit de toucher.
- Les règles au commit `3ca2e9b3` (le dépôt n'a aucun changement local) :
  - lues en entier : `equipe-du-cabinet.md`, `cabinet-hors-des-etablissements.md`, `isolation-cabinets.md`, `conservation-et-effacements.md`, `comptabilite.md` et `comptabilite-cloture-banque-et-tresorerie.md` ;
  - lues par lignes : `cabinets.md` l. 14 à 32 et 97 à 101 ; `missions-du-cabinet.md` l. 42 à 50 ; `caisse-et-clotures.md` l. 1 à 121 ; `production-comptable-du-cabinet.md` l. 16 et 30 ;
  - lus par extraits : `abonnements-formules.md` l. 19, 20, 24 à 26, 35, 37, 38, 44 et 54.
- Contrôles faits par script, sans rien écrire dans le dépôt :
  - chaque « avant » des 36 lignes remplacées est identique, mot pour mot, à sa ligne au commit `3ca2e9b3` ; les 3 ajouts « fin » ont un « avant » vide ;
  - un diff mot à mot a été fait pour les entrées 16, 17, 22, 24, 26, 27, 38 et 39 ;
  - les mots sensibles ont été comptés avant et après chaque entrée (€, abonnement, forfait, « Paiement par lien », gratuit, commission, Stockage, place, Stripe, plafond, prix, particulier, « hors de PILIQI », « fiche client », « non lié », dossier) ;
  - la taille de chaque fichier a été mesurée en caractères (`len()` sur le texte UTF-8), après application en mémoire.

## Décisions de l'éditeur prises pour référence (23/12 et 24/12)

1. PILIQI est gratuit pour un cabinet, sans condition et sans limite de membres ni de place.
2. Le cabinet ne travaille et ne facture ses honoraires dans PILIQI qu'avec ses clients déjà sur PILIQI, c'est-à-dire les sociétés liées par « Votre comptable ».
3. Un client hors de PILIQI n'a rien dans PILIQI : ni dossier, ni fiche client, ni facture. Le cabinet le gère et le facture ailleurs. Le dossier non lié disparaît.
4. Ce que le cabinet dépose chez un client compte dans la place de ce client, mais ne se refuse jamais.
5. Chaque paiement par Stripe porte une commission de 0,20 € HT, pour tout le monde. « Paiement par lien » entre au forfait.

Test appliqué à chaque entrée :
- **(a), bloquant :** W29 écrit lui-même un texte nouveau contraire à ces décisions. Une option a de Claude ne s'écrit jamais par-dessus une décision de l'éditeur (`organisation-du-travail.md`, l. 65 : « une réponse de l'éditeur, quand elle vient, la remplace »).
- **(b), non bloquant :** soit le texte contraire est déjà dans les règles et W29 ne fait que le garder, soit le texte de W29 est compatible mais W30 doit compléter la même ligne ou sa voisine.
- Une entrée n'est classée (b) que si l'on peut dire quelle ligne W30 récrit. Le relevé de W30 suit encore la première lecture de la décision (critique de W30, B1). Ce rapport dit donc, pour chaque point, la ligne à ajouter au périmètre de W30.

## Défaut bloquant

### B1 · Entrée 36, `missions-du-cabinet.md` l. 47 : le foyer fiscal reçoit une lettre avec un particulier et des honoraires facturés à sa fiche client

**Constat.** L'« après » de l'entrée 36 ajoute que le dossier du foyer a, « comme tout dossier, sa lettre de mission, passée avec le dirigeant, client particulier, et signée hors de PILIQI, et ses honoraires, facturés à sa fiche client de particulier, sans SIREN, dans l'établissement de facturation du dossier ». C'est l'option a de QW29-5. Le comptage le confirme : de 0 à 1 pour « fiche client », de 0 à 2 pour « particulier » et pour « hors de PILIQI ».

**Ce que cela contredit.**
- Le dirigeant, personne physique, n'est pas une société liée par « Votre comptable ». La règle ferait donc naître, dans un établissement du cabinet, une fiche client de particulier tapée à la main (sans SIREN, donc sans identité légale lue au lien) et une facture d'honoraires à un client qui n'est pas sur PILIQI.
- Cela contredit deux décisions mot pour mot : « il ne facture dans PILIQI ses honoraires qu'à ces clients-là » et « un client hors de PILIQI n'a rien dans PILIQI : ni dossier, ni fiche client, ni facture ».

**Pourquoi c'est (a) et pas (b).**
- Ce texte n'existe pas dans les règles actuelles : la l. 47 ne parle aujourd'hui ni de lettre ni d'honoraires du foyer. C'est W29 qui l'introduit, sous une option a (QW29-5), alors que la réponse de l'éditeur du 23/12, postérieure, a déjà tranché dans le sens de l'option b.
- W30 ne prévoit pas de reprendre cette ligne :
  - son relevé ne cite pas `missions-du-cabinet.md` l. 47 ;
  - sa critique ne range sous le foyer que l. 46 et l. 11 ;
  - sa question Q10 (« Gardé, rattaché au dossier d'un client lié ») ne dit rien des honoraires.
- La contradiction survivrait donc à W30.

**Correction, au choix.**

1. **Recommandée : récrire l'« après » de l'entrée 36**, sans lettre ni honoraires du foyer dans PILIQI. Elle garde la correction de l'art. 151-2 voulue par la relecture 2 (N6). Elle n'écrit pas la règle générale de W30 (« clients liés seulement »), qui appartient à `cabinets.md`. Texte prêt à coller : la ligne entière, qui commence par deux espaces, comme la ligne actuelle.

```
  - Il ne tient que des pièces, des notes et des échéances (déclaration de revenus, impôt sur la fortune immobilière), datées par le calendrier fiscal ; les documents que la société remet au dirigeant (bulletins, IFU, relevés de dividendes) s'y déposent comme pièces. Sa lettre de mission et ses honoraires se tiennent hors de PILIQI, sans fiche client ni facture dans un établissement du cabinet. PILIQI n'y calcule ni l'impôt sur le revenu ni l'impôt sur la fortune immobilière, n'y fait aucun inventaire du patrimoine et ne télétransmet aucune déclaration de revenus : ces travaux se font hors de PILIQI, la télétransmission comme tiers de confiance demandant dans la lettre du foyer les clauses que fixe le décret n° 2012-432, art. 151-2.
```

   - Raison à écrire dans l'entrée : « Décision de l'éditeur du 23/12 : le cabinet ne facture dans PILIQI ses honoraires qu'à ses clients liés, et un client hors de PILIQI n'y a ni fiche client ni facture ; QW29-5 est tranchée par elle (option b) ; le sort du dossier du foyer lui-même reste la question Q10 de W30. »
   - Pas de marque : c'est l'application d'une décision de l'éditeur, et la l. 46 garde la sienne.
2. **Minimale : retirer l'entrée 36.** La l. 47 reste telle qu'elle est, et W30 (Q10) l'écrit.

**À corriger en même temps dans `proposition.md`.** Le fichier est écrit depuis le JSON : il faut corriger la source, puis le régénérer.
- Le tableau « Marques et questions » : la ligne de `missions-du-cabinet.md` l. 47 ne renvoie plus à QW29-5.
- « Sens retenu » : la ligne « Facturer comme les experts-comptables » perd « lettre et honoraires du foyer fiscal (QW29-5) ».
- QW29-5 n'est pas soumise à l'éditeur, qui a déjà répondu. Elle se note « tranchée par la décision du 23/12 (option b) ».
- La liste « Maquette », point 8 :
  - retirer « pour le foyer fiscal, lettre au dirigeant, client particulier, signée hors de PILIQI » ;
  - retirer « dossier du foyer fiscal compris » de « Honoraires à facturer ».
- La liste « Cahier » : le test « foyer fiscal facturé à un particulier sans SIREN » devient « aucune fiche client ni aucune facture pour le dossier du foyer ».

## Points (b), à reprendre par W30 juste après (non bloquants)

À ajouter au relevé de W30, qui suit encore la lecture remplacée. Pour chaque point : la ligne et ce que W30 doit écrire.

1. **Entrée 31, `equipe-du-cabinet.md` l. 67 (lettre de mission).**
   - Les montants hors taxe, les périodes du forfait et le taux horaire sont compatibles avec les décisions.
   - La branche nouvelle sur la rétractation (« pour une lettre signée à distance ou hors du cabinet, son droit de rétractation… ») a été ajoutée pour le foyer (`reponses-aux-relectures.md`, N7). Elle ne sert, comme la mention du médiateur déjà présente, qu'à un « client particulier ».
   - Après B1 et la décision, aucun client particulier n'a de lettre dans PILIQI : la branche est sans objet. Elle n'autorise rien d'interdit, d'où le classement (b).
   - Risque de lecture : sous W30 (Q8 a), toute société liée signe sa lettre à distance, dans « Mon cabinet ». Le texte ne dit pas « particulier » devant la rétractation : « son droit de rétractation » pourrait donc se lire pour toute société, ce que la proposition ne veut pas (sa raison dit « avec un particulier »). Le droit d'une petite société reste à vérifier (code de la consommation, L. 221-3, cité de mémoire, non lu sur Légifrance).
   - Recommandé dans la même passe que B1 : seulement borner la branche, en écrivant « pour la lettre d'un client particulier signée à distance ou hors du cabinet ».
   - W30 décide ensuite, après la relecture de L. 221-3 dans W29-1 :
     - pour la l. 67 : les branches « client particulier » (médiateur, rétractation) se retirent ou s'adaptent, selon Q10 et L. 221-3 ;
     - pour la l. 69 : « un client qui n'est pas sur PILIQI la signe hors de PILIQI » tombe avec Q8 a.
   - Le relevé de W30 classe la l. 67 « sans rapport » : à corriger.
2. **Entrée 32, `production-comptable-du-cabinet.md` l. 28 (« Honoraires à facturer »).**
   - Le texte d'origine « depuis chaque lettre de mission signée » proposerait aussi les honoraires d'un dossier non lié ou dont le lien est terminé. W29 ne fait que le garder.
   - W30 écrit : « depuis chaque lettre de mission signée d'un dossier lié ». Pour un dossier au lien terminé, aucune nouvelle proposition. Les factures déjà émises restent corrigeables par avoir, payables et relançables (Q9 a de W30).
   - Le relevé de W30 dit « W30 la laisse » : c'est faux sous la décision en vigueur.
3. **Entrée 30, `equipe-du-cabinet.md` l. 65 (fiche client et émission de la facture d'honoraires).**
   - Compatible : la fiche est « d'un dossier ».
   - W30 ajoute :
     - la fiche ne naît que pour un dossier lié, depuis l'identité légale lue par le lien actif, jamais tapée ;
     - l'émission est refusée pour un dossier au lien terminé ;
     - la lecture de l'état du lien depuis l'établissement du cabinet s'écrit dans `isolation-cabinets.md` (critique de W30, conséquence 5).
   - Même chose pour la l. 63, que W29 ne touche pas. Elle dit « Chaque dossier porte un établissement de facturation » : W30 en excepte le dossier du foyer fiscal, s'il est gardé (Q10), puisqu'il n'a ni fiche client ni facture (B1).
4. **Entrées 26 et 27, `cabinets.md` l. 24 et 25.**
   - Compatibles. « Comme le font les experts-comptables » dit la manière de facturer, pas à qui. La l. 25 dit seulement qui facture.
   - W30 ajoute « à ses seuls clients liés » à la l. 24, ou à la l. 26, et relance son générateur sur la l. 25 que W29 change.
   - Surtout, W30 récrit la l. 26, voisine, que W29 ne touche pas : « ou se tape pour un client qui n'est pas sur PILIQI » et « la saisie à la main restant possible » tombent, et « Nouveau client » à la main disparaît dans un établissement du cabinet.
   - Il récrit aussi la l. 31 (« dossiers non liés avant sa vérification »).
   - Taille : après W29, `cabinets.md` fait 39 483 caractères, soit 517 de marge. Retirer le dossier non lié libère de la place ; sinon, partager le fichier (sommaire et `paths` de `CLAUDE.md` mis à jour), ou écrire la gratuité dans `abonnements-formules.md` avec un renvoi court (option prévue par W30).
5. **Entrée 24, `inscription-et-verification.md` l. 71.** Compatible (« y facture ses honoraires avec le moteur de vente… »). W30 y ajoute « à ses seuls clients liés » (critique de W30, § 2.8).
6. **Entrée 34, `production-comptable-du-cabinet.md`, ajout « Débours et frais ».**
   - Compatible.
   - « Que le client ait ou non une lettre de mission » se lit, sous W30, « client lié dont la lettre n'est pas encore signée ». W30 peut l'écrire ainsi.
   - Le maniement des fonds d'un client (ordonnance n° 45-2138, art. 22) reste dans W29-1. C'est cohérent avec la critique de W30, § 2.7.
7. **Entrée 37, `lois-a-relire.md`, ajout W29-1.**
   - Compatible : c'est une liste à relire, pas une règle.
   - Les points « à un client particulier, avant le contrat… » (R. 111-2) perdent leur objet si aucun client particulier n'a de lettre dans PILIQI : W30 les retire, ou les garde pour L. 221-3, après Q10.
   - Après W29, le fichier fait 39 611 caractères, soit 389 de marge. W30 y ajoute ses lois (A45, TVA de la commission, Stripe Connect) : il faudra le partager en deux, avec le sommaire et les `paths` mis à jour.
   - Le renvoi « `missions-du-cabinet.md`, « Foyer fiscal d'un dirigeant » (télétransmission) » reste juste après B1.
8. **Entrée 17, `integrations-et-paiement-en-ligne.md` l. 34.**
   - Le diff ne change que la clause du propriétaire : « seulement là où il a coché « Je vends moi-même ici » » devient « dans chaque établissement ».
   - La fin, « Sans « Paiement par lien », le mode ne se montre pas ; avec elle et sans compte connecté, il se montre grisé », est du texte existant : W30 (A8) le récrit (« le mode se montre toujours ; grisé tant qu'aucun compte n'est connecté »).
   - D'après Q1 de W30, le coût ne s'annonce jamais dans la fenêtre du lien ni dans l'envoi. Rien n'est donc à ajouter à cette ligne pour la commission.
   - W30 relance son générateur après W29 pour avoir le bon « avant ».
9. **`proposition.md`, QW29-4 (facture avant la vérification à l'Ordre).**
   - Sous W30, un cabinet non vérifié n'a aucun client lié (`cabinets.md` l. 31 : il « n'invite, ne lie ni ne lit aucun client »). Il ne facture donc personne dans PILIQI avant sa vérification, et une radiation met fin à ses liens.
   - Les options b et c tombent, et la question avec elles. La retirer, ou la reformuler, avant de soumettre les questions à l'éditeur.
10. **`proposition.md`, section « Ordre d'application avec W30 ».**
    - Elle dit que W30 change `production-comptable-du-cabinet.md` l. 28, `paiements-et-avoirs.md` l. 31 et `cabinets.md` l. 25, alors que le relevé de W30 dit qu'il les « laisse ».
    - Elle omet le volet « clients liés seulement et retrait du dossier non lié ».
    - La compléter avec les lignes des points 1 à 7 : `cabinets.md` 24, 26 et 31 ; `equipe-du-cabinet.md` 59 à 61, 63, 65, 67 et 69 ; `inscription-et-verification.md` 71 ; `production-comptable-du-cabinet.md` 16 et 28 ; `missions-du-cabinet.md` 46 et 47 selon Q10 ; `lois-a-relire.md`, W29-1.
    - Elle redit l'ordre : W29 d'abord, puis le générateur de W30 relancé.

## Les 39 entrées une par une

| # | Fichier : ligne | Contradiction avec les décisions du 23/12 | Classe | Ce que W30 doit écrire |
|---|---|---|---|---|
| 1 | `CLAUDE.md`:107 | Aucune (le cabinet garde son registre et ses clôtures) | — | Rien sur cette ligne ; W30 touche `CLAUDE.md` l. 68 |
| 2 | `comptes-et-equipe.md`:32 | Aucune | — | — |
| 3 | `comptes-et-equipe.md`:33 | Aucune | — | — |
| 4 | `comptes-et-equipe.md`:34 | Aucune (« Facturer » du cabinet, sans caisse) | — | — (la garde « client lié » va en `cabinets.md` 26 et `equipe-du-cabinet.md` 65) |
| 5 | `comptes-et-equipe.md`:35 | Aucune | — | — |
| 6 | `comptes-et-equipe.md`:54 | Aucune | — | — |
| 7 | `comptes-et-equipe.md`:92 | Aucune | — | — |
| 8 | `comptes-et-equipe.md`:93 | Aucune (phrase de l'éditeur gardée) | — | — |
| 9 | `comptes-et-equipe.md`:103 | Aucune | — | — |
| 10 | `comptes-et-equipe.md`:107 | Aucune | — | — |
| 11 | `caisse-et-clotures.md`:18 | Aucune | — | — |
| 12 | `caisse-et-clotures.md`:40 | Aucune | — | — |
| 13 | `isolation-et-lectures.md`:67 | Aucune | — | — (W30 touche les l. 42 et 79) |
| 14 | `achats-et-stock.md`:68 | Aucune | — | — |
| 15 | `prix-et-tva.md`:69 | Aucune | — | — |
| 16 | `paiements-et-avoirs.md`:31 | Aucune (le paiement en ligne reste sans vendeur) | — | — (W30 touche les l. 34, 38 et 40) |
| 17 | `integrations-et-paiement-en-ligne.md`:34 | Aucune (seule la clause du propriétaire change) | (b) | A8 : la fin « Sans « Paiement par lien »… » devient « le mode se montre toujours ; grisé sans compte connecté » ; générateur relancé |
| 18 | `societe-et-etablissements.md`:21 | Aucune | — | — |
| 19 | `societe-et-etablissements.md`:103 | Aucune | — | — |
| 20 | `tableau-de-bord.md`:13 | Aucune | — | — |
| 21 | `tableau-de-bord.md`:33 | Aucune | — | — |
| 22 | `demonstration.md`:26 | Aucune | — | — (W30 touche la l. 40) |
| 23 | `emails-audit-fichiers.md`:38 | Aucune | — | — (W30 : l. 86, lettre signée hors de PILIQI) |
| 24 | `inscription-et-verification.md`:71 | Aucune (ne dit pas à qui il facture) | (b) | Ajouter « à ses seuls clients liés » |
| 25 | `administration-de-l-editeur.md`:51 | Aucune | — | — (W30 touche les l. 46, 69, 73 et 97) |
| 26 | `cabinets.md`:24 | Aucune (« comme le font les experts-comptables » dit la manière) | (b) | « À ses seuls clients liés » ici ou l. 26 ; récrire la l. 26 voisine (fiche tapée) et la l. 31 ; marge de 517 caractères |
| 27 | `cabinets.md`:25 | Aucune (dit seulement qui facture) | (b) | Avec les l. 24 et 26 (« clients liés seulement ») ; générateur relancé sur la ligne changée |
| 28 | `equipe-du-cabinet.md`:15 | Aucune | — | — |
| 29 | `equipe-du-cabinet.md`:58 | Aucune | — | — |
| 30 | `equipe-du-cabinet.md`:65 | Aucune (fiche « d'un dossier ») | (b) | Fiche seulement pour un dossier lié, depuis l'identité légale, jamais tapée ; émission refusée au lien terminé ; lecture du lien dans `isolation-cabinets.md` ; l. 63 de même |
| 31 | `equipe-du-cabinet.md`:67 | Branche nouvelle « rétractation » sans objet (client particulier) ; risque de lecture pour toute société | (b) | Borner la branche au client particulier (de préférence dans la passe de B1) ; W30 décide des branches « client particulier » des l. 67 et 69 après la relecture de L. 221-3 |
| 32 | `production-comptable-du-cabinet.md`:28 | Texte gardé (« chaque lettre signée ») : propose aussi pour un dossier non lié ou au lien terminé | (b) | « D'un dossier lié » ; rien de nouveau au lien terminé (Q9 a) |
| 33 | `production-comptable-du-cabinet.md`:29 | Aucune | — | — (rien si la garde est posée en l. 28 et `equipe-du-cabinet.md` 65) |
| 34 | `production-comptable-du-cabinet.md`:fin (débours) | Aucune | (b) | « Que le client ait ou non une lettre » se lit « client lié dont la lettre n'est pas encore signée » |
| 35 | `production-comptable-du-cabinet.md`:fin (hors taxe) | Aucune (les € sont des exemples d'arrondi) | — | — |
| 36 | `missions-du-cabinet.md`:47 | **Oui** : lettre avec un particulier hors de PILIQI, fiche client de particulier tapée, honoraires facturés à un client non lié | **(a)** | Corriger avant d'appliquer (B1) ; ensuite, Q10 de W30 pour le dossier du foyer |
| 37 | `lois-a-relire.md`:fin (W29-1) | Aucune (liste à relire) | (b) | Retirer ou garder les points « client particulier » selon Q10 et L. 221-3 ; partager le fichier (marge de 389) |
| 38 | `.claude/feuille-de-route.md`:15 | Aucune | — | — (W30 touche les l. 26 et 27) |
| 39 | `.claude/feuille-de-route.md`:16 | Aucune (cabinet lié à deux sociétés, chaque collaborateur avec un client confié : seulement des clients liés) | — | — |

## Prix, abonnement du cabinet, « Paiement par lien »

- **Aucun prix ne change.**
  - Aucune entrée ne touche `abonnements.md`, `abonnements-formules.md`, `place-des-documents.md` ni `activites-et-limites.md`.
  - Les seuls montants en euros des « après » sont dans l'entrée 35 : 20,83 € HT, 25,00 € TTC, 41,67 € et 41,66 €. Ce sont des exemples de l'arrondi des honoraires d'un cabinet, pas des prix de PILIQI.
  - Le compte de l'entrée 34 sur « place » vient du mot « déplacements » : il ne s'agit pas de la place des documents.
- **L'abonnement du cabinet ne change pas.**
  - `cabinets.md` l. 97 n'est pas touchée.
  - Les entrées 24 et 26 gardent « sans caisse ».
  - Aucune entrée ne parle de gratuité ni de commission.
- **Comptes comptés.** Avec le propriétaire qui vend partout, rien ne se paie en plus :
  - le compte du propriétaire ne compte jamais (`abonnements-formules.md` l. 37) ;
  - la caisse personnelle de chaque vendeur est au forfait (l. 20).
- **« Paiement par lien ».**
  - Entrée 17 : seule la clause du propriétaire change. La phrase « Sans « Paiement par lien »… » est intacte, et W30 la récrit.
  - Entrée 16 : l'exception du paiement en ligne, au nom de l'établissement et sans vendeur, est gardée. La commission de W30 (Q3 : table de l'établissement, avec une clé composée vers `paiements_en_ligne`) s'y accroche sans conflit.
  - Effet croisé (critique de W30, § 2.8) : le propriétaire crée désormais des liens partout. W30 n'annonce le coût ni dans la fenêtre du lien ni dans l'envoi (Q1), donc rien n'est à ajouter dans W29.

## Caisse sécurisée

**Rien n'est affaibli.**

- **Registre signé et journal des événements.**
  - Le registre signé tient six suites : tickets, factures, avoirs, paiements, clôtures, événements (`caisse-et-clotures.md` l. 120). Ouvrir ou fermer une caisse personnelle n'est dans aucune suite, ni dans la liste des inscriptions au journal des événements (l. 87). Les l. 1 à 121 ont été lues, et une recherche dans toutes les règles le confirme : aucune règle n'inscrit au journal l'ouverture ou la fermeture d'une caisse personnelle.
  - L'entrée 12 ferme d'elle-même une caisse ouverte sans vente, sans encaissement ni mouvement d'espèces. Elle passe par une fonction de la base qui refuse toute caisse qui a un mouvement. Aucun ticket, facture, avoir, paiement, aucune clôture ni aucune ligne signée ne change.
  - C'est la même « fermée automatiquement » que celle de la clôture du jour et de minuit (l. 38), et le relevé garde la mention.
- **Une caisse à la fois.** L'entrée 11 garde la règle de l'éditeur (une seule caisse ouverte à la fois) et ajoute un message de refus : c'est plus strict.
- **Transmission et transfert forcé (entrées 9 et 25).**
  - Ils attendent que les caisses non vides soient fermées. Ils verrouillent la ligne de la société, et les gestes du propriétaire relisent qu'il l'est encore.
  - Ils s'inscrivent au journal des événements de chaque établissement, ce qui ajoute une trace.
  - Remarque sans défaut : la liste de la l. 87 ne nomme pas cet événement. Elle ne nommait pas non plus celui de l'ancienne case. Son numéro se fixe au lot qui le code, comme pour le JET 130.
- **Cabinet.**
  - Les entrées 1, 24 et 26 gardent « caisse sécurisée et clôtures » et « registre sécurisé et ses clôtures ».
  - Les l. 16 et 17 (clôture du jour faite d'elle-même à minuit) ne sont pas touchées.
  - Aucune caisse personnelle n'apparaît dans un cabinet (entrées 4 et 27).
- **Conservation.**
  - Aucun effacement nouveau, et `conservation-et-effacements.md` n'est pas touché.
  - L'entrée 23 retire la case de la liste du journal d'audit, mais les entrées déjà écrites restent (ajout seul).
  - Le ticket Z, les grands totaux et les clôtures (l. 38, 48 et suivantes) sont inchangés.

## Après correction de B1

- Les points (b) n'empêchent pas d'appliquer W29. Le point 1 (branche « rétractation ») gagne à être réglé dans la même passe.
- Relancer `proposition-outils/generer.py`, puis régénérer `proposition.md`.
- Appliquer W29, puis relancer le générateur de W30 avec les lignes listées au point 10.
