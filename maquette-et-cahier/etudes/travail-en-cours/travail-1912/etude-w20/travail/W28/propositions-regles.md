# Lot W28 · Propositions de règles : l'espace du cabinet comme il faut

Base : règles au commit e1a783f2 (la caisse reste comprise dans le forfait, l'option « Caisse » est retirée par l'éditeur) ; W27 n'y ajoute plus que quatre corrections, sans ligne commune avec W28. Un cabinet n'a pas de caisse : ce lot l'écrit lui-même (`caisse-et-clotures.md` l. 16 à 19, 24, 38, 84, 115, 119 ; `comptes-et-equipe.md` l. 35 et 39 ; `tableau-de-bord.md` l. 15 ; `cabinets.md`).

Règles sous `/home/user/piliqiediteur/.claude/rules/`, lues seulement. Ces propositions s'appliquent après celles du lot W27 (`travail/W27/propositions-regles.json`) : chaque changement donne la ligne, son texte actuel entier (règles d'aujourd'hui), le texte que lui donne la proposition W27 quand W27 change aussi cette ligne, et le texte nouveau entier, qui part du texte W27 et le remplace. Aucune ligne n'est gagnée ni perdue, sauf les lignes nouvelles en fin de fichier. Le même contenu, pour un script, est dans `propositions-regles.json` ({fichier, ligne, actuel, nouveau} pour une ligne changée, avec `w27` et `remplace_w27` quand W27 change aussi la ligne ; {fichier, fin: true, nouveau} pour une ligne ajoutée, dans l'ordre où elles s'ajoutent). Les tailles sont comptées en caractères, comme `wc -m` en UTF-8, sur une copie où W27 puis W28 sont appliqués (`archi/regles-apres-w28/`).

Règle générale (fin de `cabinets.md`, « Ce que voit un cabinet ») : un cabinet ne voit nulle part une fonction qui ne lui sert pas ; sa route rend « Page introuvable. », son geste est refusé, la base refuse ses données. Ailleurs, un renvoi court.

## Bilan par fichier

| Fichier | Lignes aujourd'hui | Lignes après W27 | Lignes après W28 | Caractères aujourd'hui | Caractères après W27 | Caractères après W28 |
|---|---|---|---|---|---|---|
| `activites-et-limites.md` | 63 | 63 | 63 | 11749 | 11749 | 12093 |
| `cabinets.md` | 98 | 98 | 102 | 35963 | 35963 | 39000 |
| `caisse-et-clotures.md` | 120 | 120 | 120 | 29170 | 29177 | 30756 |
| `catalogue.md` | 106 | 106 | 106 | 31783 | 31783 | 31932 |
| `comptabilite.md` | 79 | 79 | 79 | 27939 | 27939 | 28139 |
| `comptes-et-equipe.md` | 108 | 108 | 108 | 29349 | 29349 | 30112 |
| `connexion-et-securite.md` | 84 | 84 | 84 | 25171 | 25171 | 25299 |
| `documents-de-vente.md` | 144 | 144 | 144 | 32354 | 32354 | 32790 |
| `ecrans.md` | 106 | 106 | 106 | 35190 | 35190 | 35466 |
| `equipe-du-cabinet.md` | 77 | 77 | 77 | 24882 | 24882 | 25283 |
| `inscription-et-verification.md` | 78 | 78 | 78 | 15766 | 15766 | 15943 |
| `isolation-espace-de-la-societe.md` | 73 | 73 | 73 | 25398 | 25398 | 25512 |
| `paiements-et-avoirs.md` | 91 | 91 | 91 | 22773 | 22773 | 23261 |
| `production-comptable-du-cabinet.md` | 39 | 39 | 39 | 13510 | 13510 | 14678 |
| `tableau-de-bord.md` | 91 | 91 | 91 | 26053 | 26053 | 26480 |

## `activites-et-limites.md`

### Ligne 18

Actuel :

```text
- Activités de l'établissement : six cases, proposées d'après le code d'activité de l'établissement, qui ouvrent ce que la loi demande en plus.
```

Nouveau :

```text
- Activités de l'établissement : six cases, proposées d'après le code d'activité de l'établissement, qui ouvrent ce que la loi demande en plus. Un établissement d'un cabinet d'expertise comptable n'en a aucune : ni l'inscription ni la création d'un établissement ne les montrent, et la base refuse toute activité dans une société de ce type (décision de Claude, option recommandée).
```

Raison : QW28-2, option a : aucune des six cases n'a de lien avec la profession ; une activité commerciale n'y est qu'accessoire et encadrée (ordonnance n° 45-2138, art. 22).

### Ligne 34

Actuel :

```text
  - Ce qu'a tout établissement, sans case (décision de Claude, option recommandée) :
```

Nouveau :

```text
  - Ce qu'a tout établissement, sans case, hors ce que n'a jamais un cabinet (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée) :
```

Raison : Renvoi à la liste fermée (postes reconnus, caisse, fidélité…).

## `cabinets.md`

### Ligne 24

Actuel :

```text
  - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), avec les activités qu'il y coche (aucune en général), et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée).
```

Nouveau :

```text
  - Établissement et honoraires : comme toute société, un cabinet naît avec au moins un établissement (son siège, et ses bureaux s'il en a plusieurs), sans aucune activité, et y facture ses honoraires avec le même moteur que toute vente de PILIQI (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique par sa plateforme agréée), sans caisse ni rien de ce que lui retire « Ce que voit un cabinet », ci-dessous (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : Un cabinet n'a aucune activité (QW28-2, option a), pas de caisse (QW28-6, option a) et ne voit que ce qui lui sert (demande de l'éditeur).

### Ligne 25

Actuel :

```text
    - Y vendent son propriétaire, là où il coche « Je vends moi-même ici », et les membres du cabinet à qui il y coche les autorisations de vente ; aucun compte d'un cabinet ne vend jamais chez un client.
```

Nouveau :

```text
    - Y facturent son propriétaire, là où il coche « Je facture moi-même ici », et les membres du cabinet à qui il y coche l'autorisation « Facturer », sans caisse personnelle (voir « Comptes et équipe ») ; aucun compte d'un cabinet ne vend jamais chez un client (noms : décision de Claude, option recommandée).
```

Raison : Un cabinet facture, il ne vend pas au comptoir : la case et l'autorisation disent ce qu'elles font (QW28-4, option a) ; sans caisse, pas de caisse personnelle (QW28-6).

### Ligne 26

Actuel :

```text
    - La fiche client de son établissement se crée depuis la lettre de mission du dossier, avec l'identité du client (dénomination, SIREN, adresse) lue dans le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI.
```

Nouveau :

```text
    - La fiche client de son établissement se crée depuis la lettre de mission du dossier, avec l'identité du client (dénomination, SIREN, adresse) lue dans le dossier et, pour un client lié, dans son identité légale, ou se tape pour un client qui n'est pas sur PILIQI. Dans un établissement du cabinet, « Nouveau client » propose d'abord « Depuis un dossier », la saisie à la main restant possible (décision de Claude, option recommandée).
```

Raison : La fiche naît du dossier, depuis sa lettre de mission : l'écran le dit en premier ; un client qui n'est pas sur PILIQI se tape encore (étude des besoins W28 ; critique, constat 8).

### Ligne nouvelle 99 (fin du fichier)

Nouveau :

```text
- Ce que voit un cabinet (décision de l'éditeur, précisée par Claude, option recommandée) : dans l'espace du cabinet, l'espace de sa société et le panneau de ses établissements, aucun menu, aucune palette, aucun tableau de bord, aucun « À faire », aucune cloche, aucun réglage, aucune étape de l'inscription ou de la création d'un établissement et aucun choix de formule ou d'option ne montre une fonction qui ne sert pas à un cabinet, celles des lignes qui suivent ; sa route rend « Page introuvable. », comme celle d'une activité non cochée, son geste est refusé sans rien écrire, et la base refuse ses données dans une société de ce type.
```

Raison : Demande de l'éditeur : « si le cabinet n'a pas besoin, tu ne lui proposes pas les écrans qui ne lui vont pas ». La route refusée suit celle d'une activité non cochée (ecrans.md l. 73) et celle de la caisse dans un cabinet (caisse-et-clotures.md l. 16, proposition de ce lot), jamais le message d'une fonction hors formule, qui pousserait à changer de formule.

### Ligne nouvelle 100 (fin du fichier)

Nouveau :

```text
  - Un établissement d'un cabinet n'a ni activité, ni caisse, caisse personnelle, ticket de vente, « Ma caisse », « Les caisses » ou « Réglages de la caisse », ni « Moyens de paiement », ses moyens étant fixes (espèces, carte, chèque, virement, prélèvement et, dans la Complète, paiement en ligne ; jamais titres-restaurant ni chèques-vacances), ni produit, article fabriqué, stock, achat de marchandises ou fiche de fournisseur, ni devis, facture répétée, remise de fidélité, variante ou bon de livraison, ni vendeur ou tableau « Vendeurs », ni poste reconnu ; son catalogue n'a que ses services, et ses autorisations ne sont que celles des fonctions qu'il garde, jamais précochées.
```

Raison : Liste fermée de ce qu'un cabinet ne voit pas (QW28-1 à QW28-4, options a). Les titres-restaurant ne paient qu'un repas ou des aliments, les chèques-vacances que des prestataires conventionnés : ils ne servent pas à des honoraires. « Honoraires à facturer » propose déjà le forfait de chaque période : une facture répétée le facturerait deux fois.

### Ligne nouvelle 101 (fin du fichier)

Nouveau :

```text
  - Il garde : clients, factures d'honoraires et provisions sur honoraires, avoirs, paiements (espèces notées depuis la facture, sous leurs plafonds, dans « Hors des caisses »), relances, débours, services, « Factures d'achat » réduite aux factures reçues, notes de frais et indemnités kilométriques selon son abonnement, caisse sécurisée (« Registre sécurisé ») et « Clôtures » faites d'elles-mêmes, e-reporting, facture électronique, paiement en ligne dans la Complète, « Équipe de l'établissement », « Réglages des factures » (les paramètres « Factures et devis » de tout établissement, sans ce qui touche aux devis), « Télécharger les documents » (factures, avoirs, paiements, clôtures, factures reçues) et « Données personnelles » ; la loi lui garde le registre et les clôtures dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis) et les espèces, qu'il ne peut refuser (code pénal, R. 642-3).
```

Raison : Ce que la loi garde (étude de droit W27 et W28 : un logiciel qui note le paiement d'un particulier tient la caisse sécurisée, même sans caisse au comptoir) et ce dont un cabinet se sert ; noms des entrées : QW28-6.

### Ligne nouvelle 102 (fin du fichier)

Nouveau :

```text
  - L'espace de sa société n'a ni « Les caisses », ni « Fournisseurs », ni « Achats et dépenses » ; le choix de son abonnement ne lui montre jamais les devis, le stock et la fidélité, ni le lien avec un cabinet ou un expert-comptable déclaré pour lui-même ; le tableau de bord et les graphiques de ses établissements ne comptent que ses factures, ses avoirs et ses paiements (voir « Tableau de bord »).
```

Raison : Un cabinet n'a ni caisse, ni facture d'achat, ni fiche de fournisseur (catalogue.md l. 98) ; il n'est jamais le client d'un cabinet (l. 41). La phrase sur l'abonnement vaut avec les formules comme avec la carte : les écrans de l'abonnement d'un cabinet attendent leur lot.

## `caisse-et-clotures.md`

### Ligne 16

Actuel :

```text
- Caisse et clôtures : une seule caisse par établissement.
```

Nouveau :

```text
- Caisse et clôtures : une seule caisse par établissement, hors d'un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, seulement la caisse sécurisée et ses clôtures (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : Demande de l'éditeur : un cabinet n'a pas de caisse et ne voit pas les écrans qui ne lui vont pas ; la loi lui garde la caisse sécurisée dès qu'il note le paiement d'un particulier (CGI, art. 286, I, 3° bis ; BOI-TVA-DECLA-30-10-30, § 30 et 40) (QW28-6).

### Ligne 17

Actuel :

```text
  - Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z, même quand la loi ne l'exige pas : société dispensée par la loi (franchise en base, remboursement forfaitaire agricole, opérations toutes exonérées), société qui facture toutes ses ventes à des professionnels, société dont tous les paiements de toutes les ventes passent directement par un établissement de crédit (tolérance du BOFiP, qui tombe au premier paiement reçu autrement), établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, où la TVA ne s'applique pas ; les factures payées par des particuliers y passent comme les tickets.
```

Nouveau :

```text
  - Tout établissement, cabinet d'expertise comptable compris, a la caisse sécurisée, ses clôtures et son ticket Z (dans un établissement d'un cabinet, sa clôture du jour, faite d'elle-même à minuit et montrée dans « Clôtures »), même quand la loi ne l'exige pas : société dispensée par la loi (franchise en base, remboursement forfaitaire agricole, opérations toutes exonérées), société qui facture toutes ses ventes à des professionnels, société dont tous les paiements de toutes les ventes passent directement par un établissement de crédit (tolérance du BOFiP, qui tombe au premier paiement reçu autrement), établissement de Guyane, de Mayotte, de Saint-Martin, de Saint-Barthélemy ou de Saint-Pierre-et-Miquelon, où la TVA ne s'applique pas ; les factures payées par des particuliers y passent comme les tickets.
```

Raison : Un cabinet n'a pas de caisse (l. 16) mais garde le registre et les clôtures que la loi demande : son ticket Z est sa clôture du jour, sans ticket de vente (QW28-6).

### Ligne 18

Actuel :

```text
  - Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).
```

Nouveau :

```text
  - Le propriétaire qui a coché « Je vends moi-même ici » dans un établissement, hors d'un établissement d'un cabinet, y a une caisse personnelle à son nom, ouverte dans un seul établissement à la fois, comme un administrateur autorisé à vendre ; ses ventes et ses encaissements sont à son nom (voir « Comptes et équipe »).
```

Raison : Sans caisse, pas de caisse personnelle (l. 16).

### Ligne 19

Actuel :

```text
  - Les titres-restaurant et les chèques-vacances sont des modes de paiement de tout établissement, sans règle de TVA propre ; au-delà du plafond journalier d'utilisation des titres-restaurant (code du travail, R. 3262-10), paramètre daté, la caisse avertit sans bloquer.
```

Nouveau :

```text
  - Les titres-restaurant et les chèques-vacances sont des modes de paiement de tout établissement, hors celui d'un cabinet d'expertise comptable (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet »), sans règle de TVA propre ; au-delà du plafond journalier d'utilisation des titres-restaurant (code du travail, R. 3262-10), paramètre daté, la caisse avertit sans bloquer.
```

Raison : Ces titres ne paient pas des honoraires ; un cabinet ne les voit jamais (« Ce que voit un cabinet »).

### Ligne 24

Actuel :

```text
    - Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case pour les retirer ; la carte bancaire, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » (décision de Claude).
```

Nouveau :

```text
    - Ils disent les moyens de paiement que la caisse de l'établissement accepte : les espèces toujours, sans case pour les retirer ; la carte bancaire, le chèque, le virement, les titres-restaurant et les chèques-vacances se retirent, avec l'aide « Affichez dans votre établissement les moyens de paiement que vous n'acceptez pas. » (décision de Claude) ; un établissement d'un cabinet d'expertise comptable n'a pas ces réglages, ses moyens étant fixes (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
```

Raison : Ces réglages disent au comptoir ce qui est accepté ; un cabinet n'a pas de comptoir, et ses moyens sont fixes.

### Ligne 38

Actuel :

```text
    - L'établissement clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une caisse personnelle restée ouverte : la clôture du jour la ferme d'office, avec la mention « fermée automatiquement » sur son relevé, et son minuit ferme toute caisse personnelle qui ne l'a pas été.
```

Nouveau :

```text
    - L'établissement clôture sa journée par un bouton, selon les autorisations, sans jamais être bloqué par une caisse personnelle restée ouverte : la clôture du jour la ferme d'office, avec la mention « fermée automatiquement » sur son relevé, et son minuit ferme toute caisse personnelle qui ne l'a pas été ; un établissement d'un cabinet n'a pas ce bouton, sa journée se clôturant d'elle-même à son minuit (décision de Claude, option recommandée).
```

Raison : Sans caisse, rien n'attend la fin de la journée : la clôture se fait seule à minuit, comme celle d'une journée oubliée.

### Ligne 84

Actuel :

```text
    - Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes.
```

Nouveau :

```text
    - Le menu des relevés de caisse s'appelle « Ma caisse » pour qui tient une caisse sans voir les relevés de toute l'équipe, « Les caisses » pour les autres, qui y voient aussi les caisses encore ouvertes ; un établissement d'un cabinet n'a ni l'un ni l'autre, son menu nommant sa caisse sécurisée « Registre sécurisé » et ses clôtures « Clôtures » (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
```

Raison : Noms du menu d'un établissement sans caisse (QW28-6).

### Ligne 115

Actuel :

```text
    - C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse sécurisée », jamais « certifiée », faute de certificat d'un organisme accrédité.
```

Nouveau :

```text
    - C'est une attestation individuelle, conforme au modèle de l'administration ; PILIQI dit partout « caisse sécurisée » (au menu d'un établissement d'un cabinet, « Registre sécurisé »), jamais « certifiée », faute de certificat d'un organisme accrédité.
```

Raison : Le nom du menu d'un cabinet ne contredit pas la règle du mot « certifiée ».

### Ligne 119

Actuel :

```text
- Paiement noté hors de la caisse (décision de Claude, option recommandée) : un paiement de facture noté depuis sa fiche ou depuis un rapprochement bancaire, et non à la caisse (virement, chèque reçu par courrier, acompte reçu à distance), n'entre dans aucune caisse personnelle, comme un paiement en ligne : seulement dans la clôture du jour de sa saisie, ou dans la suivante s'il est saisi après la clôture de ce jour (voir « Contenu d'une clôture »), sous son mode ; la page des relevés le montre à part, « Hors des caisses », par journée, pour que les relevés et l'« Encaissé » de la clôture se recoupent. Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), exige la caisse personnelle ouverte de qui le note dans cet établissement et entre dans son relevé ; sans elle : « Ouvrez votre caisse pour noter un paiement en espèces. » ; seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » (décision de Claude, option recommandée).
```

Nouveau :

```text
- Paiement noté hors de la caisse (décision de Claude, option recommandée) : un paiement de facture noté depuis sa fiche ou depuis un rapprochement bancaire, et non à la caisse (virement, chèque reçu par courrier, acompte reçu à distance), n'entre dans aucune caisse personnelle, comme un paiement en ligne : seulement dans la clôture du jour de sa saisie, ou dans la suivante s'il est saisi après la clôture de ce jour (voir « Contenu d'une clôture »), sous son mode ; la page des relevés le montre à part, « Hors des caisses », par journée, pour que les relevés et l'« Encaissé » de la clôture se recoupent. Un paiement en espèces, d'où qu'il se note (caisse, fiche d'un document, « Nouveau paiement »), exige la caisse personnelle ouverte de qui le note dans cet établissement et entre dans son relevé ; sans elle : « Ouvrez votre caisse pour noter un paiement en espèces. » ; seuls les autres modes notés depuis une fiche ou un rapprochement vont dans « Hors des caisses » (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de caisse, un paiement ou un remboursement en espèces se note depuis la fiche de son document, au nom de qui le note, sous ses plafonds, et va dans « Hors des caisses » de la clôture du jour (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
```

Raison : Sans cette exception, un cabinet ne pourrait jamais noter des espèces, qu'il ne peut refuser (code pénal, R. 642-3).

## `catalogue.md`

### Ligne 57

Actuel :

```text
    - En règle générale, deux cases, recopiées de même : « Service électronique, de télécommunication ou de radiodiffusion » et « Prestation immatérielle » (cession de droits, publicité, conseil, ingénierie, études, expertise comptable, traitement de données et fourniture d'informations, opérations bancaires, financières et d'assurance, mise à disposition de personnel, obligation de ne pas exercer, accès aux réseaux d'énergie ; jamais une location de biens) ; leur effet est dans « Territoires et ventes hors de France » (décision de Claude).
```

Nouveau :

```text
    - En règle générale, deux cases, recopiées de même : « Service électronique, de télécommunication ou de radiodiffusion » et « Prestation immatérielle » (cession de droits, publicité, conseil, ingénierie, études, expertise comptable, traitement de données et fourniture d'informations, opérations bancaires, financières et d'assurance, mise à disposition de personnel, obligation de ne pas exercer, accès aux réseaux d'énergie ; jamais une location de biens) ; leur effet est dans « Territoires et ventes hors de France » (décision de Claude) ; dans un établissement d'un cabinet d'expertise comptable, « Prestation immatérielle » est cochée d'office (décision de Claude, option recommandée).
```

Raison : La ligne range déjà l'expertise comptable parmi les prestations immatérielles ; la case cochée d'office évite une erreur de lieu de taxation pour un client d'un autre pays.

## `comptabilite.md`

### Ligne 15

Actuel :

```text
- Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice (décision de Claude, option recommandée) :
```

Nouveau :

```text
- Dans la Complète, le propriétaire choisit, depuis l'espace de sa société, la tenue de chaque exercice ; dans un cabinet d'expertise comptable, qui n'a ni cabinet lié ni expert-comptable déclaré, il la tient seul, sans « Tenue par mon cabinet », la troisième tenue s'y appelant « Tenue hors de PILIQI » (décision de Claude, option recommandée) :
```

Raison : QW28-5, option a : un cabinet n'est jamais le client d'un cabinet (cabinets.md l. 41) ni ne déclare d'expert-comptable (l. 74) ; seul son propriétaire entre dans l'espace de sa société (ecrans.md l. 102).

## `comptes-et-equipe.md`

### Ligne 33

Actuel :

```text
    - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs ».
```

Nouveau :

```text
    - « Je vends moi-même ici » : il la coche seul, en redonnant son mot de passe, pour chaque établissement qu'il gère sur la page du lien d'inscription, à la création d'un établissement ou dans « Équipe de l'établissement », et la décoche quand sa caisse personnelle, s'il en a une, y est fermée ; chaque geste s'inscrit au journal d'audit et au journal des événements de l'établissement. Cochée, elle lui donne dans cet établissement les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, utiliser un bon d'avoir, vendre sans stock) et une caisse personnelle ; ses ventes sont à son nom, comme celles de tout vendeur, et comptent au tableau de bord « Vendeurs », hors d'un établissement d'un cabinet. Dans un établissement d'un cabinet d'expertise comptable, elle se dit « Je facture moi-même ici » et lui donne l'autorisation « Facturer » (créer et émettre une facture, enregistrer un encaissement), sans ticket, bon d'avoir, vente sans stock ni caisse personnelle (voir « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
```

Raison : QW28-4, option a : même case, mêmes effets, nom de ce que fait un cabinet, qui n'a ni caisse personnelle ni tableau « Vendeurs » (critique, constat 12).

### Ligne 35

Actuel :

```text
    - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.
```

Nouveau :

```text
    - Il contre-passe un paiement saisi par erreur, le bon paiement étant enregistré, comme tout encaissement, par un compte autorisé à vendre dans cet établissement, lui-même s'il y vend ; il envoie et relance un document émis, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures ») ; il fait les avoirs et les devis ; il note les preuves d'exonération et les bordereaux de détaxe.
```

Raison : Un établissement d'un cabinet n'a pas de caisse et sa journée se clôture d'elle-même à minuit (caisse-et-clotures.md l. 16 et l. 38, propositions de ce lot) (critique, constat 11).

### Ligne 39

Actuel :

```text
    - S'il y est autorisé, il contre-passe un paiement saisi par erreur, envoie ou relance une facture ou un avoir déjà émis, fixe le prix de référence d'un service au catalogue, clôture la journée et ferme la caisse d'un vendeur.
```

Nouveau :

```text
    - S'il y est autorisé, il contre-passe un paiement saisi par erreur, envoie ou relance une facture ou un avoir déjà émis, fixe le prix de référence d'un service au catalogue, clôture la journée et ferme la caisse d'un vendeur, hors d'un établissement d'un cabinet, qui n'a ni caisse ni bouton de clôture (voir « Caisse et clôtures »).
```

Raison : Même raison que l. 35 (critique, constat 11).

### Ligne 60

Actuel :

```text
  - « Articles fabriqués : créer et modifier », autorisation d'établissement de la famille « commune », présente dans tout établissement : créer, modifier, archiver et restaurer les articles fabriqués ou préparés par l'entreprise (voir « Clients, produits, fournisseurs ») ; le propriétaire et les responsables de l'établissement l'ont toujours ; jamais précochée pour les autres, à qui le propriétaire la coche, et un responsable aux vendeurs et observateurs de son établissement ; jamais à un compte d'un cabinet ni à un expert-comptable de la société chez un client.
```

Nouveau :

```text
  - « Articles fabriqués : créer et modifier », autorisation d'établissement de la famille « commune », présente dans tout établissement, hors celui d'un cabinet d'expertise comptable : créer, modifier, archiver et restaurer les articles fabriqués ou préparés par l'entreprise (voir « Clients, produits, fournisseurs ») ; le propriétaire et les responsables de l'établissement l'ont toujours ; jamais précochée pour les autres, à qui le propriétaire la coche, et un responsable aux vendeurs et observateurs de son établissement ; jamais à un compte d'un cabinet ni à un expert-comptable de la société chez un client.
```

Raison : Un cabinet ne fabrique ni ne prépare de bien (« Ce que voit un cabinet »).

### Ligne 103

Actuel :

```text
    - Elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, chaque « Je vends moi-même ici » se décoche, le nouveau propriétaire la cochant lui-même là où il vend.
```

Nouveau :

```text
    - Elle attend que toutes les caisses personnelles du propriétaire soient fermées ; quand elle passe, chaque « Je vends moi-même ici » (« Je facture moi-même ici » dans un cabinet) se décoche, le nouveau propriétaire la cochant lui-même là où il vend ou facture.
```

Raison : Même case sous son nom de cabinet (QW28-4) ; la transmission de la propriété d'un cabinet la décoche aussi (critique, constat 13).

## `connexion-et-securite.md`

### Ligne 74

Actuel :

```text
  - Tant que le mot de passe d'un compte est son identifiant, il n'ouvre ce compte que depuis un poste reconnu de son établissement, ou, pour un administrateur, d'un établissement de sa portée ; ailleurs, la personne doit avoir choisi le sien. Un membre du cabinet n'ouvre jamais son compte avec son identifiant, même sur un poste reconnu d'un établissement du cabinet : il choisit son mot de passe en sa présence, sur l'écran du propriétaire du cabinet qui crée son compte ou lui redonne l'accès.
```

Nouveau :

```text
  - Tant que le mot de passe d'un compte est son identifiant, il n'ouvre ce compte que depuis un poste reconnu de son établissement, ou, pour un administrateur, d'un établissement de sa portée ; ailleurs, la personne doit avoir choisi le sien. Un membre du cabinet n'ouvre jamais son compte avec son identifiant : il choisit son mot de passe en sa présence, sur l'écran du propriétaire du cabinet qui crée son compte ou lui redonne l'accès.
```

Raison : Un établissement d'un cabinet n'a plus de poste reconnu (l. 76).

### Ligne 76

Actuel :

```text
  - Postes reconnus : le propriétaire, un responsable de l'établissement et un administrateur autorisé à nommer et retirer les responsables, dans les établissements de sa portée, reconnaissent et retirent les postes ; la page « Postes reconnus » s'ouvre à eux et, parmi les comptes qui attendent un poste, ne montre à cet administrateur que les responsables ; chaque reconnaissance et chaque retrait s'inscrivent au journal d'audit.
```

Nouveau :

```text
  - Postes reconnus : le propriétaire, un responsable de l'établissement et un administrateur autorisé à nommer et retirer les responsables, dans les établissements de sa portée, reconnaissent et retirent les postes ; la page « Postes reconnus » s'ouvre à eux et, parmi les comptes qui attendent un poste, ne montre à cet administrateur que les responsables ; chaque reconnaissance et chaque retrait s'inscrivent au journal d'audit. Un établissement d'un cabinet d'expertise comptable n'a pas de postes reconnus, aucun de ses comptes n'ayant son identifiant pour mot de passe (décision de Claude, option recommandée).
```

Raison : QW28-3, option a : un poste reconnu ne sert qu'au compte dont le mot de passe est l'identifiant (l. 74) ; dans un cabinet, il n'y en a aucun.

## `documents-de-vente.md`

### Ligne 109

Actuel :

```text
    - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »).
```

Nouveau :

```text
    - Tout acompte reçu avant la facture s'enregistre, dans la caisse sécurisée de l'établissement qui l'encaisse, et désigne toujours le devis qu'il paie, fait au besoin le jour de sa saisie pour un paiement reçu avant tout document de sa vente (voir « Paiements et avoirs, demandes répétées », « Acompte »). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, l'acompte est la provision sur honoraires : il désigne la version signée de la lettre de mission du dossier, donnée de la société du cabinet visée par sa clé composée (societe_id, …), se propose dans « Honoraires à facturer » et donne la même facture ou le même reçu d'acompte, que déduit la facture de la période (décision de Claude, option recommandée).
```

Raison : QW28-1, option a : la provision garde tout le moteur des acomptes (facture d'acompte, reçu d'acompte, déduction) ; seule change la pièce qu'elle désigne, ce qui change sa clé en base.

## `ecrans.md`

### Ligne 73

Actuel :

```text
    - Dans le panneau d'un établissement, sur toute route, le menu est celui de l'établissement de la session, jamais celui de la société, et aucun menu quand cet établissement n'est plus lisible pour le compte : une page de la société y affiche « Cette page n'est pas ouverte à votre compte. », sans la page ; la route d'un autre établissement, de la portée du compte ou non, ou d'un établissement absent, « Page introuvable. », sans rien de l'établissement demandé ; de même la route d'un écran d'une activité que l'établissement n'a pas cochée (décision de Claude). Le menu du compte n'y propose ni « Administration de la société » ni « Changer d'établissement », le nom de l'établissement mène à son tableau de bord, et le rôle d'un administrateur y est « Administrateur · <établissement> », sans sa portée dans la société.
```

Nouveau :

```text
    - Dans le panneau d'un établissement, sur toute route, le menu est celui de l'établissement de la session, jamais celui de la société, et aucun menu quand cet établissement n'est plus lisible pour le compte : une page de la société y affiche « Cette page n'est pas ouverte à votre compte. », sans la page ; la route d'un autre établissement, de la portée du compte ou non, ou d'un établissement absent, « Page introuvable. », sans rien de l'établissement demandé ; de même la route d'un écran d'une activité que l'établissement n'a pas cochée ou d'une fonction qu'un cabinet n'a pas (décision de Claude ; cabinet : voir « Cabinets d'expertise comptable », « Ce que voit un cabinet »). Le menu du compte n'y propose ni « Administration de la société » ni « Changer d'établissement », le nom de l'établissement mène à son tableau de bord, et le rôle d'un administrateur y est « Administrateur · <établissement> », sans sa portée dans la société.
```

Raison : Même refus que pour une activité non cochée : la route ne dit rien de plus.

### Ligne 101

Actuel :

```text
  - Le menu et la palette d'un établissement qui n'a pas coché « Revente d'articles », celui d'un cabinet d'expertise comptable compris, n'ont ni « Fournisseurs », ni « Avoirs fournisseur », ni « Inventaire d'ouverture », ni « Prix de vente » (voir « Société et établissements », « Prix et TVA des ventes ») ; du groupe « Achats », ils ne gardent que « Factures d'achat », réduite à son onglet « Reçues », sans onglet ni bouton de facture d'achat : ses factures électroniques reçues s'y lisent, s'y refusent, s'y contestent et, celles de frais, s'y importent en charge (voir « Facture électronique et e-reporting », « Écran des factures reçues ») ; ils gardent les écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris (voir « Caisse et clôtures ») (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Le menu et la palette d'un établissement qui n'a pas coché « Revente d'articles », celui d'un cabinet d'expertise comptable compris, n'ont ni « Fournisseurs », ni « Avoirs fournisseur », ni « Inventaire d'ouverture », ni « Prix de vente » (voir « Société et établissements », « Prix et TVA des ventes ») ; du groupe « Achats », ils ne gardent que « Factures d'achat », réduite à son onglet « Reçues », sans onglet ni bouton de facture d'achat : ses factures électroniques reçues s'y lisent, s'y refusent, s'y contestent et, celles de frais, s'y importent en charge (voir « Facture électronique et e-reporting », « Écran des factures reçues ») ; ils gardent les écrans de tout établissement, caisse sécurisée, clôtures, « Les caisses » et e-reporting compris, hors ce que n'a pas un cabinet (voir « Caisse et clôtures » ; « Cabinets d'expertise comptable », « Ce que voit un cabinet ») (décision de Claude, option recommandée).
```

Raison : Renvoi à la liste fermée : un cabinet n'a pas « Les caisses ».

### Ligne 102

Actuel :

```text
  - Espace de la société d'un cabinet d'expertise comptable : il ne s'ouvre qu'à son propriétaire, aucun membre du cabinet n'y entrant ; son menu est celui du propriétaire d'une société, sans « Cabinet comptable » ni « Mon cabinet », et sans « Vérification », « Identité », « Journal d'audit », « Données personnelles », « Abonnement » ni « Assistance de PILIQI », qui ne sont que dans l'espace du cabinet ; « Comptes » n'y liste que les membres du cabinet, sans autre geste que « Transmettre la propriété », leurs comptes se gérant dans « Membres et équipes » (voir « Comptes et équipe », « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Espace de la société d'un cabinet d'expertise comptable : il ne s'ouvre qu'à son propriétaire, aucun membre du cabinet n'y entrant ; son menu est celui du propriétaire d'une société, sans « Cabinet comptable », « Mon cabinet », « Les caisses », « Fournisseurs » ni « Achats et dépenses », et sans « Vérification », « Identité », « Journal d'audit », « Données personnelles », « Abonnement » ni « Assistance de PILIQI », qui ne sont que dans l'espace du cabinet ; « Comptes » n'y liste que les membres du cabinet, sans autre geste que « Transmettre la propriété », leurs comptes se gérant dans « Membres et équipes » (voir « Comptes et équipe », « Équipe et dossiers du cabinet ») (décision de Claude, option recommandée).
```

Raison : Un cabinet n'a ni caisse, ni fiche de fournisseur, ni facture d'achat (« Ce que voit un cabinet »).

## `equipe-du-cabinet.md`

### Ligne 59

Actuel :

```text
- Dossiers du cabinet : un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel.
```

Nouveau :

```text
- Dossiers du cabinet : un cabinet tient ses dossiers par SIREN, liés ou non, et, à part, le foyer fiscal d'un dirigeant, avec sa propre équipe ; seul le propriétaire crée un dossier. Le SIREN d'un dossier est unique dans le cabinet seulement, jamais dans tout le logiciel. Aucun dossier ne se crée au SIREN du cabinet lui-même, dont la comptabilité se tient dans l'espace de sa société (voir « Comptabilité de la société ») (décision de Claude, option recommandée).
```

Raison : QW28-5, option a : la comptabilité du cabinet est celle d'une société ; un dossier à son propre SIREN la doublerait.

### Ligne 67

Actuel :

```text
  - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires (forfait, temps passé, honoraires complémentaires, périodicité) et le budget de temps, la case de l'article 163 et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Lettre de mission (décision de Claude) : au modèle du cabinet, elle porte l'identité du cabinet, son titre suivi de la mention du tableau de l'Ordre de sa circonscription (ordonnance n° 45-2138, art. 18), le client, chaque mission et ce qu'elle comprend, les droits et obligations de chacun (pièces à fournir, délais), le renvoi aux règles professionnelles de l'Ordre, le mandat et son étendue, dont la télétransmission des CA3 par le partenaire EDI de PILIQI, nommé, après l'accord du client, avec leur télérèglement, et les déclarations que le cabinet dépose hors de PILIQI, la durée et son renouvellement, les honoraires (forfait, temps passé, provision, travail en plus, honoraire complémentaire lié à un résultat seulement où l'ordonnance n° 45-2138, art. 24, le permet, périodicité) et le budget de temps, la case de l'article 163, pour un client particulier le médiateur de la consommation du cabinet (code de la consommation, L. 616-1) et, pour la paie, les clauses de l'article 28 du RGPD ; pour une présentation des comptes, aussi la nature et l'objectif de la mission, le référentiel comptable, la répartition des tâches et le fait qu'elle ne vise pas à déceler les fraudes ; un champ vide se signale avant la signature (décret n° 2012-432, art. 151 ; norme professionnelle NP 2300, § 8 et A4) (décision de Claude, option recommandée).
```

Raison : Art. 24 (voir production-comptable-du-cabinet.md l. 28) ; sans devis, la lettre de mission est le contrat qui donne au client particulier (foyer fiscal) son médiateur, comme le pied d'un devis (devis.md l. 36).

## `inscription-et-verification.md`

### Ligne 71

Actuel :

```text
  - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, avec les activités qu'il choisit, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; qui y vend suit « Cabinets d'expertise comptable » et « Comptes et équipe ».
```

Nouveau :

```text
  - Un cabinet d'expertise comptable a ses établissements, créés à l'inscription comme ceux de toute société, sans aucune activité, et y facture ses honoraires avec le moteur de vente de toutes les sociétés (numérotation de l'établissement, calcul ligne par ligne, avoirs, paiements, relances, caisse sécurisée et clôtures, facture électronique) ; sa page du lien d'inscription ne montre ni activité ni caisse, son étape de vente s'y appelant « Votre facturation », et qui y facture suit « Cabinets d'expertise comptable » et « Comptes et équipe » (décision de l'éditeur, précisée par Claude, option recommandée).
```

Raison : QW28-2, QW28-4 et QW28-6, options a.

## `isolation-espace-de-la-societe.md`

### Ligne 72

Actuel :

```text
  - Dans l'espace de la société, l'écran « Achats et dépenses » ne réunit que ce que la personne voit déjà : les factures d'achat et les avoirs fournisseur des établissements de sa portée, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » (voir « Clients, produits, fournisseurs »), et les charges qu'elle voit à la page « Charges » (ci-dessus), chaque ligne menant à la pièce dans son établissement ou à la charge ; son entrée de menu suit « Recettes » et ne se montre qu'à qui voit l'une de ces deux parts (décision de Claude, option recommandée).
```

Nouveau :

```text
  - Dans l'espace de la société, l'écran « Achats et dépenses » ne réunit que ce que la personne voit déjà : les factures d'achat et les avoirs fournisseur des établissements de sa portée, pour le propriétaire et l'administrateur coché « Gérer les fournisseurs de la société » (voir « Clients, produits, fournisseurs »), et les charges qu'elle voit à la page « Charges » (ci-dessus), chaque ligne menant à la pièce dans son établissement ou à la charge ; son entrée de menu suit « Recettes » et ne se montre qu'à qui voit l'une de ces deux parts, jamais dans un cabinet d'expertise comptable, qui n'a pas de facture d'achat et lit ses charges dans « Charges » (décision de Claude, option recommandée).
```

Raison : Sans facture d'achat, l'écran ne serait qu'une copie de « Charges ».

## `paiements-et-avoirs.md`

### Ligne 17

Actuel :

```text
    - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre. Ils se proposent partout, et un établissement qui ne les accepte pas les retire dans les réglages de sa caisse (voir « Caisse et clôtures », « Réglages de la caisse » ; décision de Claude).
```

Nouveau :

```text
    - Les titres-restaurant et les chèques-vacances sont des modes de tout établissement, sans règle de TVA propre. Ils se proposent partout, hors dans un établissement d'un cabinet d'expertise comptable, qui ne les a jamais, et un établissement qui ne les accepte pas les retire dans les réglages de sa caisse (voir « Caisse et clôtures », « Réglages de la caisse » ; décision de Claude).
```

Raison : Même raison que caisse-et-clotures.md l. 19.

### Ligne 48

Actuel :

```text
    - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée).
```

Nouveau :

```text
    - Un acompte ne se reçoit que sur un devis émis ou accepté, ni refusé, ni expiré, ni rétracté, ni remplacé, ni transformé : « Ce devis ne peut plus recevoir d'acompte : il est [état]. » ; le devis fait pour un paiement reçu avant tout document s'émet (« Émettre ») dans le même geste que l'enregistrement de l'acompte, avec toutes les mentions d'un devis, et son acceptation se note ensuite comme toute réponse notée (décision de Claude, option recommandée). Dans un établissement d'un cabinet d'expertise comptable, qui n'a pas de devis, la provision sur honoraires se reçoit sur la version en vigueur, signée, de la lettre de mission du dossier ; une version remplacée la refuse : « Cette lettre de mission est remplacée : la provision se reçoit sur sa version en vigueur. » (voir « Documents de vente », « Acomptes ») (décision de Claude, option recommandée).
```

Raison : Sans devis, la lettre de mission tient lieu d'accord écrit sur les honoraires (ordonnance n° 45-2138, art. 24 ; décret n° 2012-432, art. 151) ; la provision la désigne (QW28-1, option a).

## `production-comptable-du-cabinet.md`

### Ligne 28

Actuel :

```text
- Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période, le temps passé d'une mission au temps et les honoraires complémentaires saisis ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y vendre, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif.
```

Nouveau :

```text
- Honoraires du cabinet (décision de Claude, option recommandée) : la page « Honoraires à facturer » de l'espace du cabinet propose, depuis chaque lettre de mission signée, le forfait de chaque période, la provision que prévoit la lettre, le temps passé d'une mission au temps, le travail en plus convenu par écrit avec le client et l'honoraire complémentaire lié à un résultat fixé d'avance que la lettre prévoit, ces deux derniers saisis par « Ajouter des honoraires » par le propriétaire, le signataire ou le chef de mission du dossier, avec la date et la pièce de l'accord écrit, et inscrits au journal du dossier ; l'honoraire lié à un résultat ne se propose ni ne se saisit jamais sur une mission de tenue, centralisation, ouverture, arrêté, surveillance, redressement ou consolidation des comptabilités, de révision ou d'attestation des comptes, ni sur une mission qui participe à la détermination de l'assiette fiscale ou sociale du client (ordonnance n° 45-2138, art. 2 et 24) ; « Émettre » ouvre la facture préremplie dans l'établissement de facturation du dossier, qu'émet un compte autorisé à y facturer, jamais seule, plusieurs factures prêtes pouvant s'émettre d'un geste, chacune avec son jeton ; « Mettre de côté » demande un motif, et la ligne passe dans l'onglet « Mises de côté », d'où « Remettre à facturer » la rend ; une ligne au temps passé reste « À préciser » jusqu'à ce que « Préciser et émettre » confirme ses heures, lues dans les saisies de temps de la période, au taux de la lettre de mission ; l'onglet « Rentabilité » montre la rentabilité de chaque dossier, à qui peut la lire (voir « Équipe et dossiers du cabinet ») (onglets et noms : décision de Claude, option recommandée).
```

Raison : Loi (ordonnance n° 45-2138, art. 24, lu sur Légifrance) : les « honoraires complémentaires » sont ceux liés à un résultat fixé d'avance, interdits sur les missions de l'art. 2, deux premiers alinéas, et sur celles qui participent à l'assiette fiscale ou sociale ; un travail en plus, convenu par écrit avant d'être fait, reste permis. « Facturer » : QW28-4. Les onglets et « Préciser et émettre » donnent un écran à ce que la ligne demandait déjà (ligne mise de côté qui reste lisible, temps passé à confirmer) et à la rentabilité de « Équipe et dossiers du cabinet ».

## `tableau-de-bord.md`

### Ligne 15

Actuel :

```text
  - Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse ») sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
```

Nouveau :

```text
  - Le relevé de caisse de chaque compte qui vend (« Fermer ma caisse »), hors d'un établissement d'un cabinet, qui n'a pas de caisse personnelle (voir « Caisse et clôtures »), sépare le TTC vendu, les encaissements par mode, le crédit d'avoir utilisé et le reste dû.
```

Raison : Sans caisse personnelle, pas de relevé ni de « Fermer ma caisse » (caisse-et-clotures.md l. 18, proposition de ce lot) (critique, constat 10).

### Ligne 27

Actuel :

```text
    - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de factures ; l'encaissé du jour par mode, les dépôts de garantie reçus et rendus à part ; le panier moyen TTC ; l'état des caisses ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ;
```

Nouveau :

```text
    - « Aujourd'hui » : les ventes du jour nettes des avoirs, TTC puis HT, avec le nombre de tickets et de factures ; l'encaissé du jour par mode, les dépôts de garantie reçus et rendus à part ; le panier moyen TTC ; l'état des caisses ; pour qui ne voit que ses factures, ses seules ventes, ses encaissements et « Ma caisse » ; dans un établissement d'un cabinet d'expertise comptable, « Honoraires » à sa place : facturé du jour net des avoirs, TTC puis HT, avec le nombre de factures, encaissé du jour par mode et factures en retard de paiement, sans ticket, panier moyen ni caisse (décision de l'éditeur, précisée par Claude, option recommandée) ;
```

Raison : Le tableau de bord d'un établissement du cabinet ne dit que ses honoraires.
