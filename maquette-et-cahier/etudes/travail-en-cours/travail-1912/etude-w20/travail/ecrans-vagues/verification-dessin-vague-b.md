# Vague B : vérification indépendante du dessin, avant le commit

Verdict : **pas de commit en l'état** (`ok_commit` = false). Il y a 8 pages bloquantes, réparties en 5 défauts. Aucune page n'a été modifiée. Mes fichiers de travail sont dans `/tmp/claude-0/s/776445562285/scratchpad/verif-vague-b/` : sortie de la porte, état Git, contrôles et planches de captures.

## 1. Porte

- sha256 de `verif/porte-vague-b.py` : 36e6954ce06626e7a349bd02479cd1b2bec9c1b499d45bbedf7552f9f007885c, l'empreinte attendue.
- Porte entière, lancée sous `flock` (code de sortie 1) :
  - A = 0, B = 0, C = 2, D = 0, E = 0 ;
  - Reste à dessiner = 0, F = 0 ;
  - G = 34 liens.
- La porte n'est donc **pas à 0 hors G** : C vaut 2 (WBa-C11 et WBb-C8, « 30,00 € est encore sur la page »).
- Ces deux lignes sont des faux positifs, et je l'ai vérifié moi-même. Sur le texte visible des deux pages, « 30,00 € » n'apparaît jamais seul : seulement à l'intérieur de « 330,00 € », que les entrées exigent elles-mêmes (`deja_sur_la_page`).
- Ce n'est pas un défaut de page, mais les fichiers de lot doivent être corrigés (voir les non-bloquants), puis la porte relancée.
- Les phrases de ces deux pages portent par ailleurs un vrai défaut, que la porte laisse passer (bloquant 5).

## 2. Listes à commiter contre `git status`

`git status` de la maquette au commit 28b7ae5c :

| Contrôle | Résultat |
|---|---|
| Fichiers suivis modifiés (M) | 1 056, tous dans `a-commiter-vague-b.txt` |
| Fichiers suivis supprimés (D) | 5, exactement `a-retirer-vague-b.txt` (N5.13 et ses 4 images) |
| `a-commiter-vague-b.txt` | 1 300 chemins : aucun doublon, aucun absent, aucun vide ; chacun est M ou nouveau |
| Union des dix `WB?-a-commiter.txt` | égale à la liste globale, sauf `LISEZMOI-ECH-W2.md` (changement du coordinateur, voulu) |
| Pages HTML | chacune est une entrée ou un écran nouveau d'un lot |
| Images | chacune est rattachée à une page du lot ; les `site-public/images/abonnement-forfait-*` sont celles que montre SP1 |
| Variantes figées | aucune dans la liste |
| Nouveaux fichiers hors liste | sous `etudes/` (copies de travail), plus `en-cours/essai-factures-recues/` (du 13/12, antérieur) |

## 3. Contrôles indépendants sur les 247 pages HTML de la liste

- **Bulles** : 65 bulles disent mot pour mot « Chaque paiement réussi par un lien : 0,22 € TTC pour PILIQI, en plus des frais de Stripe. ». Les 3 bulles de SAS Logistique Rivage, au forfait propre à 0 €, disent « Aucune commission pour PILIQI : seuls les frais de Stripe s'appliquent. ».
- **Paiement en ligne** : le texte de la page de l'établissement est juste pour Cayenne (sans TVA) et pour Logistique Rivage (« Aucune commission pour PILIQI. »).
- **Anciens textes** : aucun ancien texte de la commission (0,20 € HT par paiement, 0,24 €, trop retenu, à rendre, remise), ni « neuf fonctions », ni « magasin », ni « moi-même ici ».
- **Menus** : les 36 menus cibles sont identiques au caractère près, apostrophes normalisées. Les 43 menus vus par le propriétaire ont « Caisse » en tête de « Ventes ».
- **Montants absents de tout cas de `calculs-vague-b.json`** :
  - justes : 0,30 € et 0,25 € (prix des factures au-delà), 190,00 € (forfait propre), 84,00 € (plafond annoncé, prescrit dans `ce_qui_change` de WBa-C16 et WBd-C1, C2, C5, C16) ;
  - faux : 257,00 / 46,08 / 303,08 € (bloquant 1) et 57,00 € (bloquant 5).
- **Sommes des lignes** : la somme des lignes égale le total partout, sauf sur N24.3. J'ai vérifié à la main les écarts que la lecture automatique signalait ailleurs (deux-territoires 271,20 € ; C10 devis 21,50 € + 4,17 € + 381,67 € = 407,34 €). « au total ci-dessous » ne se trouve que sur N24.6-facture-de-l-annee.
- **Factures des commissions** :
  - facture des commissions : 57 lignes (42 à 20 %, 10 à 8,5 %, 5 sans TVA) ;
  - totaux : 57 × 0,22 € = 12,54 € TTC ; à 20 %, 7,70 € HT + 1,54 € = 9,24 € ; à 8,5 %, 2,03 € + 0,17 € = 2,20 € ; sans TVA, 1,10 € ;
  - montants des lignes en cumuls (0,18 € ou 0,19 €) ;
  - « Facture payée », montant à payer 0,00 € ;
  - facture complémentaire (0,18 € + 0,04 € = 0,22 €) et avoir (−0,22 €, « Déjà remboursé par Stripe ») justes ;
  - totaux de l'éditeur : 82 paiements pour 18,04 €, soit 57 pour 12,54 € et 25 pour 5,50 €.
- **N25.7 À traiter** : les commissions possibles d'un paiement illisible (0B14 et 0B15 le 28/11 ; « Aucune commission possible » le 29/11) peuvent s'expliquer par les filtres de la l. 91 : seules les commissions au `fee_` nul, sur le même compte connecté. Rien de bloquant.

## 4. Captures regardées (claire 1280 et sombre 390)

39 pages, regardées en planches dans `verif-vague-b/planches/b00` à `b37`, plus `00`, la bande ôtée. Les planches sont coupées à 1 500 px de haut (1 800 ou 1 900 pour les premières), donc le bas des pages longues n'a pas été vu.

| Lot | Nombre | Pages regardées |
|---|---|---|
| WBa | 3 | en-retard, formule-propre, place-au-delà |
| WBb | 3 | changer formule-propre, plafond-atteint, micro-entrepreneur |
| WBc | 6 | **les 3 écrans nouveaux** (facture des commissions, facture complémentaire, avoir), N24.3 choix, facture de l'année, deux-territoires |
| WBd | 3 | EM24.16, EM24.18, N24.8 |
| WBe | 3 | résilier à l'année, E24.2 propriétaire, E24.3 résiliée |
| WBf | 3 | cayenne, sans-commission, case cochée |
| WBg | 3 | intégrations propriétaire, N23.8 compte de la société, E23.7 choix |
| WBh | 8 | **les 5 écrans nouveaux** (totaux, liste, refus, à traiter, avoir), vue du mois, N25.4, N25.21 forfait propre |
| WBi | 4 | C23, C23b, alerte place pleine (envoi du comptable), C08b |
| WBj | 3 | SP1, SP2, SP10 |

Sur les parties vues, aucune page n'est cassée et aucun geste permis n'est montré refusé. Il reste un débordement en sombre 390 sur E23.7 (non-bloquant 9).

Deux cas vérifiés en détail :

- C23 (panneau de l'établissement) : ni chiffre ni bouton.
- Refus pour un compte limité à l'approbation (N25.16) : conforme à `administration-de-l-editeur.md` l. 97.

## 5. Défauts bloquants

1. **WBc-C12, C13, C14** : `images-module-24/N24.3-regler-maintenant-choix.html`, `-rien-a-payer.html` et `-virement.html`.
   - Défaut : sous la fenêtre, le tableau « Ce mois-ci » a des lignes qui font 267,00 € HT : forfait et huit fonctions, plafond −3,00 €, établissements dont SDE à 12,67 € et CAY à 19,33 €, 12 × 5,00 €, 18 × 2,00 €. Le pied dit pourtant « Total HT prévu 257,00 € · TVA 46,08 € · Total TTC prévu 303,08 € », et « Montant prévu 303,08 € TTC ». Ces montants viennent d'avant le passage à la carte et d'aucun cas.
   - Écart avec la page source : `N24.1-abonnement-en-retard.html` (WBa-C10), même société, dit « Montant prévu fixé par la facture du 01/12/2027 ».
   - Correction :
     - reprendre « Total prévu fixé par la facture du 01/12/2027 » et « Montant prévu fixé par la facture du 01/12/2027 », **sans** recopier « 320,12 € TTC » : ME-NOV n'est pas dans le `calcul` de C12 à C14, et la section A le refuserait ;
     - ou faire ajouter par qui tient le plan un cas de 267,00 € HT.

     Puis recapturer les 3 pages (4 images chacune) et relancer la porte.
2. **WBc-C16** : `images-module-24/N24.6-facture-de-l-annee.html`.
   - Défaut : la facture de l'année ne porte aucun montant par ligne. Le forfait, chaque fonction et la ligne « Plafond de 79 € HT par mois » disent « au total ci-dessous », la ligne du plafond n'est pas en négatif, et une ligne « Forfait et huit fonctions, au plafond 12 mois × 79,00 € 948,00 € » s'ajoute.
   - Règle : `abonnements.md` l. 45 veut, à l'année, pour chaque ligne le prix d'un mois × 12, et la ligne du plafond en négatif ramenant le forfait et les fonctions à 79 € × 12.
   - Correction : qui tient le plan ajoute un cas des lignes de l'année :
     - forfait 156,00 € ;
     - TVA en temps réel, Charges et Devis en ligne 96,00 € chacune ;
     - Chiffres clés, Trésorerie et Stockage 60,00 € chacune ;
     - Comptabilité et Votre comptable 180,00 € chacune ;
     - plafond −36,00 €, soit 948,00 €.

     Ensuite : redessin, recapture, porte relancée.
3. **WBd-C7** : `images-module-24/EM24.16-email-annee-qui-se-renouvelle.html`.
   - Défaut : l'e-mail est « du 07/01/2028, trente jours avant le renouvellement, au propriétaire » pour un renouvellement le 06/02/2028.
   - Règle : `abonnements-formules.md` l. 49 veut l'annonce « un mois au moins avant, au même quantième, au propriétaire et à l'administrateur qui a accès à tous les établissements ». Le défaut était déjà sur la copie « avant », mais l'entrée cite la l. 49 dans sa `raison`.
   - Correction :
     - « E-mail du 06/01/2028, un mois avant le renouvellement, au propriétaire et à l'administrateur qui a accès à tous les établissements » ;
     - aligner aussi la légende de `images-module-24/index.html` (« trente jours avant le renouvellement ») ;
     - recapturer.
4. **WBh, écran nouveau W30-COMMISSIONS-LISTE** : `images-module-25/N25.16-commissions-liste-du-mois.html`.
   - Défaut : les références ne correspondent pas à la facture K7Q2XD9M4PTH8WRC-000013 (écran nouveau de WBc), que la liste désigne pourtant comme « Facturée ».

     | Référence | Liste | Facture |
     |---|---|---|
     | PS-7Q2F-0B19 | Paris PAR | Créteil CRS |
     | PS-7Q2F-0B15 | Montreuil MTR | Vincennes VIN |
     | PS-7Q2F-0B14 | Vincennes VIN | Paris PAR |
     | PS-7Q2F-0B09 | 26/11 Montreuil | n'existe pas (le 26/11 MTR est 0A49) |
     | PS-7Q2F-0B17 | absente | 29/11 MTR |

   - Règle : `administration-de-l-editeur.md` l. 46 veut l'établissement « tel que la facture des commissions le nomme ».
   - Correction : aligner les lignes de Mobile Express sur la facture :
     - 30/11 : 0B19 CRS, 0B18 CAY ;
     - 29/11 : 0B17 MTR, 0B16 SDE ;
     - 28/11 : 0B15 VIN, 0B14 PAR ;
     - 27/11 : 0A51 PAR, 0A50 SDE ;
     - 26/11 : 0A49 MTR.

     Garder les lignes de Maison Ferrand, puis recapturer.
5. **WBa-C11 et WBb-C8** : `images-module-24/N24.1-abonnement-formule-propre.html` et `images-module-24/N24.10-changer-votre-formule-formule-propre.html`.
   - Défaut : « Dernière facture R4M8TC2VQ6ZJ3HNB-000019 · 396,00 € TTC · … · facture de décembre 2027 : 330,00 € HT, dont 190 factures au-delà, 57,00 € HT ».
     - La phrase vient de l'ancienne formule, inchangée depuis la copie « avant » : 45 (Étendue) + 5 × 20 + 6 × 5 + 490 × 0,20 + 190 × 0,30 = 330,00 €.
     - 57,00 € n'est dans aucun cas.
     - 330,00 € n'échappe à la porte que parce qu'il égale par hasard LR-MOIS.
     - La phrase contredit la même page (800 factures comprises, 0,25 € au-delà, 0 au-delà ce mois-ci), `abonnements-formules.md` l. 19 (1 compte compris) et l. 33 (480 en plus au plus).
   - Correction : ôter de cette phrase les montants et le nombre au-delà (« Dernière facture R4M8TC2VQ6ZJ3HNB-000019 · facture de décembre 2027 · prélèvement prévu le 15/01/2028 »), ou faire ajouter un cas de décembre par qui tient le plan. Puis recapturer les 2 pages.

## 6. Défauts non bloquants (dix au plus)

1. **Porte, section C (faux positifs WBa-C11 et WBb-C8)** : dans `doit_disparaitre`, remplacer « 30,00 € » par « 6 × 5,00 € 30,00 € », comme le propose la coordination, puis relancer la porte entière.
2. **Textes** :
   - le `<title>` de `N24.1-abonnement-formule-propre.html` vaut encore « Abonnement : formule propre » ;
   - SP1 dit « vous payez vos commissions à Stripe », ambigu à côté de la commission de PILIQI.
3. **Anciennes lignes de bande** avec d'anciens montants (257,00 / 303,08 €, « dont 3 compris », 10 × 5,00 €) : N24.1 en retard et paiement échoué, N24.3, E24.1, E24.2, E24.8, EM24.11, EM24.15, C19 et C20 de WBf, et le chapeau de `images-module-23/index.html`.
4. **N24.12-a-faire-nombre-de-factures (hors lot)** : il dit « 16 factures sur les 20 ce mois-ci » pour une société payée à l'année.
5. **K7Q2XD9M4PTH8WRC-000012** : « Payée » sur N25.4, « Prélèvement prévu » sur N25.16 vue du mois. Il manque une date d'écran qui rende les deux cohérents.
6. **N11.1-tenue-sortie-du-micro** : deux boutons, « Ajouter cette fonction » et « Changer vos fonctions et vos options ». `regime-micro-et-reel.md` l. 29 ne nomme que le premier.
7. **Deux balisages de la bulle « i »** : `button.fi-bulle[data-t]` et `details.bulle-i`. Le texte est le même partout.
8. **Icônes vides** : `span.fenetre__icone` vide dans l'en-tête des deux fenêtres N23.6, et deux cartes « À faire » de N24.8 (Banque, Paiement en ligne) sans icône.
9. **E23.7 choix, sombre 390** : le tableau des parts de la fenêtre « Affecter une opération » déborde à droite (colonnes « Document » et « Montant » coupées).
10. **Section G** : `N25.7-a-traiter-gestes-a-approuver` n'a pas l'onglet « Commissions », et l'état de la maquette cliquable doit encore ôter N5.13 (`decisions.json`, `_reliure.json`, `_global.json`).
