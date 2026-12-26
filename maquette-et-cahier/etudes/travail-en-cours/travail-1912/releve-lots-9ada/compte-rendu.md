# Relevé des lots — compte rendu (19/12/2026)

Plan relevé : `maquette-et-cahier/cahier/5-plan-de-construction.md` (466 541 → 701 512 octets). Plan d'avant : `releve-lots/5-plan-de-construction.avant-releve.md`. Règles lues au commit b5f4453d. Rien d'autre n'a été écrit hors de `releve-lots/` ; aucun commit.

## Lots

- **Ajoutés** (L89 à L110 ; le numéro ne dit pas la place, que 3.1 donne) :
  - socle : L89 faketime aux changements d'heure et d'année (après L02) ; L90 formule de la société et garde des fonctions (après L08) ; L91 tables de totaux et vérification de chaque nuit, L92 compteurs des listes (après L12) ;
  - ventes : L94 éco-contribution et copie privée, L95 garantie légale de conformité, L96 déclinaisons et remise de fidélité (après L24) ; L97 devis signé hors de l'établissement et rétractation, L98 factures répétées et bon de livraison, L93 commandes aux fournisseurs (après L27, dans cet ordre) ; L99 réservation non honorée (après L31) ;
  - espace de la société : L100 barème kilométrique et notes de frais (après L34) ; L101 rapports exportables (après L36) ;
  - occasion : L106 métaux précieux et fiche individuelle de police (après L44) ;
  - nouvelle phase 3.8 bis, entre les cabinets et la production : L102 comptabilité générale de la société, L103 banque et rapprochement des achats et de la banque, L104 clôture, inventaire et comptes annuels, L105 régime micro et passage au réel ;
  - éditeur et mise en production : L107 procédures à l'écran (après L84) ; L108 aide et « Écrire à l'éditeur » (après L86) ; L109 état du service, Scaleway, restauration trimestrielle, L110 site public et pages légales (après L87).
- **Réécrits** : L82 « Paiement d'une facture par un lien Stripe, sur le compte Stripe de la société » ; il attend la réponse écrite de Stripe sur la clause « France » 9.1 (S257-Q2). L83 « Abonnements : quatre formules, options, factures comptées, paiement à l'année » ; il attend Q24.4 et Q24.5.
- **Retiré** : L81 garde sa ligne, marquée « retiré (API refusée le 15/12/2026) » ; il n'est plus dans l'ordre et son numéro ne sera jamais repris.
- **Ordre** : 114 lots, soit 109 de construction et 5 campagnes. CT4 dépend maintenant de L107, et CT5 de L108 à L110.
- **L90 en attente** : il garde sa place dans le socle, mais porte la marque « Attend la réponse de l'éditeur » (écart 1).
- **Écrans à dessiner**, nommés dans leur lot :
  - la connexion du compte Stripe par Stripe Connect (L82) ;
  - la sortie du micro (L105, lot W7 en cours d'étude) ;
  - en plus, les pages légales (L110), qui n'ont pas d'image.

## Sections non rangées

Aucune : les 1 385 sections des 52 fichiers sont toutes rangées.

- Une section est un titre de thème ou une puce de tête (`sections.py`).
- Trois puces trop larges sont découpées en sous-puces : `ecrans.md` §23 et §38, `outillage.md` §20. Sans ce découpage, le faketime et « Aide et contact » n'auraient pas de section à eux.
- Il y a 52 fichiers de règles, pas 53 : `CLAUDE.md`, la feuille de route et 50 fichiers de `.claude/rules/` hors `laravel-boost/`.
- Les sous-puces plus profondes vont avec leur section. Leur lot exact se lit dans le texte du lot.

## Écarts entre les règles et le plan (4.3 ; option a appliquée au plan, sauf à l'écart 1)

1. La garde des formules était dans L83, alors que chaque lot d'une fonction gardée en a besoin avant. Or `abonnements.md` et l'étape 12 de la feuille de route font attendre le code de l'abonnement jusqu'à l'accord écrit sur Q24.4 et Q24.5. La parenthèse de `abonnements.md` cite une « décision de l'éditeur du 19/12/2026 » à côté de S104.
   - **a, recommandée mais non appliquée**, parce qu'elle contredirait une décision écrite : L90 installe la formule et la garde dans le socle, sans attendre ; la question reste ouverte pour l'éditeur.
   - **b, appliquée d'ici sa réponse** : L90 garde sa place dans l'ordre et attend avec L83 ; chaque lot code sa fonction sans garde, et L90, quand il se code, pose la garde de chaque fonction déjà faite.
2. Les factures comptées et les cumuls du micro ne s'écrivaient nulle part. **a** : L21, L22 et L40 les écrivent dans la transaction, en tables de totaux.
3. Les comptes du forfait n'avaient pas d'histoire de leurs états. **a** : L04 et L12 datent chaque état d'un compte.
4. L79 effaçait avant que L80 crée la fonction des effacements. **a** : L05 installe cette fonction.
5. La fiche de transfert de L78 est refusée par `achats-et-stock.md` (Q19.2 bis). **a** : pas de fiche de transfert.
6. La banque de la société était rangée dans L57, qui est la banque du cabinet. **a** : L103 crée `comptes_bancaires_societe` et `operations_bancaires` ; `connexions_bancaires` ne se crée pas, car l'agrégateur bancaire est encore une question ouverte (Q23.6).
7. Les rapports exportables étaient dans L36. **a** : L101 (S260).
8. Le site public et les pages légales n'avaient pas de lot. **a** : L110.
9. Les procédures de l'éditeur étaient dans L84. **a** : L107.
10. L82 dépendait de L81 et L83 de L82. **a** : ces deux dépendances sont retirées.
11. Deux titres de `lois-a-relire.md` sont dépassés : « lot à créer » et « L82 · Intégrations externes ». **a** : les renommer « L102 · … » et « L82 · Paiement d'une facture par un lien Stripe » au prochain lot qui touche ce fichier. Le relevé ne touche pas aux règles.
12. La consigne dit 53 fichiers ; il y en a 52. **a** : 52, sans en inventer un 53e.
13. Les notes de frais (S82) étaient marquées en L34 sans y être écrites. **a** : L100.
14. L'ancien tableau 4.4 ne citait que 22 fichiers. **a** : le nouveau 4.1 couvre tout.
15. La fiche de police et le registre des métaux sont tenus hors de PILIQI selon `activites-et-limites.md`. **a** : L106 ne code que leur mention, à la case de l'activité et dans l'aide ; b : les tenir dans PILIQI, après une règle de l'éditeur.
16. L'adresse de collecte est un « lot à part », dont le service est encore soumis à l'éditeur. **a** : pas de nouveau lot ; L56 garde l'attente.
17. La « Trésorerie » (L36) a besoin du solde de la banque, qui vient de L103, plus tard. **a** : L36 code la page sans ce solde, et L103 l'ajoute avec « Semaines à venir ».
18. La rétractation était dans L25. **a** : elle passe dans L97, placé après L27.
19. Partie 5 : S92 passe en L92, S82 en L100 et S112 en L101.
20. État des services extérieurs dans 5.9 :
    - Q23.1 est close (Stripe) ;
    - Q23.8, Q23.12 et Q22.1 sont sans objet (refusées) ;
    - Q23.6, Q23.7 et Q23.9 à Q23.11 restent ouvertes, et aucun lot ne les code.
21. Le « Q24.1 ouverte » de l'ancien 4.5 est dépassé. **a** : 4.8 dit que Q24.1 est close.
22. La piste de l'éditeur « à l'année, compter les factures sur l'année » (S097) est encore ouverte. **a** : L83 compte par mois civil, comme la règle l'écrit, sans trancher.
23. CT2 se disait « après les étapes 2, 3 et 5 », mais L102 à L105 (étape 5, comptabilité de la société) viennent après les cabinets, donc après CT2. **a** : CT2 teste l'étape 5 de L35 et L37, et CT3 teste L102 à L105. CT1, CT2 et CT3 couvrent désormais « les lots d'avant elle dans l'ordre de 3.1 » au lieu de « L01 à L33 / L41 / L80 ».

Plages de lots revues : 3.2 ajoute L93, L96 et L98 aux écarts 3 (PU HT en millionièmes) et 4 (lignes de brouillon) ; § 31 de 4.6 ajoute L89 et L109. Les autres plages (« L21 à L25 », « L30 à L33 ») désignent des lots par leur numéro, et restent justes.

Constat supplémentaire : 296 sections avaient des renvois vers des lots plus tôt dans l'ordre. Ces renvois sont devenus « S'appuie sur », une colonne de 4.1, et le lot rangé est bien le premier qui code la section.

Neuf éléments de `lois-a-relire.md` visent une règle qu'un lot plus tôt code aussi. Ils sont listés sous le tableau 4.4 :
- S075 (L22), S286 (L08), S024 (L29), S034 (L16), S092 (L34), S087 (L11), S088 (L42) ;
- S082 (L37 et L102), S276 (L110).

Chaque phrase citée par `lois-a-relire.md` a été retrouvée mot pour mot dans sa règle.

Ils se relisent au premier lot qui code la phrase visée. Le découpage par section ne permet pas de trancher entre ces lots.

## Questions ouvertes nommées

31 lots portent la puce « Questions ouvertes (relevé des lots) », et le tableau 4.4 donne leurs sections. Les principales :
- L82 : S257-Q1 à Q4 et S257-Q6 ;
- L83 : Q24.2 à Q24.6, Q24.13, S096, S097, S103, S133, S135, S136, S138 et S253 ;
- L107 : Q25.7, Q25.10 et S257-Q5 ;
- L102 à L105 et L10 : S067 et S068 ;
- L109 : S264 ;
- L101 : S260.

Aucune de ces questions n'est tranchée par le relevé.

## Contrôle (`controle.txt`)

Résultat : 26 vérifications, toutes « ok ».
- Les 1 385 sections sont rangées une seule fois, chacune dans un lot de l'ordre.
- Les renvois viennent plus loin dans l'ordre, et les appuis plus tôt.
- Les 52 numéros de lots cités par les règles existent tous au plan.
- Les numéros L01 à L110 se suivent sans trou ni double. Les titres de L01 à L88 n'ont pas changé, hors L81 à L83. L81 est marqué retiré et sorti de l'ordre.
- L'ordre, le compte, les phases et la place des lots dans la partie 3 concordent.
- Aucune nouvelle « Dépend de » ne vient après son lot.
- Chaque lot ajouté a tous les champs du format et code au moins une section.
- Les questions sont nommées dans 4.4 et dans le texte des lots.
- Le tableau 4.2 est complet, et il ne reste aucune marque de travail.

Le contrôle a été vérifié sur un plan altéré exprès (une ligne retirée, un titre renuméroté) : il échoue bien.

## Changements de la maquette qui ne viennent pas du relevé

- `en-cours/images-module-23/LISEZMOI.md` a été modifié à 19:12, ainsi que des pages de N23.x à 19:17, par une autre session (lots W7 et W8 de l'étude). Ces pages étaient en train de changer pendant le relevé :
  - se retirent : N23.2, les fenêtres de N23.6, et les pages de N23.1 « poste reconnu », « société suspendue » et « versements » ;
  - les remplacent : des pages de N23.8, N23.11 et N23.12.
  - L82 le dit dans « Écrans » et doit relire sa liste quand ces lots seront acceptés.
- Les fichiers non suivis `en-cours/essai-factures-recues/` datent du 13/12/2026.
- Le relevé n'a écrit dans la maquette que `cahier/5-plan-de-construction.md`.

## Fichiers (`releve-lots/`)

- `sections.py` : découpe les sections.
- `questions.py` : repère les questions ouvertes.
- `rangement.py` : range chaque section et donne les notes.
- `lots.md` : texte des lots ajoutés, réécrits et retiré.
- `genere.py` : écrit le plan, en lisant toujours le plan d'avant.
- `controle.py` et `controle.txt` : le contrôle et sa sortie.
- `_sections.json`, `_questions.json` et `_rangement-resolu.json` : les données produites.

Pour refaire le plan : `python3 -I -B genere.py <dépôt> <plan>`, puis `python3 -I -B controle.py <dépôt> <plan>`.
