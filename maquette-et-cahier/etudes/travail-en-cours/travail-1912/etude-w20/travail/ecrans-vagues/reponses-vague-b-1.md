# Réponses à la vérification de la vague B, tour 1

Réponse à `verification-vague-b-1.md`. Les règles sont lues au commit 348f0bf0 (`git show`). Rien n'est écrit dans la maquette.

## Ce qui a été refait

Les lots `lots/WBa.json` à `lots/WBj.json`, `lots/WB-liens.json`, `consignes-vague-b.md` et `verif/porte-vague-b.py` sont des fichiers de la vague B. Ils ont été copiés avant tout changement dans `copies-avant/tour1-vague-b/`, puis refaits.

Ont été refaits aussi :

- les outils de `vague-b-outils/` ;
- `vague-b-table.tsv`, `ecrans-nouveaux.tsv` et `vague-b-ecarts.md` ;
- `vague-b.md`, l'essai de la porte et `questions.md` (Q54 à Q63, ajoutées à la suite).

## Défauts bloquants

1. **ME-PRIX-FICTIF.** D'accord.
   - Le cas se calcule en entier, plafond porté à 84 € HT. Le forfait et les huit fonctions (82,00 €) passent sous ce plafond et la ligne du plafond disparaît.
   - Résultat : 258,00 € HT, TVA 45,30 € (43,60 € à 20 % et 1,70 € à 8,5 %), 303,30 € TTC.
   - WBa-C16 et WBd-C5 portent 258,00 €.
   - La porte recalcule maintenant ce cas depuis le texte des règles (défaut non bloquant 7).

2. **Consignes de Mobile Express recopiées.** D'accord.
   - **WBa-C7 et C13** ont une famille à part, avec le cas HT-ANNEE : 805,80 € à l'année, 67,15 € par mois. Elle n'a pas les 30 factures en plus de WBa-C4.
   - **WBa-C18 à C20** ont une famille à part, avec les cas de l'Atelier Morel : AM-SEP pour WBa-C18 et C19 (résiliée, suspendue par l'éditeur : le prix du mois, 94,00 € HT), AM-SEP, AM-NOV et AM-TOTAL pour WBa-C20 (suspendue pour impayé : le reste dû).
   - Chaque ligne « Changé » nomme la bonne société.
   - La phrase des dépôts du comptable est ajoutée à WBa-C4 et C6.
   - La place de ces deux sociétés est dans Q54.

3. **Prix sur la fiche de l'éditeur.** D'accord.
   - WBh-C7 nomme le forfait propre, ses fonctions et sa ligne « Commission », sans aucun prix (administration-de-l-editeur.md l. 32 et l. 46 ; Q61).
   - Les prix restent sur WBh-C6, C9 et C10.
   - WBh-C11 n'a plus de « montants recalculés ».

4. **Montants sans cas.** D'accord.
   - **Versements de Stripe.** Chaque versement de Mobile Express garde ses paiements, son net et sa ligne du relevé. Ses frais d'avant se partagent entre les frais de Stripe et la commission de PILIQI : nombre de paiements × 0,24 € (cas VERS-*, Q56). Par exemple, VERS-7Q2F-1202 : 1 420,06 €, frais de Stripe 27,16 €, commission 1,44 €, net 1 391,46 €. L'égalité paiements − frais − commission = net tient, et le relevé ne change pas.
   - **Onglet « Versements »** (WBf-C19) : il montre la commission de chaque versement (integrations-et-paiement-en-ligne.md l. 48).
   - **WBh-C4.** La facture d'abonnement du Cabinet Exemple disparaît, puisqu'un cabinet ne paie aucun abonnement. Aucune facture des commissions du cabinet ne s'ajoute, faute de cas. S'ajoutent ME-COM-NOV (13,25 €) et MF-COM-NOV (6,00 €) (Q55).

5. **Citations mortes.** D'accord sur le fond. Deux points vont plus loin que la correction demandée.
   - **Correction faite.**
     - Chaque citation morte d'une bande est dans `bande_doit_disparaitre` de son entrée, avec sa consigne, et sa citation juste au commit 348f0bf0 dans `bande_doit_apparaitre`. L'exception : une autre ligne de la bande cite déjà la citation juste.
     - La table de correspondance est dans `vague-b-outils/citations_mortes.py` (Q60) ; chaque cible a été relue non vide au commit.
     - `consignes-vague-b.md` (paragraphe « Citations mortes ») le dit, et ne dit plus « Les autres citations des bandes restent telles quelles ».
     - Bilan : 122 citations mortes sur 66 pages, lues au large (nombres nus compris), toutes prévues ; la porte, qui les lit ainsi, est à 0 en B. `mortes.py`, qui ne lit pas les nombres nus, en compte 118 et dit, relancé : « pages avec citation morte non prevue 0 citations 0 ».
   - **`mortes.py` en laissait passer huit.**
     - Son expression ne lit pas les nombres nus d'une suite. Quatre citations mortes lui échappaient : charges-et-tva.md l. 107 et l. 119 (WBj-C3), comptabilite.md l. 90 et l. 104 (WBj-C5). Par exemple, dans « comptabilite.md l. 103, 90 », le 90 n'est pas lu.
     - Son test « prévue » vaut dès qu'un texte à ôter est dans la ligne, même s'il ne couvre pas la citation morte. Dans les lots d'avant ce tour, il en cachait quatre autres : comptabilite.md l. 110 (WBb-C10), abonnements-formules.md l. 63 (WBe-C17), comptabilite.md l. 96 (WBi-C7), achats-et-stock.md l. 117 (WBi-C9 à C11).
     - La porte lit désormais les citations au large, nombres nus compris. Elle exige que chaque citation morte d'une bande soit couverte par un texte à ôter de la même ligne.
   - **Désaccord sur WBe-C10.** La ligne « Ajout · pas de choix de date : à l'année, la seule date est la fin de l'année payée (abonnements-formules.md l. 60, l. 61) » ne se recite pas : elle se supprime. Le défaut demandait seulement de donner la ligne juste ; recitée, la ligne affirmerait le contraire de la règle. Preuves, au commit 348f0bf0 :
     - abonnements.md l. 78 : « payée à l'année, elle prend effet à la fin de l'année payée, tout restant ouvert jusque-là, ou plus tôt, au jour qu'il choisit, sans remboursement des jours qui restent ».
     - abonnements-formules.md l. 48 : « la résiliation pouvant prendre effet plus tôt, au jour que choisit le propriétaire, sans remboursement ».
     - Conséquences dans les lots (Q63) :
       - WBe-C10 montre le choix de la date (la fin de l'année payée proposée d'office, ou plus tôt).
       - Sa ligne « Changé » cite abonnements.md l. 78.
       - La phrase « la résiliation prend effet à la fin de l'année payée, le 05/02/2028 ; rien n'est remboursé » devient « …, le 05/02/2028, ou plus tôt, au jour que vous choisissez ; rien n'est remboursé » sur les pages de l'Hôtel des Tilleuls qui la portent.

6. **Fin de « Stockage ».** D'accord. Deux écrans nouveaux ont été ajoutés (Q58).
   - **W30-RETRAIT-STOCKAGE** (WBb, variante de C06) : Mobile Express, à 1,4 Go.
     - Texte (a) de place-des-documents.md l. 23, avec l'effet le 01/01/2028.
     - 2,00 € de moins ; 253,00 € HT, 44,30 € de TVA, 297,30 € TTC (cas ME-SANS-STOCKAGE).
     - Le texte (b), à 900 Mo, est en état décrit.
   - **W30-FIN-STOCKAGE** (WBi) : l'alerte (c) de la fin de « Stockage ».
   - Leurs textes sont dans `TEXTES_REGLE` de la porte, chacun contrôlé contre le texte de sa ligne de règle. Ils sont aussi dans `ecrans-nouveaux.tsv` et dans les écrans nouveaux.

## Défauts non bloquants

1. **Formulation du plafond.** D'accord. Le texte dit maintenant « le forfait et les huit fonctions font 82,00 € ».
2. **Place de l'Hôtel des Tilleuls et de l'Atelier Morel.** D'accord.
   - Q54 donne leurs données : 2,3 Go et 860,5 Mo, sans limite avec « Stockage », avec la phrase des dépôts du comptable.
   - Ces textes sont dans `TEXTES_REGLE`.
3. **Confirmation du retrait de « Votre comptable ».** Corrigé autrement que proposé.
   - La vérification proposait une question ; c'est devenu un écran nouveau de la vague B, W30-RETRAIT-VC (WBb, variante de C06, Q57).
   - Il porte « Le lien avec Cabinet Exemple prendra fin le 01/01/2028. » (abonnements-formules.md l. 45), 12,00 € de moins, et 243,00 € HT, 42,30 € de TVA, 285,30 € TTC (cas ME-SANS-VC).
   - Ce que voit le cabinet reste à la vague C.
4. **Consigne générale mal placée.** D'accord. La consigne « montants recalculés » sans cas est ôtée de WBe-C1, C2, C7 et C20, de la famille de l'e-mail EM24.16 et de celle du forfait propre de l'éditeur.
5. **MF-NOV.** D'accord. HT et TVA sont `null` ; seul le TTC (211,70 €) est donné.
6. **Section B de la porte.** D'accord. La porte refuse maintenant, avant le dessin :
   - **Ancien nom de formule** dans un texte à montrer : « doit apparaître », HTML exigé, texte de bande à faire apparaître, ligne « Changé », menu cible, écrans nouveaux et leurs états.
   - **« Paiement par lien » vendu à 20 €**, y compris dans « ce_qui_change ».
   - **Texte de la commission hors de sa place** (commission-paiement-en-ligne.md l. 28) :
     - la bulle, sur les pages de l'abonnement, l'invitation d'un cabinet, « Intégrations », la page publique et les conditions ;
     - le texte de la page « Paiement en ligne », sur N23.1, N23.2, N23.6 et N23.9, au propriétaire ou au responsable seulement ;
     - la case, sur la connexion du compte Stripe, au propriétaire seulement ;
     - aucune commission sur la page ou la fenêtre du lien, ni dans l'e-mail de la facture ou du lien.
7. **Recalcul et textes manquants.** D'accord.
   - **Recalcul indépendant (section A).** La porte lit les prix dans le texte des règles : abonnements-formules.md l. 19, l. 33, l. 48 et l. 54, et commission-paiement-en-ligne.md l. 22. Elle n'importe pas `calcul_vague_b.py`.
   - **Cas recalculés.**
     - Abonnements : ME-DEC, ME-NOV, ME-SANS-DEVIS, ME-SANS-STOCKAGE, ME-SANS-VC, ME-PRIX-FICTIF ; AM-SEP, AM-OCT, AM-NOV ; BQ-BRASSERIE-MOIS, BQ-ETAPES ; BDQ-SANS-VC-MOIS, BDQ-VC-MOIS ; SM-NOV, SM-DEC ; AL-MOIS, TM-NOV.
     - À l'année : ME-ANNEE et HT-ANNEE.
     - Commissions : ME-COM-NOV, MF-COM-NOV et les cinq versements.
   - **Exemples de la règle.** Elle confronte aussi le recalcul aux exemples de la l. 54 : 78,00 € HT et 805,80 € HT.
   - **Textes ajoutés à `TEXTES_REGLE`** : les refus faute de place (l. 18), l'alerte née d'un envoi du comptable (l. 21), les trois textes de la l. 23 et la fin du lien (abonnements-formules.md l. 45).
   - **Contrôle des textes de la place.** Tout texte de la place ou de la fin du lien demandé par une consigne doit être un de ces textes.
8. **C23 et C24.** D'accord. `ecrans-nouveaux.tsv` et la liste des écrans non dessinés portent le renvoi (Q59).

## Contrôle

- Porte de la vague B : A 0, B 0, C 0, D 0, E 0 ; 244 pages et écrans à dessiner (241 et les 3 écrans nouveaux), F 1, G 32 (en plus, les liens des deux écrans nouveaux de WBb ; W30-FIN-STOCKAGE part d'un état, sans lien) ; total 277.
- Essai de la porte (`essai-porte-b/essai.py`) : 46 cas sur 46, 0 échec (`essai-porte-b/o-essai.txt`). Chaque contrôle nouveau a son cas faussé, sur une copie des lots ou de `calculs-vague-b.json`, jamais sur les fichiers eux-mêmes ; les copies telles quelles ne font sortir aucune ligne.
- `mortes.py` relancé : 0 citation morte non prévue.
