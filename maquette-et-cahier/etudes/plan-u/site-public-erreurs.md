# Site public : erreurs des contrôles (étude U)

Les 13 pages de `EC/site-public/` n'entrent dans aucun lot du plan U (décision de l'éditeur du 15/12/2026, message du coordinateur). Un autre travail les redessine. L'étude ne les touche pas : elle compte seulement leurs erreurs.

`tout.py` contrôle ces pages à part. Les résultats sont dans `controles/resultats/<date>/site-public/`. Les contrôles « personnes » et « dossiers » ne s'y appliquent pas (`controles/LISEZMOI.md`, « Site public »).

## Comptes

| Contrôle | U0 (14/12/2026) | Première porte hors lot (15/12/2026, nuit) | Seconde porte hors lot (15/12/2026, 01 h 11) |
|---|---:|---:|---:|
| documents | 0 | 0 | 0 |
| compteurs | 0 | 0 | 0 |
| calculs | 0 | 0 | 0 |
| ordre | 0 | 0 | 0 |
| etats | 0 | 0 | 0 |
| identifiants | 0 | 0 | 0 |
| dates | 13 | 13 | 1 |
| **en tout** | **13** | **13** | **1** |

U0 : `controles/resultats/2026-12-14-U0/site-public/`. Portes : `controles/resultats/porte-hors-lot/site-public/` (la seconde a remplacé la première). Une porte lit le dossier de travail, où l'autre travail change les pages. Entre les deux portes, il a corrigé le pied commun des 13 pages (« Texte à jour au 03/12/2027 »), et son `LISEZMOI.md` du site public le dit. Il reste une erreur, voir « État à la seconde porte ».

## Les 13 erreurs (U0 et première porte)

Toutes sont du contrôle `dates`, genre « jour de référence » (`controles/LISEZMOI.md`, J09). Chaque page dit « Texte à jour au … » avec la date du jour où l'autre travail l'a écrite. Le contrôle attend le jour des images, le 03/12/2027. Sa source : `m01.js` (jourAncre : 03/12/2027) et SP12 (« État au 03/12/2027 »).

L'identifiant d'une erreur vient du texte de l'écran. Il change donc chaque fois que la date de la page change. Les deux colonnes donnent l'identifiant à U0 (« 14/12/2026 » à l'écran) et à la première porte (« 15/12/2026 » à l'écran). La page et le genre, eux, ne changent pas.

| Page | Id à U0 | Id à la première porte | Ce qu'il faut corriger |
|---|---|---|---|
| SP1-accueil.html | DAT-fe8362 | DAT-64ed63 | « Texte à jour au 15/12/2026 » → « Texte à jour au 03/12/2027 » |
| SP2-ce-que-fait-piliqi.html | DAT-eaef41 | DAT-338705 | idem |
| SP3-facture-electronique.html | DAT-c9b72b | DAT-b88b38 | idem |
| SP4-caisse-securisee.html | DAT-74adf8 | DAT-ef0f9a | idem |
| SP5-pour-votre-activite.html | DAT-7ce166 | DAT-3ffd23 | idem |
| SP6-cabinets.html | DAT-c5b326 | DAT-98f20a | idem |
| SP7-securite-et-donnees.html | DAT-cb8819 | DAT-7f2eac | idem |
| SP8-abonnements.html | DAT-1a1edb | DAT-10badd | idem |
| SP9-commencer.html | DAT-ffb521 | DAT-fe2e6d | idem |
| SP10-aide-et-contact.html | DAT-b15eb3 | DAT-f7c92e | idem |
| SP11-demonstration.html | DAT-13702f | DAT-970176 | idem |
| SP12-etat-du-service.html | DAT-a060bb | DAT-dc48a4 | idem |
| SP13-avec-votre-comptable.html | DAT-bd2bf4 | DAT-4fe329 | idem |

Une seule correction suffit pour les 13 : la date de « Texte à jour au » suit le jour des images, comme « État au 03/12/2027 » de SP12.

Point douteux : « Texte à jour au » peut vouloir dire le jour réel où le texte a été relu, et non le jour fictif des images. Si l'éditeur le veut ainsi, ce n'est plus une erreur, et le contrôle J09 se retire (le LISEZMOI le dit alors). L'étude ne tranche pas : c'est le travail du site public.

## État à la seconde porte

Une seule erreur reste :

| Page | Id | Ce qu'il faut corriger |
|---|---|---|
| SP1-accueil.html | DAT-64ed63 | dans le haut de la page, sous « Inscrire ma société » (`<p class="date">`) : « Texte à jour au 15/12/2026. » → « Texte à jour au 03/12/2027. » |

Le pied commun de SP1 dit déjà « Texte à jour au 03/12/2027 ». C'est la seconde date de la page qui reste.

## Proposition QL9 et contrôle J09

Un autre travail propose une ligne de données fixes pour l'aide publique (commit `ad7536a5`, `etudes/logiciels-comparables/regles/donnees-fixes.md` l. 18, QL9) : SP15 « Émettre les factures répétées », « texte à jour au 14/12/2026, comme SP10 ». Or SP10 dit maintenant « Texte à jour au 03/12/2027 », et le contrôle J09 attend le 03/12/2027 sur toute page du site public. Si SP15 se dessine avec « 14/12/2026 », J09 compte une erreur de plus. Il faut écrire « 03/12/2027 » dans cette ligne avant de la numéroter (elle viendrait après la l. 172 des données fixes), ou retirer J09 si l'éditeur veut le jour réel du texte (point douteux plus haut).

## Autres points vus, hors contrôles

Aucun contrôle ne cherche l'API, les connecteurs ou le prestataire de paiement. Une lecture du texte des 13 pages (dossier de travail du 15/12/2026) montre qu'elles suivent déjà les décisions du 15/12/2026 :

- Stripe est nommé (SP1, SP2, SP8, SP10) : paiement par carte bancaire, Apple Pay et Google Pay compris, sur le compte Stripe de la société, dans la formule Complète seule (`integrations-et-paiement-en-ligne.md` l. 17 à l. 19 ; `abonnements.md` l. 34).
- SP8 dit « aucune API dans aucune formule ». Aucune page ne parle de webhook, de connecteur, ni de lecture automatique des pièces.
- SP2 ne parle pas du transfert de marchandises entre établissements (`achats-et-stock.md` l. 118).
- Aucun « PayPal » ni « Depuis ma banque ».

Rien de plus à corriger sur ces points.
