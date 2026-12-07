# Contradictions · ventes, documents, paiements, prix et TVA des ventes, caisse sécurisée, facture électronique

> Écrit avant le renommage du 07/12/2026 : « magasin » s'y lit « établissement ». Les citations restent telles qu'elles étaient.

Référence lue : `maquette-et-cahier/` (maquette Version 31 et son cahier). Règles comparées : `documents-de-vente.md`, `paiements-et-avoirs.md`, `prix-et-tva.md`, `caisse-et-clotures.md`, `facture-electronique.md`, plus les « Rappels qui valent partout » de `CLAUDE.md`. Quelques points touchent un autre thème (`societe-et-magasins.md`, `comptes-et-equipe.md`, `charges-et-tva.md`) : ils le disent, pour les recouper avec l'agent de ce thème.

Chemins : `maquette/demo/…` et `cahier/…` sont relatifs à `maquette-et-cahier/`. Les écrans du magasin recopient PILIQI ; un écart sur eux est donc d'abord un « Écart probable de la maquette ».

Vérifié sans écart (pour mémoire) : à la caisse, seule la part en espèces rend la monnaie ; l'ordre d'imputation du crédit d'un avoir ; le bon d'avoir du client comptoir ; la contre-passation (paiement opposé plus motif) ; « Émettre » et « Émettre et encaisser » existent aussi dans PILIQI ; un service vendu sans TVA française garde son prix saisi, comme dans PILIQI (`ContexteDeVente.php`). Les jetons de demande répétée ne se voient pas dans une maquette : rien à conclure.

---

## A. Calculs de la TVA des ventes

### VEN-01 · Pas d'ajustement d'un centime par taux
- Règle actuelle : `prix-et-tva.md` — « Quand la somme des TVA des lignes d'un taux s'écarte de celle du taux, l'écart se corrige d'un centime par ligne au plus, sur autant de lignes qu'il faut. »
- Maquette / cahier : « for (const l of L) { const c = calcLigne(l); ht += c.ht; tva += c.tva; ttc += c.ttc; » (`maquette/demo/app-mag.js`, ligne 52, fonction `calcDoc`). Le PDF promet pourtant l'ajustement : « un centime peut être ajusté sur une ligne pour que la TVA de chaque taux soit celle de son TTC total. » (`maquette/demo/app-zip.js`, ligne 210).
- Nature : Écart probable de la maquette
- Proposition : deux lignes de 25,00 € à 20 % de deux articles font 8,34 € de TVA dans la maquette, 8,33 € selon la règle. Garder la règle. La maquette se contredit elle-même (calcul contre note du PDF) : corriger `calcDoc`.

### VEN-02 · Détail par taux et e-reporting recalculés à l'affichage
- Règle actuelle : `prix-et-tva.md` — « Une clôture, un relevé, un tableau de bord ou une déclaration additionne les montants enregistrés de ses documents, sans jamais recalculer la TVA d'un total ; »
- Maquette / cahier : « un document garde ses totaux, pas le détail par taux (recalculé à l'affichage) » (`maquette/demo/app-mag.js`, ligne 64) ; l'e-reporting recalcule chaque ligne : « c = calcLigne(l), e = T[k] » (`maquette/demo/app-mag2.js`, fonction `ereportsDe`, ligne 120).
- Nature : Écart probable de la maquette
- Proposition : garder la règle. Le détail par taux s'enregistre avec le document ; la clôture et l'e-reporting additionnent les montants enregistrés.

### VEN-03 · « PV HT » de la liste des produits calculé autrement
- Règle actuelle : `prix-et-tva.md` — « le PU HT d'une vente est celui d'un article, calculé comme la ligne d'un seul article, par une seule fonction du domaine, jamais tel qu'il est enregistré. »
- Maquette / cahier : « const ht = p => (p.pu == null ? 0 : Math.round(p.pu / (1 + p.t / 100))) » (`maquette/demo/app-listes.js`, ligne 298), colonne « h: 'PV HT' » (ligne 321) et « Marge HT » (ligne 323), écran marqué « Proposé ».
- Nature : Écart probable de la maquette
- Proposition : 9,99 € TTC donne 8,33 € ici, 8,32 € partout ailleurs (`puHt`, `app-mag.js`, ligne 55). La colonne nouvelle doit appeler la seule fonction du PU HT. La « Marge HT » d'un objet sur la marge (taux 0 %) y ignore la TVA de marge : voir VEN-08.

### VEN-04 · Vente sans TVA française calculée article par article
- Règle actuelle : `prix-et-tva.md` — « Une vente exonérée (export, livraison vers un DOM, livraison intracommunautaire) se paie au prix hors taxe, calculé de la même façon, sans TVA. » ; code de PILIQI : « 833,33 €, pour un particulier comme pour un professionnel. » (`app/Domain/Facturation/Services/ContexteDeVente.php`, ligne 115, pour 1 000 articles à 1,00 € TTC à 20 %).
- Maquette / cahier : « return B.L.map(l => (l.kind === 's' || l.pu == null ? Object.assign({}, l, { t: 0 }) : Object.assign({}, l, { pu: puHt(l), t: 0 }))); » (`maquette/demo/app-vente.js`, ligne 65).
- Nature : Écart probable de la maquette
- Proposition : la maquette prend le PU HT d'un article (0,83 €) puis multiplie : 1 000 articles font 830,00 €, contre 833,33 € dans PILIQI. Garder la règle (HT de la ligne = TTC de la ligne moins sa TVA).

### VEN-05 · Avoir partiel recalculé seul, sans cumul ni bornes
- Règle actuelle : `prix-et-tva.md` — « Un retour rend, pour tous les articles d'une ligne rendus jusqu'ici, le même calcul sur leur TTC (sa TVA arrondie une fois, son HT le TTC moins cette TVA), sans jamais dépasser le HT ni la TVA de la ligne, moins ce que les retours précédents ont rendu. »
- Maquette / cahier : « c = calcDoc(L), docs = [...new Set(L.map(l => l.f))] » (`maquette/demo/app-mag.js`, ligne 550, fonction `F.avnew`). Seule la quantité est bornée (« max: l.q - deja », ligne 529).
- Nature : Écart probable de la maquette
- Proposition : une ligne de 3 × 10,00 € (TVA 5,00 €) rendue en trois avoirs d'un article rend 3 × 1,67 € = 5,01 € dans la maquette, plus que la TVA de la ligne. PILIQI rend 1,67 €, 1,66 €, 1,67 €. Garder la règle.

### VEN-06 · Taux de TVA en liste fermée, liste des DOM incomplète
- Règle actuelle : `prix-et-tva.md` — « Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un magasin dont le territoire est la Guadeloupe, la Martinique ou La Réunion). »
- Maquette / cahier : « [8.5, 2.1, 1.05, 0] : [20, 10, 5.5, 2.1, 0] » (`maquette/demo/app-mag2.js`, ligne 231, liste déroulante des fiches produit et service) ; cahier : « taux particuliers de 1,75 % et 1,05 % (lignes T1 et T2) ; pas de TVA en Guyane ni à Mayotte. » (`cahier/1-cahier-des-charges.md`, EF-M08-17, ligne 698).
- Nature : Point non tranché
- Proposition : la liste fermée oublie 1,75 % (DOM) et les taux de la Corse, que PILIQI accepte comme territoire (`outillage.md`, `societe-et-magasins.md`). Question : A) garder la saisie libre (recommandé) ; B) une liste par territoire, complète et datée. Guyane et Mayotte : PILIQI ne les accepte pas comme territoire, rien à changer.

---

## B. TVA sur la marge (biens d'occasion)

### VEN-07 · Taux de la TVA sur la marge : 20/120 ou taux du magasin
- Règle actuelle : `prix-et-tva.md` — aucune règle sur la marge (nouveauté). Règle voisine : « Le taux de TVA se saisit librement, 20 % par défaut (8,5 % pour un magasin dont le territoire est la Guadeloupe, la Martinique ou La Réunion). »
- Maquette / cahier : cahier « TVA = marge TTC × 20/120 ; une marge négative ne se compense pas. » (`cahier/1-cahier-des-charges.md`, EF-M08-15, ligne 696) ; même texte côté cabinet, « TVA = marge TTC × 20/120 » (`maquette/demo/app-fin3.js`, ligne 471). Code du magasin : « o.tva = m > 0 ? Math.round(m * t0 / (100 + t0)) : 0 » avec `t0 = tauxNormalDuMag(d, g)` (`maquette/demo/app-occasion.js`, ligne 117). Avis attendu : « (prix de vente − prix d'achat de l'objet) × taux ÷ (100 + taux) » (`cahier/4-a-faire-verifier-par-un-professionnel.md`, LP2, point 4).
- Nature : Maquette contre cahier
- Proposition : en Martinique, le cahier donne 20/120, le code 8,5/108,5. Recommandé : le taux du bien dans son territoire, comme le code et LP2 ; corriger EF-M08-15 et l'écran du cabinet. À confirmer sur Légifrance (CIBS, régime de la marge) : je n'ai pas vérifié l'article qui fixe le taux.

### VEN-08 · La TVA sur la marge n'est dans aucun total
- Règle actuelle : `caisse-et-clotures.md` — « ses ventes aux particuliers et leurs avoirs, chacun avec son nombre et ses montants par taux, puis leur net, qui est la base de l'e-reporting ; » ; `charges-et-tva.md` — « `TvaDeLaPeriode` : chaque vente et chaque achat dans le mois de son magasin, chaque charge dans son mois de TVA, en centimes additionnés dans le code. »
- Maquette / cahier : un objet sur la marge naît à 0 % : « t: reg === 'marge' ? 0 : tauxNormalDuMag(d, g) » (`maquette/demo/app-occasion.js`, ligne 31). Sa TVA ne vit que dans le registre des objets (`o.tva`, ligne 117). Cahier : « Sur la CA3, la marge hors taxe va en ligne A1 et dans la base de la ligne 08, le reste du prix en ligne E2. » (EF-M08-15) ; base : « regime\_tva : normal ou marge » (`cahier/2-base-de-donnees.md`, ligne 101).
- Nature : Point non tranché
- Proposition : sans règle, la clôture, la TVA à payer et l'e-reporting comptent 0 € de TVA sur ces ventes, et l'e-reporting les range en TLB1 à 0 %. PILIQI a déjà la catégorie `TMA1` (`app/Domain/Facturation/Enums/CategorieEReporting.php`). Recommandé : la ligne enregistre sa marge, sa TVA et son taux, calculés une fois à l'enregistrement ; l'avoir les rend ; clôture, `TvaDeLaPeriode` et e-reporting (TMA1) les additionnent.

### VEN-09 · PDF d'une vente sur la marge
- Règle actuelle : `documents-de-vente.md` — « Toute facture, tout avoir sur facture et tout devis à un professionnel, et toute vente sans TVA française, qui se paie hors taxe, montrent par ligne, dans l'ordre, la référence, l'article, la quantité, le PU HT, la remise (« — » sans remise), le taux de TVA et le total HT, sans PU TTC ni total TTC par ligne ; »
- Maquette / cahier : colonne du taux « estMarge(M, l) ? 'Marge' : tauxTxt(l.t) » (`maquette/demo/app-zip.js`, ligne 205) ; récapitulatif « T.t === 0 && occasion ? 'Marge' : tauxTxt(T.t) » (ligne 221) ; pied « Régime particulier – Biens d’occasion : la TVA porte sur la marge et n’est pas indiquée sur la facture. » (ligne 241). Cahier : « factures sans TVA apparente, avec la mention « Régime particulier – Biens d'occasion » (art. 242 nonies A de l'annexe II du CGI). » (EF-M08-15).
- Nature : Point non tranché
- Proposition : pour un professionnel, la maquette imprime un PU HT et une « base HT » égaux au TTC, ce qui est faux. Toute ligne à 0 % d'un document qui a un objet d'occasion s'appelle « Marge », un export compris. Question : A) modèle P1 (TTC, sans HT) pour toute ligne sur la marge, même à un professionnel (recommandé) ; B) colonnes HT gardées avec « HT = TTC ». La mention exacte de l'art. 242 nonies A est à relire sur Légifrance.

### VEN-10 · Calcul de la marge : frais, globalisation, option
- Règle actuelle : aucune (nouveauté).
- Maquette / cahier : code « m = c.ttc - o.pa - (o.fr || 0) » (`maquette/demo/app-occasion.js`, ligne 117), avec `fr: 0` toujours (`maquette/demo/app-livre.js`, ligne 287) ; cahier « marge calculée objet par objet depuis le registre tenu dans Piliqi (prix de vente moins prix d'achat facturé) » puis « Globalisation facultative par période de déclaration (art. L. 252-14) : un excédent d'achats se reporte, sans remboursement. Option pour le régime général, opération par opération (art. L. 252-8). » (EF-M08-15).
- Nature : Point non tranché
- Proposition : retirer les frais du calcul (le cahier dit « prix d'achat ») ; je ne suis pas sûr de la règle légale sur les frais de remise en état, à vérifier au BOFiP. La globalisation et l'option n'ont ni écran ni règle : décider si PILIQI les propose, ou seulement le calcul objet par objet (recommandé pour commencer).

---

## C. Textes de loi et régime de TVA

### VEN-11 · Articles du CIBS dès le 01/01/2027
- Règle actuelle : `outillage.md` — « un lot du 01/01/2027 relit sur Légifrance les articles cités dans les mentions, et un lot de décembre 2027 livre la table des mentions datée du 01/01/2028 (articles du CIBS). » ; `prix-et-tva.md` — « avec la mention « TVA non applicable, art. 293 B du CGI ». »
- Maquette / cahier : « Aides, règles et contrôles citent l'article du CIBS avec l'ancien article du CGI (L. 252-12 pour la marge, L. 213-151 pour les taux des DOM, L. 213-98 pour les soins médicaux) ; les annexes II à IV du CGI (déductions, mentions des factures, cadeaux) et le format des factures restent cités dans le CGI ; une facture peut renvoyer au CGI jusqu'au 30/06/2028. » (`cahier/1-cahier-des-charges.md`, § 3, ligne 145). Les écrans recopiés du magasin citent encore le CGI seul (« Exonération de TVA, article 262 I du CGI », `maquette/demo/app-vente.js`, ligne 17).
- Nature : Changement voulu
- Proposition : les mentions des factures peuvent garder le CGI jusqu'au 30/06/2028 : la bascule de PILIQI au 01/01/2028 tient. Les aides et messages, eux, citent « CIBS + ancien CGI » dès le 01/01/2027. Le cahier ne donne pas le numéro CIBS de 293 B, 262 I, 262 ter I, 294, 259-1° et 256 C : à chercher sur Légifrance. Source du 30/06/2028 à vérifier (BOI-RES-TVA-000253).

### VEN-12 · Régime simplifié : exception de l'exercice décalé (autre thème)
- Règle actuelle : `societe-et-magasins.md` — « le régime simplifié n'existe plus depuis le 1er janvier 2027 (loi n° 2025-127 du 14/02/2025, art. 38) et est retiré de PILIQI sans transition) »
- Maquette / cahier : cahier « Seule exception : un exercice décalé ouvert en 2026 reste au régime simplifié jusqu'à sa clôture en 2027. » (EF-M01-03, ligne 428) et « Régime simplifié agricole maintenu. » (EF-M08-03, ligne 684). L'écran des réglages fiscaux de la maquette ne propose que mensuel, trimestriel et franchise (`maquette/demo/app-real3.js`, `REGIMES`).
- Nature : Maquette contre cahier
- Proposition : le simplifié agricole ne concerne pas les magasins de PILIQI. Pour l'exercice décalé : A) un message « votre TVA de 2027 suit encore le régime simplifié jusqu'à la clôture » sans calcul de CA12 (recommandé) ; B) gérer le simplifié transitoire ; C) rien. L'entrée en vigueur de l'art. 38 est à relire sur Légifrance.

### VEN-13 · Dépassement des seuils et arrondi de la CA3 (autre thème)
- Règle actuelle : `societe-et-magasins.md` — « l'« À faire » de l'espace de la société le dit une fois par année au propriétaire et à l'administrateur qui peut modifier les réglages fiscaux »
- Maquette / cahier : « RG-M01-05 : dépassement des seuils en cours d'année : passage d'office à la CA3 mensuelle. » (ligne 451) ; « RG-M08-01 : montants déclarés arrondis à l'euro ; l'écart d'arrondi va sur un compte paramétrable. » (ligne 706).
- Nature : Changement voulu
- Proposition : PILIQI ne voit ni les acquisitions taxables ni les ventes faites ailleurs : un passage d'office se tromperait. Recommandé : le passage d'office reste au dossier du cabinet ; PILIQI garde son alerte. L'arrondi à l'euro ne vaut que pour la CA3 (étape 5) ; la TVA à payer de PILIQI reste en centimes.

---

## D. Caisse sécurisée et clôtures

### VEN-14 · Aucun ticket Z le dimanche
- Règle actuelle : `caisse-et-clotures.md` — « Un ticket Z est produit chaque jour du calendrier, dimanches et jours de fermeture habituelle compris, à partir de la première vente du magasin, même à zéro, tant que le magasin n'est pas fermé, et numéroté selon l'année de la journée clôturée. »
- Maquette / cahier : « const estOuvre = j => new Date(j + 'T12:00:00').getDay() !== 0; » (`maquette/demo/app-mag.js`, ligne 61), utilisé par `joursDeVente` (`maquette/demo/app-mag2.js`, ligne 10). L'image `modeles/ecrans/magasin/011-clotures-de-caisse-magasin-mtr.webp` n'a pas de Z les 07, 14, 21 et 28/11/2027 (des dimanches).
- Nature : Écart probable de la maquette
- Proposition : garder la règle ; un Z à zéro chaque dimanche. Corriger la maquette et refaire l'image 011.

### VEN-15 · Contenu d'une clôture appauvri
- Règle actuelle : `caisse-et-clotures.md` — « les encaissements par mode de paiement, contre-passations déduites, chaque paiement comptant dans une seule clôture : celle du jour où il est enregistré, ou la suivante s'il l'est après la clôture de ce jour ; » et « le crédit d'avoir utilisé, à part des encaissements ; »
- Maquette / cahier : « const tk = somme(T.filter(x => x.ty === 'ticket')), fa = somme(T.filter(x => x.ty === 'facture')), av = somme(A2); » puis « const P = M.pays.filter(p => p.at === j), enc = {}; » (`maquette/demo/app-mag2.js`, fonction `cloturesDe`, lignes 71 et 72).
- Nature : Écart probable de la maquette
- Proposition : la maquette mêle particuliers et professionnels, n'a ni détail par taux, ni crédit d'avoir utilisé, et compte un paiement au jour même sans « ou la suivante ». Garder la règle sur l'écran recopié.

### VEN-16 · Caisse « certifiée » contre attestation de l'éditeur
- Règle actuelle : `caisse-et-clotures.md` — « Une attestation de l'éditeur par magasin, même pour plusieurs magasins d'une même société. »
- Maquette / cahier : « Logiciel de caisse certifié · Z transmis chaque soir » (`maquette/demo/app-fin2.js`, ligne 435) ; « Données transmises par la caisse certifiée : rien à lire ni à ressaisir. » (`maquette/demo/app-fin3.js`, ligne 304) ; cahier « registre des dépôts, Z de caisse certifiés. » (EF-M18-17, ligne 1068). Le tableau légal du cahier (§ 3) n'a aucune ligne sur la caisse sécurisée (art. 286 I 3° bis du CGI).
- Nature : Point non tranché
- Proposition : le cahier et la maquette disent « certifiée » ; PILIQI n'a pas de certificat. Droit vérifié : la LF 2025 (art. 43) avait supprimé l'attestation de l'éditeur (BOI-ACTU-2025-00075) ; l'art. 125 de la loi n° 2026-103 du 19/02/2026 la rétablit, « à compter du 21 février 2026 » (BOI-ACTU-2026-00073 du 25/03/2026). La règle de PILIQI tient donc. Recommandé : garder l'attestation ; écrire « caisse sécurisée » partout ; corriger EF-M18-17 ; ajouter la ligne au § 3 du cahier. Le numéro de l'article après la recodification du 01/01/2027 reste à relire sur Légifrance. Question à l'éditeur : viser aussi un certificat plus tard (oui ou non).

### VEN-17 · Journal des événements de la caisse
- Règle actuelle : `caisse-et-clotures.md` — « S'inscrivent : l'abandon d'une vente, chaque ligne retirée, chaque baisse du prix d'une ligne avant validation (du prix d'avant sa saisie au prix saisi), et chaque clôture du jour avec son numéro et ses totaux. »
- Maquette / cahier : les seuls événements écrits sont « journalMag(M, 'Abandon de vente' », « 'Ticket émis' », « 'Facture émise' », « 'Paiement enregistré' », « 'Avoir émis' », « 'Contre-passation d’un paiement' », « 'Caisse fermée' », « 'Clôture de la journée' » et « 'Export du journal' » (`maquette/demo/app-mag.js` et `app-mag2.js`, fonction `journalMag`).
- Nature : Écart probable de la maquette
- Proposition : ajouter à la maquette la ligne retirée et la baisse de prix, obligatoires. Les autres gestes ont déjà leur propre chaîne dans PILIQI (tickets, factures, avoirs, paiements) ; les garder en double n'est pas demandé. L'export du journal : à décider (recommandé : oui, il est prévu par le référentiel des caisses sécurisées, à vérifier).

---

## E. Facture électronique et e-reporting

### VEN-18 · E-reporting « pas encore transmis » contre « Transmis »
- Règle actuelle : `facture-electronique.md` — « Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées. »
- Maquette / cahier : magasin, au 03/12/2027 : « Ils ne sont <b>pas encore transmis</b> : la transmission s’ouvrira avec la plateforme, à l’étape 2. » (`maquette/demo/app-listes.js`, ligne 528) et « Pas encore transmise : la plateforme agréée se connecte à l’étape 2. » (`maquette/demo/app-mag.js`, ligne 495) ; société et cabinet : puce « Transmis » (`maquette/demo/app-soc.js`, ligne 493) et « Le e-reporting de ces ventes est parti par la plateforme agréée. » (`maquette/demo/app-fin3.js`, ligne 304) ; cahier « émission et e-reporting des PME au 1er septembre 2027 » (ligne 14).
- Nature : Maquette contre cahier
- Proposition : à la date de la maquette, l'e-reporting est obligatoire : les écrans du magasin doivent montrer l'état réel (déposé, accusé de réception, rejeté). « L'étape 2 » est un mot de chantier : il ne s'affiche jamais à un client.

### VEN-19 · Une seule plateforme (SUPER PDP) ou plusieurs
- Règle actuelle : `facture-electronique.md` — « Facture électronique (SUPER PDP) : chaque société a une seule connexion, faite par son propriétaire, à l'entreprise SUPER PDP de son SIREN, et chaque magasin son adresse de réception (SIREN_SIRET). »
- Maquette / cahier : « La plateforme agréée de facturation électronique elle-même : Piliqi se connecte à une ou plusieurs plateformes agréées. » (ligne 61) ; « Recevoir les factures électroniques d'une ou plusieurs plateformes agréées, aux formats UBL, CII et Factur-X, sans OCR. » (EF-M03-02, ligne 510).
- Nature : Point non tranché
- Proposition : A) SUPER PDP seule pour les sociétés ; plusieurs plateformes seulement en réception, côté cabinet, pour ses clients hors PILIQI (recommandé) ; B) plusieurs plateformes partout.

### VEN-20 · Calcul de l'e-reporting dans la maquette
- Règle actuelle : `facture-electronique.md` — « Une vente à un professionnel non assujetti entre dans l'e-reporting du jour, comme une vente à un particulier ; » et « un paiement partiel se répartit entre les taux de service au prorata des TTC du document d'origine, restant après un avoir, en parts calculées en cumul dans l'ordre des taux, arrondies chacune au centime le plus proche (un demi-centime au centime supérieur), leur somme égalant le paiement ; » ; `caisse-et-clotures.md` — « un export ou une livraison vers un DOM à un particulier s'y range parmi les opérations non soumises à la TVA en France, au taux 0 % ».
- Maquette / cahier : « (x.cl == null || (M.clients.find(c => c.id === x.cl) || {}).type === 'part') » ; « const serv = l.ref === 'Service', k = (serv ? 'TPS1' : 'TLB1') » ; « const encServ = M.pays.filter(p => p.at === j && p.al.some(a => servIds.has(a.f))).reduce((s, p) => s + p.m, 0); » (`maquette/demo/app-mag2.js`, fonction `ereportsDe`, lignes 116 à 124).
- Nature : Écart probable de la maquette
- Proposition : la maquette compte tout le paiement d'un document qui a un service, sans prorata ni ventilation par taux ; ignore la nature (export à un particulier en TLB1, pas en TNT1) ; n'a pas de motif à 0 %. Garder les règles.

### VEN-21 · Facture électronique reçue : totaux verrouillés ou remplacés
- Règle actuelle : `facture-electronique.md` — « les cas non gérés (quantités décimales, unités de poids ou de volume, remises de pied de facture) passent en saisie manuelle ; » ; `prix-et-tva.md` — « PILIQI propose le HT de chaque ligne (quantité × PU HT, remise déduite, arrondi une fois) et la TVA de chaque taux (total HT du taux × taux, arrondi une fois) ; la personne les remplace par ceux de la facture. »
- Maquette / cahier : « RG-M03-02 : les totaux HT, TVA et TTC d'une facture électronique ne se modifient pas ; seule la ventilation par compte peut changer. » (ligne 524).
- Nature : Point non tranché
- Proposition : recommandé : un brouillon d'achat importé d'une facture électronique prend ses totaux de la facture, sans les proposer ni les laisser changer, même en saisie manuelle de ses lignes. À recouper avec le thème « Achats et stock ».

### VEN-22 · TVA sur les encaissements : lettrage du cabinet ou paiements de PILIQI
- Règle actuelle : `facture-electronique.md` — « les paiements de particuliers pour des services, sans option pour les débits, se déclarent dans l'e-reporting des paiements, agrégés par jour d'encaissement : le montant encaissé TTC, ventilé par taux de TVA »
- Maquette / cahier : « TVA sur les encaissements : base calculée depuis les règlements lettrés des prestations, ventilée par taux. » (EF-M08-02, ligne 683).
- Nature : Point non tranché
- Proposition : deux calculs donneraient deux bases. Recommandé : pour les ventes d'un magasin PILIQI, la CA3 du cabinet reprend la répartition de PILIQI (celle de l'e-reporting) ; le lettrage ne sert qu'aux ventes faites hors de PILIQI.

---

## F. Documents de vente, paiements, droits

### VEN-23 · « Émettre et encaisser » : un seul mode, pas de crédit d'avoir
- Règle actuelle : `documents-de-vente.md` — « Une facture ou un ticket fait hors de la caisse s'émet et s'encaisse d'un seul geste (« Émettre et encaisser »), en un ou plusieurs modes, en tout ou en partie. » ; `paiements-et-avoirs.md` — « il s'affiche comme le mode « Avoir » (le crédit du client, imputé d'office, ou un bon d'avoir, dont on saisit le numéro) »
- Maquette / cahier : une seule liste « fx.sel('mode', 'Mode de paiement', » (`maquette/demo/app-mag.js`, ligne 499) ; « fiRefuse('Le montant va de 0,01 € au total de la facture.') » (ligne 506) ; le formulaire annonce « Crédit disponible pour ce client : ${enEuros(credit)} (sera appliqué automatiquement). » (`maquette/demo/app-vente.js`, ligne 82), mais `F.femet` n'impute rien.
- Nature : Écart probable de la maquette
- Proposition : garder la règle : plusieurs parts, crédit d'avoir imputé d'office, plafond au restant dû après ce crédit.

### VEN-24 · Nature de l'opération codée en dur, mentions absentes du PDF
- Règle actuelle : `documents-de-vente.md` — « toutes les mentions (catégorie de l'opération, option pour les débits, franchise ou exonération, pénalités, indemnité forfaitaire, escompte, conditions de paiement) » ; `caisse-et-clotures.md` — « Le PDF reproduit le document tel qu'émis ; une réimpression porte la mention « Duplicata » ; »
- Maquette / cahier : fiche « ['Nature de l’opération', 'Vente en France'] » (`maquette/demo/app-mag.js`, ligne 488) ; PDF « 'Nature de l’opération : vente en France' » (`maquette/demo/app-zip.js`, ligne 186), alors que la nature est enregistrée (`nat: B.nat`, `app-vente.js`, ligne 474).
- Nature : Écart probable de la maquette
- Proposition : le PDF de la maquette n'a ni mention d'exonération ou de franchise, ni « Date de la livraison ou de la prestation », ni « Duplicata ». Garder les règles ; la fiche et le PDF lisent la nature enregistrée.

### VEN-25 · Facture émise depuis l'espace de la société, HT × taux
- Règle actuelle : `societe-et-magasins.md` — « Une société sans magasin ne vend rien et n'est jamais facturée (étape 12) » ; `CLAUDE.md` — « Toute vente (ticket, facture, avoir ou devis) se calcule une seule fois, à son enregistrement, depuis les prix TTC, ligne par ligne » ; `documents-de-vente.md` — « En tête, le magasin qui vend (nom, adresse, SIRET, coordonnées). »
- Maquette / cahier : écran 086 « Ventes » (jmorel, srenaud, drak), bouton « Nouvelle facture », saisie « Montant HT (€) » et « const tv = tvr(ht, r) » (`maquette/demo/app-soc.js`, lignes 489 à 508), avec « const tvr = (ht, r) => rnd(ht * r / 100); » (`maquette/demo/app-core.js`, ligne 58) ; texte « envoyée par la plateforme agréée (facture électronique obligatoire pour les PME depuis le 1er septembre 2027) » (ligne 502). Pour une société à magasins, « Facture à un professionnel » (`maquette/demo/app-fin2.js`, ligne 416), vue que je n'ai trouvée dans aucun menu (à vérifier). Cahier : « Factures de vente émises dans Piliqi | Espace société » (ligne 203) ; `COMPTES.md`, pour une société sans magasin : « ses ventes, ses achats, sa banque, ses finances (charges, TVA, trésorerie, impôts…) ; ».
- Nature : Point non tranché
- Proposition : la fonction est voulue (cahier, `COMPTES.md`, écran) ; sa forme n'est pas tranchée. Recommandé : A) l'ouvrir aux sociétés sans magasin seulement, avec ses règles à écrire : base du calcul (HT par ligne, comme la maquette, ou TTC selon la règle de PILIQI), série de numéros, mentions, PDF, facture électronique et e-reporting ; B) jamais pour une société qui a des magasins, car elle contournerait le magasin et la caisse sécurisée (retirer « Facture à un professionnel » de `socVentesShop`). La règle de `societe-et-magasins.md` se réécrit avec.

### VEN-26 · L'administrateur ne vend jamais (autre thème)
- Règle actuelle : `comptes-et-equipe.md` — « Il ne vend pas, sauf si le propriétaire lui coche les autorisations de vente (créer et émettre un ticket ou une facture, enregistrer un encaissement, vendre sans stock) »
- Maquette / cahier : « vente: resp || vend » (`maquette/demo/app-mag.js`, ligne 178, fonction `droitsMag`).
- Nature : Écart probable de la maquette
- Proposition : garder la règle ; la maquette lit l'autorisation cochée pour l'administrateur.

---

## G. Fonctions de PILIQI que la maquette ne montre plus

### VEN-27 · Preuves d'exonération, rappels et régularisation à 150 jours
- Règle actuelle : `prix-et-tva.md` — « Une vente hors de l'Union européenne sans sa preuve de douane (MRN ou CN23) est en orange dans l'« À faire » jusqu'au 30e jour après la date de la facture, puis en rouge à partir du 31e, en jours du calendrier du magasin » et « Sans preuve de sortie 150 jours après la vente, une vente exonérée se régularise par un avoir sans retour en stock et une facture à la TVA française au même prix TTC, sauf si le client accepte de payer la TVA en plus. »
- Maquette / cahier : seulement « la preuve d’export (MRN ou CN23) est à conserver. » (`maquette/demo/app-vente.js`, ligne 17), l'autorisation « 'facture.justifier': 'Factures : noter les preuves d’exonération et les bordereaux de détaxe' » (`maquette/demo/app-auts.js`, ligne 19) et le libellé « ['preuve à fournir', 'preuves à fournir'] » (`maquette/demo/app-real3.js`, ligne 273). Je n'ai trouvé ni champ pour noter la preuve, ni rappel à 30 et 31 jours, ni régularisation à 150 jours.
- Nature : Fonction de PILIQI retirée
- Proposition : probablement un oubli de la maquette : remettre le champ de la preuve sur la fiche de la facture, le rappel et la régularisation.

### VEN-28 · Détaxe des voyageurs
- Règle actuelle : `paiements-et-avoirs.md` — « Le remboursement de la TVA au voyageur après le visa d'un bordereau de détaxe n'est pas un retour : c'est une opération de caisse à part, signée et chaînée, liée au ticket et au bordereau, comptée à part dans la clôture du jour (étape 3). »
- Maquette / cahier : le mot n'apparaît que dans l'autorisation (`maquette/demo/app-auts.js`, lignes 19 et 58). Les chaînes du registre sont « const CHAINES = ['Tickets', 'Factures', 'Avoirs', 'Paiements', 'Clôtures', 'Événements']; » (`maquette/demo/app-mag2.js`, ligne 153).
- Nature : Fonction de PILIQI retirée
- Proposition : remettre le n° du bordereau, la date du visa, l'attente dans l'« À faire » et le remboursement compté à part dans la clôture.

### VEN-29 · Devis de dépannage à domicile
- Règle actuelle : `documents-de-vente.md` — « Chaque devis à un particulier porte alors : le lieu de l'intervention, obligatoire et prérempli avec l'adresse du client »
- Maquette / cahier : le réglage existe (« 'Dépannage, réparation ou entretien à domicile' », `maquette/demo/app-mag2.js`, ligne 429), mais le formulaire du devis est remplacé par « function pgDevisForm(d, g, D, M, r) { return pgVenteForm('devis', d, g, D, M, r); } » (`maquette/demo/app-vente.js`, ligne 486), qui n'a ni lieu ni case « Devis signé chez le client » (l'ancien formulaire de `app-mag.js`, ligne 412, les avait). Le PDF ne les imprime pas.
- Nature : Fonction de PILIQI retirée
- Proposition : oubli de la refonte : remettre le lieu, « Devis gratuit » ou « payant », la case « signé chez le client » et la page de rétractation.

---

## H. Point ouvert

### VEN-30 · Acomptes reçus avant la facture
- Règle actuelle : aucune règle sur les acomptes dans les cinq fichiers.
- Maquette / cahier : « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. » (`maquette/demo/app-vente.js`, ligne 26) ; le cahier lettre « 3 factures, 3 règlements dont un acompte » (test R12, ligne 1418).
- Nature : Point non tranché
- Proposition : je crois que la TVA d'un acompte est exigible à son encaissement, pour un bien comme pour un service, depuis 2023 (à vérifier). Question : A) enregistrer l'acompte (facture d'acompte, TVA, e-reporting) ; B) le refuser dans PILIQI, avec ce message (recommandé pour l'instant, en le disant à l'éditeur).

---

## I. Fonction de PILIQI absente des écrans (suite)

### VEN-31 · Clôtures mensuelle et d'exercice, archive signée
- Règle actuelle : `caisse-et-clotures.md` — « À la fermeture définitive d'un magasin (cessation, cession) : clôtures mensuelle et de l'exercice et archive signées finales. » et « À la résiliation de la société : clôtures journalière, mensuelle et de l'exercice et archive signées finales, automatiques. »
- Maquette / cahier : les écrans du magasin ne montrent que les clôtures du jour (`cloturesDe`). La clôture mensuelle n'apparaît qu'en ligne du journal d'audit : « 'Clôture mensuelle du registre' » (`maquette/demo/app-real4.js`, ligne 458). Je n'ai trouvé ni clôture d'exercice ni archive signée dans un écran.
- Nature : Fonction de PILIQI retirée
- Proposition : ces clôtures ne sont pas encore codées dans PILIQI non plus. Recommandé : ajouter à la maquette leur liste, leur fiche et le téléchargement de l'archive signée, à côté des clôtures du jour.

---

## Nouveautés sans règle

- Vente d'objets d'occasion sur la marge : objet unique (stock 0 ou 1), prix à fixer avant la vente, registre et livre de police.
- Dépôt-vente : commission ou marge (EF-M08-16).
- Recharges vendues au nom de l'opérateur : débours, compte 467 (EF-M08-16).
- Ventes à distance dans l'Union : seuil de 10 000 €, OSS, TVA du pays de l'acheteur (EF-M08-18).
- Bonus réparation à recevoir de l'éco-organisme (`app-fin3.js`, lignes 291 et 303).
- Boutique en ligne (`app-fin2.js`, ligne 416).
- Z de caisse envoyé chaque soir au cabinet, en données (`app-fin2.js`, ligne 425).
- Suivi des pièces par le cabinet (état « Traitée », question à la société).
- Archive ZIP des PDF émis, pour le cabinet (`app-zip.js`).
- Taux des DOM 1,75 % et 1,05 % (EF-M08-17).
- Rapprochement de l'e-reporting et de la CA3 (EF-M08-12).
- Accord de la société sur sa CA3.
- Compteurs, totaux de sélection et colonnes « PV HT », « Marge HT », « Valeur du stock » des listes.
- Facture de vente émise depuis l'espace de la société (VEN-25).
