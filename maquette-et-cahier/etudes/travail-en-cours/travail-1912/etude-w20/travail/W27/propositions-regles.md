# Lot W27 · Propositions de règles qui restent après l'annulation de l'option « Caisse »

L'éditeur a retiré l'option payante de la caisse (commit e1a783f2, 22/12) : la caisse reste comprise dans le forfait de tout établissement. Les propositions W27 sur l'option (prix, proposition à la validation, établissement sans caisse, périodes de caisse, vocabulaire) sont retirées, gardées pour mémoire dans `retires/`. Restent ces quatre corrections, qui ne dépendent pas de l'option. Règles sous `/home/user/piliqiediteur/.claude/rules/` au commit e1a783f2, lues seulement ; chaque changement donne la ligne, son texte actuel entier et son texte nouveau entier. Le même contenu est dans `propositions-regles.json` ; la copie appliquée est dans `archi/regles-apres/`.

| Fichier | Lignes | Caractères avant | Caractères après |
|---|---|---|---|
| `administration-de-l-editeur.md` | 98 | 31091 | 31091 |
| `caisse-et-clotures.md` | 120 | 29170 | 29177 |
| `facture-electronique.md` | 124 | 35365 | 35516 |
| `lois-a-relire.md` | 202 | 37230 | 37475 |

## `administration-de-l-editeur.md` · ligne 32

Actuel :

```text
  - Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » d'une autre société et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Elle part de la formule de la société, dont elle garde les fonctions, et fixe, datés, son prix mensuel HT, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; elle prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retirée, la société suit la formule dont elle part, aux prix du jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire choisit une des quatre formules dans « Changer votre formule et vos options », elle prend fin le jour où ce changement prend effet ; la fiche de l'éditeur la montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrite et dans « Factures de PILIQI » ; la page « Abonnement » de sa société la montre avec ses prix, et « Changer votre formule et vos options » la montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; la quitter pour une des quatre formules est une baisse, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 490 en plus (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Une formule propre à une société (voir « Abonnements · formules ») porte l'identifiant de cette société ; la page publique, l'écran « Changer votre formule et vos options » d'une autre société et la facturation des autres sociétés ne la lisent jamais, par un filtre explicite et testé ; elle ne se lit que dans l'espace de sa société et dans la fiche de l'éditeur (décision de Claude, option recommandée). Elle part de la formule de la société, dont elle garde les fonctions, et fixe, datés, son prix mensuel HT, ses factures comprises par mois, le prix de la facture au-delà et ceux des options ; elle prend effet à la date que dit le devis accepté, sans l'annonce de trois mois d'un changement de prix ; une hausse de ses prix sans nouveau devis accepté, et son retrait par l'éditeur, suivent « Changement de prix » (voir « Abonnements ») ; retirée, la société suit la formule dont elle part, aux prix du jour, avec ses options et au plus 480 factures en plus ; quand le propriétaire choisit une des quatre formules dans « Changer votre formule et vos options », elle prend fin le jour où ce changement prend effet ; la fiche de l'éditeur la montre sans ses prix, qui se lisent dans le geste à deux qui l'a écrite et dans « Factures de PILIQI » ; la page « Abonnement » de sa société la montre avec ses prix, et « Changer votre formule et vos options » la montre en tête, son nombre de factures et son paiement, chaque mois ou à l'année, que dit le devis, ne changeant que par un nouveau devis, demandé par « Demander un devis » avec le même sujet ; la quitter pour une des quatre formules est une baisse, qui prend effet le 1er du mois suivant, ou à la fin de l'année payée, la société y choisissant son nombre de factures, au plus 480 en plus (décision de Claude, option recommandée).
```

Raison : Le commit 78026949 met les factures en plus à 480 au plus (500 factures par mois, `abonnements-formules.md` l. 33) ; cette ligne disait encore 490 (critique indépendante, constat 1).

## `facture-electronique.md` · ligne 100

Actuel :

```text
  - Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées. Les factures émises avant la connexion se transmettent par un bouton ; une société connectée après la date de son obligation rattrape aussi les périodes d'e-reporting dues depuis cette date, et rien avant : l'onglet « À rattraper » les montre « En retard », et « Tout rattraper » les transmet (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Les ventes aux particuliers sont déclarées par journée ayant des opérations, à la date de chaque vente, et les paiements par jour d'encaissement, jamais d'après le contenu d'une clôture (décision de Claude, option recommandée) ; elles sont suivies jusqu'à l'accusé de réception, journées manquées rattrapées. Les factures émises avant la connexion se transmettent par un bouton ; une société connectée après la date de son obligation rattrape aussi les périodes d'e-reporting dues depuis cette date, et rien avant : l'onglet « À rattraper » les montre « En retard », et « Tout rattraper » les transmet (décision de Claude, option recommandée).
```

Raison : Les fiches de la DGFiP « e-reporting, données de transaction » et « données de paiement » (impots.gouv.fr, août 2026 ; CGI, art. 290 et 290 A) demandent des données additionnées par jour de vente et par jour d'encaissement, sans lien avec une clôture de caisse ; la clôture du jour sert à les recouper (étude de droit W27, point 5, R7). Indépendant de l'option retirée.

## `caisse-et-clotures.md` · ligne 52

Actuel :

```text
      - ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux (à Saint-Martin, par taux de TGCA), puis leur net, qui est la base de l'e-reporting, moins les lignes qu'il ne reçoit pas (lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ventes d'un établissement hors des territoires de la TVA), qui restent dans la clôture ;
```

Nouveau :

```text
      - ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux (à Saint-Martin, par taux de TGCA), puis leur net, que l'e-reporting de la journée recoupe, moins les lignes qu'il ne reçoit pas (lignes exonérées par un motif hors de la facture électronique et de l'e-reporting, ventes d'un établissement hors des territoires de la TVA), qui restent dans la clôture ;
```

Raison : Avec `facture-electronique.md` l. 100 ci-dessus, le net de la clôture recoupe l'e-reporting de la journée, il n'en est pas la base (critique indépendante, constat 3).

## `lois-a-relire.md` · ligne 64

Actuel :

```text
- **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073). Règles : `caisse-et-clotures.md`, « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.
```

Nouveau :

```text
- **S073** (source non officielle) · CIBS, L. 216-40, et CGI, art. 1770 duodecies, dans leur version au 01/01/2027, loi n° 2026-534 du 25/06/2026 et son décret d'application (JO), BOI-TVA-DECLA-30-10-30 et BOI-LETTRE-000242 : l'attestation individuelle de l'éditeur vaut-elle encore après le 31/12/2026, ou seul le certificat d'un organisme accrédité ? Jusqu'au 31/12/2026, elle est confirmée (loi n° 2026-103, art. 125 ; ACTU-2026-00073). L. 216-40 est le numéro de l'ordonnance n° 2026-671 ; l'art. 286 du CGI reste en vigueur (ordonnance n° 2025-1247, art. 15 ; BOI-RES-TVA-000253, § 2.1 et 2.3) ; l'art. 1770 duodecies réécrit et le LPF, L. 80 O, ne nomment que le « certificat ». Règles : `caisse-et-clotures.md`, « Une attestation de l'éditeur par établissement » et « Les données archivées de la caisse ». Aussi L26. Sans attestation dans le texte lu, l'éditeur choisit entre un certificat (NF 525 ou équivalent) et dire aux sociétés que PILIQI ne couvre plus cette preuve.
```

Raison : Ce que l'étude de droit du lot a lu le 22/12/2026 ; la question reste ouverte. Indépendant de l'option retirée.
