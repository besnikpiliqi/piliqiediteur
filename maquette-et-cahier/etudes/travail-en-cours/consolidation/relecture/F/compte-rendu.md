# Relecture du groupe F : compte rendu

Fichiers relus : prix-et-tva.md, tva-sur-la-marge.md, prix-et-tva-des-achats.md, achats-et-stock.md, paiements-et-avoirs.md, demandes-repetees.md, catalogue.md, documents-de-vente.md, devis.md, hebergement-chantiers-location.md et territoires-et-ventes-hors-de-france.md. J'ai relu chaque ligne réécrite, supprimée, déplacée ou ajoutée, contre l'ancienne ligne, l'élément S et le point d'origine (G1, G5, H2).

## Vérificateur

Résultat sur les 11 fichiers : **0 erreur**. Le dernier passage sur tous les journaux donne aussi 0 erreur. Pendant ma relecture, la seule ERREUR venait de `api-et-webhooks.md` (groupe B, front matter changé) ; ce groupe l'a corrigée depuis.
- Trois alertes restent, jugées :
  - S251 dans demandes-repetees.md et S248 dans paiements-et-avoirs.md sont appliqués hors de leur `ou`. Ils tiennent : la décision du 15/12/2026 (Stripe accepté, carte seule) remplace ces lignes.
  - S247 « n'est appliqué nulle part » dans paiements-et-avoirs.md. La synthèse s'est trompée de cible : G5-9 vise `integrations-et-paiement-en-ligne.md` l. 37, pas paiements-et-avoirs.md. Le groupe B l'a déjà appliqué (`integrations-et-paiement-en-ligne.md`, « pas avant le huitième jour »). Dans paiements-et-avoirs.md, la ligne « Un devis signé hors de l'établissement » portait déjà l'exception. Rien à changer.

Tailles (wc -m), toutes sous 40 000 :
- prix-et-tva.md : 35 554 ;
- tva-sur-la-marge.md : 8 432 ;
- achats-et-stock.md : 36 344 ;
- catalogue.md : 31 955 ;
- documents-de-vente.md : 32 784 ;
- paiements-et-avoirs.md : 22 831 ;
- hebergement-chantiers-location.md : 27 116.

## Fautes corrigées

1. **prix-et-tva.md, « le barème ne donne jamais un prix sous le seuil »** (ligne inchangée, devenue réécrite, S038).
   - Avant : « sans « Arrondir », ou quand la formule laisse le prix tel quel, un prix sous le seuil devient le seuil ».
   - Après : « sans « Arrondir », ou quand la formule donnerait 0 € ou moins (ci-dessus, « Quand la formule donnerait 0 € »), un prix sous le seuil devient le seuil ». La mention « (décision de Claude, option recommandée, 19/12/2026, S038) » est à la fin de la ligne.
   - Pourquoi : « tel quel » renvoyait à l'ancienne règle « reste tel quel », que S038 a retirée.

2. **prix-et-tva.md, « En Guadeloupe, en Martinique et à La Réunion, du 01/03/2025 »** (S018).
   - Avant : « sa vente prend alors ce motif d'exonération daté ».
   - Après : « sa vente, hors une ligne « Sur place » d'un établissement « Restauration », prestation de services que l'exonération ne vise pas (BOI-TVA-GEO-20-20, § 70), prend alors ce motif ».
   - Pourquoi : BOI-TVA-GEO-20-20, § 70 (version du 02/09/2026, relue le 19/12/2026) n'exonère que des biens : importations, ventes de produits de fabrication locale et livraison en l'état de biens importés (CGI, art. 295, 1, 5°, a à c).
   - Une ligne « Sur place » est une prestation de services. C'est la même borne que « le pain et le riz à emporter » de S016.

3. **paiements-et-avoirs.md, « À distance, le client paie une facture émise »** (mention).
   - Avant : « moyens réduits à la carte par la décision du 15/12/2026 ». Cela se lit comme une décision de l'éditeur.
   - Après : « carte seule : QP2, décision de Claude, option recommandée, 15/12/2026 ».
   - Pourquoi : c'est la mention de la source (`integrations-et-paiement-en-ligne.md`, « Moyens (QP2 »).

4. **documents-de-vente.md, « Un brouillon n'est pas une vente »** (H2).
   - Avant : « il ne se compte que dans « À émettre » ».
   - Après : « il ne se compte que dans « À émettre » et, comme tout brouillon, dans les lignes d'attente du tableau de bord (`tableau-de-bord.md`, « un brouillon (facture, devis, facture d'achat ») ».
   - Pourquoi : le texte ôtait les brouillons de l'« À faire » et de l'« À surveiller », où `tableau-de-bord.md` les fait entrer dès leur création, avec leur nombre. H2 ne vise que les ventes. La correction renvoie à une règle qui existe et n'en ajoute aucune.

5. **catalogue.md, « La forme « OCC- » »** (S261).
   - Avant : l'exemple « OCC-2027-000045 ».
   - Après : « OCC-000045 ».
   - Pourquoi : le numéro d'ordre du livre de police suit les précédents, propre à l'établissement, sans année (`livre-de-police-et-occasion.md`, « chaque objet reçoit un numéro d'ordre »). La règle de S261 (« suivie du numéro d'ordre ») prime sur son exemple. Les six chiffres sont ceux de l'exemple de S261.

6. **hebergement-chantiers-location.md, « pour une formule à prix unique (chambre et petit-déjeuner »** (ligne inchangée, devenue réécrite, S011).
   - Avant : « en Corse, c'est le HT de sa ligne d'hébergement ».
   - Après : « en Corse, et pour un hébergement dont la nuitée est exonérée (ci-dessous, « Une formule à prix unique d'un hébergement »), c'est le HT de sa ligne d'hébergement », et la mention S011 à la fin.
   - Pourquoi : la ligne ajoutée par S011 fait prendre à la taxe de séjour le HT de la ligne d'hébergement exonérée. Lue seule, la l. 30 appliquait encore le prorata des prix à la carte : les deux lignes se contredisaient.

Les journaux sont tenus à jour :
- prix-et-tva.md, ancienne l. 34, devenue réécrite (S038) ;
- hebergement-chantiers-location.md, ancienne l. 30, devenue réécrite (S011) ;
- paiements-et-avoirs.md l. 34 et catalogue.md l. 71, avec une note dans `disparait`. Les fichiers d'avant mes corrections sont gardés dans `relecture/F/*.avant`.

## Fautes signalées dans d'autres groupes

- **api-et-webhooks.md (groupe B)** : le front matter avait perdu `app/Http/Resources/**` et `Webhook`, contre S250 (« Le fichier garde ses `paths` »). Il est remis depuis ; je le cite pour mémoire.
- **livre-de-police-et-occasion.md, « Un objet volé, perdu ou détruit »** : « aucun comptage ni aucun transfert ne le vise » garde un reste du transfert retiré (S003).
  - Correction proposée : « aucun comptage ne le vise ».
  - La phrase reste vraie, donc le risque est faible.
- **CLAUDE.md, rappel « Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois »** : on peut y ajouter `tva-sur-la-marge.md` (« Calcul : la ligne se calcule une seule fois »), comme au rappel des centimes. Facultatif.

## Questions à l'éditeur

1. **Motifs d'exonération des DOM** (S016, le pain et le riz à emporter ; S018, les produits de première nécessité).
   - Le problème :
     - ces deux exonérations s'appliquent par produit, sans geste ;
     - or `prix-et-tva.md`, « La liste ne s'ouvre qu'aux motifs », ne montre que les motifs que la société a déclarés, et « Premiers motifs » ne les contient pas ;
     - de plus, `charges-et-tva.md` calcule le prorata d'après ce que dit chaque motif (avec ou sans droit à déduction), et BOI-TVA-GEO-20-20, § 3 admet la déduction pour ces exonérations.
   - Option a (recommandée) :
     - ces deux motifs entrent dans « Premiers motifs », avec leur article et « ouvre droit à déduction » (BOI-TVA-GEO-20-20, § 3) ;
     - ils s'appliquent d'office dans un établissement de Guadeloupe, de Martinique ou de La Réunion, sans déclaration de la société, sur une ligne de livraison de biens (jamais « Sur place ») ;
     - le pain et le riz se reconnaissent, comme les produits de S018, par une case de leur fiche.
   - Option b : la société les déclare comme tout motif ; tant qu'elle ne l'a pas fait, la vente de ces produits est refusée.
   - Ce que l'option a change :
     - « La liste ne s'ouvre qu'aux motifs » gagne une exception ;
     - « Premiers motifs » gagne deux motifs ;
     - la ligne Guadeloupe, Martinique et La Réunion de « Restauration » et la ligne de S018 disent « d'office » ;
     - dans le prorata de `charges-et-tva.md`, ces ventes comptent au numérateur comme au dénominateur, comme toute vente dont le motif ouvre droit à déduction.
2. **Seconde moitié de S003** (`achats-et-stock.md`, « Transfert entre établissements »).
   - Le problème : la proposition « un établissement qui reçoit des marchandises d'un autre les enregistre par une facture d'achat ou son inventaire d'ouverture » contredit `catalogue.md`, « Le SIREN de la société elle-même est refusé » : une opération entre établissements n'est pas un achat.
   - Option a (recommandée) : ne rien écrire de plus que « aucun transfert ». C'est le texte du rédacteur.
   - Option b : ajouter seulement « ou, avant sa première vente, par son inventaire d'ouverture ».
   - Ce que l'option a change : rien. Un établissement ne reçoit des marchandises que par ses propres achats.
3. **Liste « À émettre »** (H2).
   - Le problème : les règles ne la décrivent que pour les brouillons d'un modèle répété ou d'un contrat de location (`documents-de-vente.md`, « la liste « À émettre » de l'établissement émet » ; `hebergement-chantiers-location.md`). Or H2 y compte tout brouillon.
   - Option a (recommandée) : « À émettre » montre tout brouillon de facture de l'établissement, saisi à la main compris, avec le même geste d'émission.
   - Option b : « À émettre » garde les seuls brouillons préparés par un modèle ou un contrat, et H2 dit « il ne se compte que dans les listes de brouillons et les lignes d'attente du tableau de bord ».
   - Ce que l'option a change : une phrase dans `documents-de-vente.md`, « Factures répétées » (la liste « À émettre » réunit tout brouillon de facture).

## Choix du rédacteur

1. Le bloc « TVA sur la marge » est sorti d'un seul tenant vers tva-sur-la-marge.md, avec les mêmes `paths` et un renvoi. **Tient.**
   - Les 28 lignes sont identiques, aucune ne se perd ni n'est en double, et l'en-tête dit que les deux fichiers forment un seul thème.
   - CLAUDE.md (nouveau) a déjà sa ligne du tableau et le rappel des centimes.
2. achats-et-stock.md n'est pas partagé (36 344 caractères). **Tient.**
3. La définition de « par cumul » laisse à part la répartition des encaissements. **Tient.** `tva-exigible-et-regimes.md` y prend un autre ordre des parts : services, puis marge, puis biens. Sans l'exception, deux règles se contrediraient. Le menu, « chaque cumul arrondi », suit S002.
4. S003 sans sa seconde moitié. **Tient** : la facture d'achat contredit le refus du SIREN de la société. La question 2 le soumet.
5. S041 sans « voir aussi la ligne sur les biens expédiés depuis la Corse ». **Tient** : cette ligne n'existe pas, puisque S010 est une loi à relire.
6. « Paiement en ligne (étape 11) » est gardé. **Tient.**
   - L'étape 11 existe encore dans la nouvelle feuille de route, avec exactement ce contenu (`feuille-de-route.md`, « 11. [ ] Paiement d'une facture émise par un lien Stripe »).
   - Les règles citent partout les étapes de la feuille de route (« étape 3 », « étape 5 », « étape 12 »), jamais les lots du plan.
   - G5-16 ne touche les lots du plan que pour en retirer L81 et réécrire L82.
7. S248, S251 et S252 sont appliqués hors de leur `ou`. **Tient** : QP1 et QP2 du 15/12/2026 remplacent le compte par établissement, la banque et PayPal. La mention de la carte seule est corrigée (faute 3).
8. S016 et S018, avec § 65 et § 67. **Tient.** Relu le 19/12/2026 :
   - § 65 : « Le pain et le riz sont exonérés de TVA en Guadeloupe, en Martinique et à La Réunion » ;
   - § 67 : du 01/03/2025 au 31/12/2027, art. 50 duodecies de l'annexe IV, III et IV ;
   - loi n° 2025-127, art. 45 (partie II.A).
   S018 est resserré aux biens (faute 2).
9. H2 ajouté. **Tient, corrigé** (faute 4 et question 3).
10. Citations converties, et la citation cassée « paiements-et-avoirs.md l. 104 » retirée. **Tient** : les ancres se retrouvent, et le vérificateur n'a aucune alerte d'ancre.

Les risques que le rédacteur a signalés :
- **« Mixte »** : levé, puisque BOI-TVA-GEO-20-20, § 3 admet la déduction. Il reste à le dire dans le motif (question 1).
- **Exemple OCC** : corrigé (faute 5).
- **Renvois « Documents de vente », « Devis… »** : ils se retrouvent, car `devis.md` se dit « la partie « Devis » de « Documents de vente » ».

## Ce que je n'ai pas pu vérifier

- **R. 2192-10 du code de la commande publique** (S263 : 30 jours, 50 jours pour un établissement public de santé). Légifrance renvoie 403. Il faut vérifier que le 50 jours est bien dans R. 2192-10 et non dans R. 2192-11. Le texte reste celui de l'élément.
- **Les articles du CIBS** que S016 et S018 laissent « relus avant le code ».
- **La forme exacte du numéro d'ordre imprimé** (zéros devant). L'exemple « OCC-000045 » reprend les six chiffres de S261.
- **La maquette**, que je n'ai pas lue : le libellé « À émettre » de H2 n'y est donc pas confronté.
- **Biens expédiés de Corse vers le continent** : la case de S041 décide désormais de leur cas (décochée pour une adresse hors de Corse, donc taux du continent). Or S010, la relecture de la loi sur ce point, attend encore dans `lois-a-relire.md`.
