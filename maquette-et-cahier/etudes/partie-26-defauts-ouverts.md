# Défauts des études laissés ouverts : vérification

Relecture du 14/12/2026. Rien n'a été modifié dans la maquette, le cahier, les règles ni le dépôt.

Méthode :
- point de départ : `etudes/partie-26.md`, « Défauts des études 2 à 25 laissés ouverts », puis le texte de chaque défaut dans l'étude de sa partie (§ 6) ;
- chaque règle est citée telle qu'elle est aujourd'hui dans `/home/user/piliqiediteur/.claude/rules/`, avec son numéro de ligne actuel (les numéros des études sont souvent périmés) ;
- les images ont été lues par le texte de leur corps (`defauts-ouverts/corpus/`, tiré des 3 651 pages HTML de `en-cours/images-module-*`), sans les pages « depart-* », qui montrent l'écran tel qu'il était. Un repère dans un bandeau ne suffit pas : chaque conclusion « Réglé » s'appuie sur le corps de la page ;
- les numéros d'exemple (SIREN, TVA, EAN, codes d'activité) n'ont pas été relevés.

Comptes : 40 défauts. 34 réglés (13 par une page dessinée, 21 tenus par une règle ou par le cahier), 1 plus dû, 3 à dessiner, 2 à écrire. Le point 4 ajoute 1 page à dessiner, hors de ces 40 défauts.

## 1. Tableau

| Défaut | Texte court | Conclusion | Preuve |
|---|---|---|---|
| F13.3 | 209 : « Statut : Validée » écrit pour tout client, « 0 » établissement pour Atelier Morel et Hôtel des Tilleuls | Réglé par `images-module-13/R13.1-accueil-proprietaire` (209 et 110 fondus en une seule page) | Le bloc « Vos dossiers » donne l'état « Active » lu par le lien, puis « 1 établissement ouvert » (0427) et « 2 établissements ouverts » (0512). Règles : `isolation-cabinets.md` l. 22 et l. 33 (le seul état de la société) |
| F13.10 | 219 : rôles « Expert-comptable signataire », « Comptable au quotidien », « Accès au dossier » | Réglé par `R13.4-membres`, `R13.4-equipes-des-dossiers` et `N13.2-equipe-du-dossier` | Les rôles affichés sont Signataire, Chef de mission, Collaboratrice comptable, Assistante, Gestionnaire de paie, Juriste et Responsable du dispositif. Règle : `equipe-du-cabinet.md` l. 25 et l. 33 à 40. Voir le point 4 (dossier 0655) |
| F13.14 | 215 : « Inscription à l'Ordre vérifiée · Le système », « Code d'activité contrôlé · L'éditeur » | Réglé par `R13.6-journal-d-audit` | Le journal porte « L'éditeur, sur l'annuaire de l'Ordre / Inscription à l'Ordre vérifiée » et « PILIQI, au répertoire Sirene / Code d'activité du cabinet contrôlé » ; `R25.1` va dans le même sens. Règle : `cabinets.md` l. 48 et l. 50 |
| F13.18 | Le propriétaire est signataire d'office de chaque dossier lié | Réglé par `N13.2-equipe-du-dossier`, `N13.2-dossier-sans-signataire-proprietaire` et `R13.4-equipes-des-dossiers` | Le dossier naît sans équipe et le propriétaire la compose. Maison Ferrand apparaît « Sans signataire », avec « Composez son équipe ». Règle : `equipe-du-cabinet.md` l. 57 |
| F13.20 | Le cabinet ouvre un établissement du client (`A.cabetab`) | Réglé par `images-module-16/R16.2-fiche-chef-de-mission` et `R13.3-dossiers-proprietaire` | La fiche modernisée (112) dit « Établissements ouverts : 1 » sans aucun bouton vers le panneau d'un établissement. Les pièces se lisent dans « Ventes et achats » (R14.1). Aucune ligne « Retiré » ne nomme ce retrait, mais le geste n'existe plus dans aucune page. Règle : `cabinets.md` l. 17 |
| F14.6 | « À vérifier » compte les factures d'achat en brouillon chez le client | Réglé par `images-module-14/R14.1-mois-par-mois` | La page porte « chiffres des journaux, sans brouillon » et « À vérifier compte les pièces sans suite à donner (papier manquant, question ouverte) ». Règles : `isolation-cabinets.md` l. 23 ; `developpement.md` l. 58 (`sans_fichier`) et l. 71 |
| F14.11 | Pas d'onglet « Ventes et achats » pour 0427 et 0512 ; une société « de services » perd les cases des achats ; `typeActivite` vaut « Commerce ou atelier » ou « Services » | **À dessiner** | L'onglet est dessiné en partie 14 (`R14.1-role-assistante`, `R14.1-avant-votre-lien`, `R14.1-mois-sans-piece`), et les achats se lisent pour 0512 comme pour tout client (`R14.1-avant-votre-lien` : « F-2026-0301 Facture d'achat », Hôtel des Tilleuls). Mais 92 pages dessinées ensuite (parties 16, 17, 18, 23 et 26) n'ont toujours pas l'onglet pour ces deux dossiers. Les dossiers 0633, 0641, 0655 et 0702 l'ont sur toutes leurs pages, des parties 13 à 26 : le manque est propre à 0427 et 0512. L'écran 100 dit encore « Type d'activité Commerce ou atelier » sur 5 pages. Règles : `cabinets.md` l. 17 et 25 ; `isolation-cabinets.md` l. 23 ; `inscription-et-verification.md` l. 60 à 62. Consigne au § 2 |
| F15.5 | La question sur une pièce ne prévient que le propriétaire et personne ne peut y répondre | Réglé par `images-module-15/N15.5-fiche-de-la-piece`, `N15.5-questions-de-votre-comptable` et `E15.6-001-a-faire-question-du-comptable` | Tout compte qui voit la pièce lit la question et y répond, et elle figure dans son « À faire ». Règles : `comptes-et-equipe.md` l. 70 ; `echanges-cabinet-client.md` l. 24 |
| F16.10 | « Les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement » | **À dessiner** (reste sur 141) | Corrigé sur 137 et 138, ainsi que sur la synthèse du dossier 0388 (`R16.4-recettes-et-depenses`, `R17.3-declaration-2035-preparee`, `R16.1-synthese-client-non-lie`). La phrase reste dans le corps de `images-module-15/R15.1-echanges-dossier-non-relie` (141). Règles : `production-comptable-du-cabinet.md` l. 26 ; `comptabilite.md` l. 90. Consigne au § 2 |
| F16.18 | Tuile TVA affichée sans condition (111, 142) | Réglé par `R16.1-synthese-tenue-par-mon-cabinet`, `R16.1-synthese-societe-suspendue` et `Q16.2-tuiles-et-graphique-de-la-synthese` | La tuile TVA ne s'affiche que si le comptable voit la TVA de la société. Règles : `declaration-de-tva.md` l. 23 ; `cabinets.md` l. 24 |
| F18.11 | Bulletins calculés et publiés dans PILIQI (222) | Réglé par `images-module-18/R18.2-paie-et-dsn-*` | « Calculer » et « Publier » sont retirés, et la carte devient « Pièces déposées le 26/11/2027 par Sarah V. … PILIQI ne calcule aucun bulletin ». Aucun reste dans le corps d'une page. Règle : `missions-du-cabinet.md` l. 19 |
| F18.13 | 20 000 € de dividendes d'un gérant majoritaire sans avertissement ; rien sur la 2777, l'IFU ni le délai de neuf mois (224, 085) | Réglé par `R18.3-juridique-fenetre-distribution` (224) et `E18.4-associes-et-dividendes-distribution-et-2777` (085, cadre « Ajout ») | On y trouve l'avertissement des cotisations pour S. Renaud, la mise en paiement sous neuf mois, la 2777, l'IFU au 15/02 et « PILIQI ne calcule ni… ». Règle : `missions-du-cabinet.md` l. 37 à 41 |
| F18.19 | L'écriture de paie est passée seule à la publication | **À dessiner** | Le mauvais geste est retiré (R18.2, « Retiré · Bulletins publiés et Publier »). En revanche, le bandeau de `N18.1-cabinet-deposer-les-pieces-de-paie` (l. 8) annonce « Saisir l'écriture de paie », qui n'est ni dans le corps de cette page ni dans aucune page R18.2. Règles : `missions-du-cabinet.md` l. 22 ; `comptabilite.md` l. 26. Consigne au § 2 |
| F20.4 | `F.achpiece` ne garde que le nom du fichier : la maquette perd le fichier | Plus dû (`nouveau-piliqi.md` l. 15 : la base dans le navigateur s'arrête) | L'écran que demandait l'étude est dessiné : `images-module-20/E20.2-fiche-achat-piece-et-documents-joints` (« 1 · facture-F93283.pdf PDF · 412 Ko … Télécharger ») et les pages N20.2 |
| F13.4 | « Factures à encaisser » du cabinet parcourt tous les documents | Tenu | `developpement.md` l. 37 et l. 55 (`totaux_a_encaisser`) ; `isolation-cabinets.md` l. 22 |
| F14.5 | Les indicateurs du mois relisent toutes les pièces | Tenu | `developpement.md` l. 71 (« Mois par mois » additionne les totaux ; « aucune pièce n'est relue ») et l. 58 |
| F18.22 | Le solde du 455 parcourt toute la comptabilité | Tenu | `developpement.md` l. 89 (« aucune lecture ne parcourt les écritures »), l. 90 (`soldes_comptes_jour`) et l. 97 (« le compte courant d'associé dans `soldes_comptes_jour` ») |
| F16.19 | Tables du dossier sans uuid ni clé vers le dossier, ni soldes ni index partiels | Tenu | `isolation-et-lectures.md` l. 46 (clés (societe_id, dossier_id, …), uuid) et l. 22 ; `developpement.md` l. 91 (`soldes_comptes_dossier_jour`) et l. 92 (index partiels) |
| F16.20 | `cahier/5` L37 : le cabinet lié n'exporte pas le FEC ; L53 : fiche d'un dossier lié jamais lue en direct | Tenu | `cahier/5` l. 1609 (le cabinet lié produit le FEC depuis le dossier de son client, C16.4) et L53 l. 2074 ; règles `comptabilite.md` l. 13 et `isolation-cabinets.md` l. 20. Reste mineur : le « But » de L37 (l. 1592) ne nomme que le propriétaire et l'expert-comptable déclaré, sans contredire la suite |
| F17.23 | Tables de la production sans uuid ni index partiels ; `documents_remis` sans `fec` ni `comptes_annuels` ; rectificative non liée ; `ca3_societe` et `honoraires_a_facturer` absentes | Tenu | `isolation-et-lectures.md` l. 46 (uuid des tables de la production) ; `developpement.md` l. 63 (index partiels) ; `declaration-de-tva.md` l. 42 (rectificative liée) ; `cahier/2/documents_remis.md` l. 22 et l. 26 ; `ca3_societe.md` et `honoraires_a_facturer.md` existent. Reste : `declarations_fiscales.md`, `temps_passes.md` et `lettres_mission.md` n'ont pas de colonne uuid, mais la règle l. 46 prime (`nouveau-piliqi.md` l. 33) |
| F17.25 | EDI-TDFC, dépôt direct au greffe, prélèvement SEPA des honoraires, « compte de prélèvement » | **À écrire** (reste à un endroit) | Corrigé aux endroits cités : `cahier/1` EF-M08-07 (l. 688), EF-M14-06 (l. 943), EF-M16-05 (l. 998), EF-M17-05 (l. 1025), § 30 (l. 1322) ; `cahier/5` L66 (l. 2212) et L68 (l. 2232) ; règles `declaration-de-tva.md` l. 30, `production-comptable-du-cabinet.md` l. 29 et 38. `cahier/5` L60 (l. 2139 à 2150) ne télétransmet que la CA3 et ne parle ni de liasse ni de greffe. Reste `cahier/1` l. 147, qui dit encore que PILIQI fait l'« EDI-TDFC par un partenaire EDI ». Texte au § 3 |
| F18.17 | Aucune table de la partie 15 du `cahier/2` n'a d'uuid | Tenu | `cahier/2`, partie 15 : les tables gardées ont toutes leur uuid (`associes`, `decisions_associes`, `distributions`, `lignes_distribution`, `dsn_societe`, `estimations_is`, `estimations_is_societe`, `pieces_paie`, `lignes_paie_mois`, `totaux_paie_mois`, `reglages_missions_societe`, `foyers_fiscaux`, `variables_paie`, `formalites`, `operations_juridiques`) ; les anciennes portent « ne se crée pas ». Règle : `isolation-et-lectures.md` l. 22 |
| F18.18 | `bulletin_paie` et `dsn` lisibles par tout compte qui lit « Mon cabinet » | Tenu | `isolation-cabinets.md` l. 54 ; `comptes-et-equipe.md` l. 67 et l. 71 et 72 (paie lue par le propriétaire et les comptes à qui il coche l'autorisation) ; `cahier/2/documents_remis.md` l. 26 |
| F18.24 | Calcul de la paie, coffre-fort, guichet unique, registres et signature, déclaration de revenus dans PILIQI | Tenu (le plan à 26 modules est plus dû) | `cahier/1` EF-M19-02, 03 et 05 (l. 1099 à 1102), EF-M20-07 à 09 (l. 1143 à 1145), EF-M22-07 (l. 1211) corrigés ; règles `missions-du-cabinet.md` l. 19, 34 et 47. Le plan à 26 modules (`PLAN-BASE-DANS-LE-NAVIGATEUR.md` l. 2797 à 2802 : `bulletin.calculer`, `registre.inscrire`, `formalite.deposer`) est plus dû (`nouveau-piliqi.md` l. 15) |
| F21.4 | `cahier/1` : « données supprimées ensuite avec une attestation », sans choix de la société | Tenu | `cahier/1` l. 1400 (« Effacer maintenant » au choix, sinon chaque délai légal, attestation de départ) ; `donnees-personnelles.md` l. 50 ; `caisse-et-clotures.md` l. 145 |
| F22.3 | `jetons_api` : empreinte unique dans tout le logiciel ; `envois_webhooks` : tentatives de 0 à 10 | Tenu | `cahier/2/jetons_api.md` l. 28 et l. 68 (pas d'unicité de l'empreinte) ; `envois_webhooks.md` l. 33 et l. 55 (0 à 7) ; `api-et-webhooks.md` l. 50 (sept essais) et l. 61 |
| F23.2 | Le mode « Paiement en ligne » manque à `ModePaiement.php` ; `cahier/8` dit « garder · rien » | **À écrire** | La règle tient le mode : `paiements-et-avoirs.md` l. 16 et l. 36 ; `caisse-et-clotures.md` l. 44. Mais `cahier/8/app-domain-facturation.md` l. 54 dit encore « garder · L22 · rien », `cahier/5` L22 (l. 1108) garde le fichier tel quel et L82 (l. 2481) dit « Code existant : aucun ». Le code actuel n'a que cinq cas (`app/Domain/Facturation/Enums/ModePaiement.php` l. 15 à 19). Texte au § 3 |
| F23.3 | `liens_paiement` : empreinte unique dans tout le logiciel, `montant` figé ; `paiements_en_ligne` : statuts « confirmé » et « contesté » seuls | Tenu | `cahier/2/liens_paiement.md` l. 27, 69 et 70 ; `paiements_en_ligne.md` l. 29 et 61 |
| F23.4 | `cahier/1` § 30 : aucune ligne pour le prestataire de paiement en ligne | Tenu | `cahier/1` l. 1332 (ligne « Prestataire de paiement en ligne ») |
| F25.1 | D6 : « Le code de ce courrier vous rendra l'accès et remettra à zéro votre double authentification » | Réglé par `images-module-25/F25.1-plus-de-code-proprietaire-le-code-du-courrier` (Correction proposée de D6) | Le corps de la page porte « Le code de ce courrier prouve que la demande vient de la société ; sept jours plus tard, sans opposition, l'éditeur vous rend l'accès… ». `E25.4` garde l'ancienne phrase, comme son bandeau le dit, puisque la correction est faite à part. Règle : `administration-de-l-editeur.md` l. 47 et 48 |
| F25.2 | Les messages de refus de l'éditeur nomment des commandes et des options et disent « magasin » | Réglé par les 16 pages `N25.8-*-refus` | Messages réécrits pour l'écran ; aucune commande, option ni « magasin » dans le corps des pages. Règle : `administration-de-l-editeur.md` l. 59 |
| F25.3 | `cahier/5` 2.6 : « Garde unique `web` » | Tenu | `cahier/5` l. 188 : deux gardes, `web` et `editeur` (L84) |
| F25.4 | `journal_editeur` : clés simples, ni chaîne ni terme | Tenu | `cahier/2/journal_editeur.md` l. 39 à 41 (chaîne HMAC, `expire_le`) et l. 52 (clé composée (societe_id, etablissement_id)) ; `administration-de-l-editeur.md` l. 35 |
| F25.5 | Seule l'empreinte du justificatif se garde | Tenu | `cahier/2/pieces_demande_recuperation.md` l. 8, 28 et 30 (chiffrées, effacées 30 jours après la décision) ; `caisse-et-clotures.md` l. 144 |
| F25.6 | Pas de registre des violations de l'éditeur | Tenu | `cahier/2/violations_editeur.md` ; `administration-de-l-editeur.md` l. 62 |
| F25.7 | Le filtre « Origine : L'éditeur » existe, mais aucune action de l'éditeur ni le bloc « Intervention de l'éditeur » | Réglé par `E25.1-journal-d-audit-actes-de-l-editeur`, `E25.1-journal-d-audit-intervention-de-l-editeur` et `F25.7-journal-d-audit-filtre-origine-l-editeur` | Sept actes ont pour auteur « L'éditeur ». Le bloc « Intervention de l'éditeur » donne la catégorie du motif et « Une question ? Contacter l'éditeur », et précise que « le nom de l'opérateur, la justification entière et la pièce ne s'affichent pas ». Règles : `emails-audit-fichiers.md` l. 46 ; `administration-de-l-editeur.md` l. 37 |
| F25.8 | `transmissions_propriete.demandee_par` obligatoire alors qu'un opérateur n'est pas un compte | Tenu | `cahier/2/transmissions_propriete.md` l. 22, 23, 37, 39 et 41 |
| F25.9 | Journaux du système gardés un an sur le fondement du décret n° 2021-1362 | Tenu | `administration-de-l-editeur.md` l. 67 (CNIL, délibération n° 2021-122, § 8) ; `cahier/2/journaux_systeme.md` |
| F25.10 | Une attestation par version, et non par version majeure | Tenu (et dessiné) | `cahier/2/attestations_editeur.md` l. 25 à 27 et l. 37 ; `administration-de-l-editeur.md` l. 64. Les pages `F25.10-attestation-version-majeure` (« Version majeure 1 (versions 1.x), mise en service : 1.4.0 ») et `E25.9` (date d'acquisition, « Établie par … représentant légal ») portent la correction |
| F25.11 | `cahier/8` garde `RegistreDesOperateurs` (L09) ; L84 dit « Code existant : aucun » | Tenu | `cahier/8/app-domain-tenancy.md` l. 181 et `config-et-outillage.md` l. 33 : « remplacer (L84) » ; `cahier/5` L84 l. 2520 : « les seize commandes `editeur:*` … ». Reste mineur : l. 2520 dit encore que `cahier/8` « est à corriger », alors qu'il l'est |

## 2. À dessiner

### Partie 14 · F14.11

**a) Onglet « Ventes et achats » absent de 92 pages**

Écrans de l'espace du cabinet, (d) à moderniser :
- 0427 Atelier Morel : 111 Synthèse, 112 Fiche, 113 Pièces, 115 Banque, 116 Écritures, 117 Comptes, 118 TVA, 119 Contrôles, 120 Conseil et IS, 121 Mission, 222 Paie et DSN ;
- 0512 Hôtel des Tilleuls : 123 Synthèse, 127 Banque, 130 TVA, 132 Conseil et IS, 224 Juridique ;
- avec les pages de saisie, d'édition, de clôture, de liasse, de livrables et de lettre de mission ouvertes depuis ces onglets.

Dans la barre d'onglets du dossier, insérer « Ventes et achats » entre « Pièces » et « Charges », comme sur `images-module-14/R14.1-mois-par-mois` (« Synthèse Fiche Pièces Ventes et achats Charges Banque … »). Rien d'autre ne change.

Chacune de ces pages est vue par un rôle qui lit les pièces : Claire D. (signataire), Paul R. (chef de mission), Inès B. (collaboratrice comptable) ou Sarah V. (assistante). Ligne du bandeau :

> Changé · l'onglet « Ventes et achats » s'ajoute entre « Pièces » et « Charges » : le cabinet lit les pièces des établissements de son client dans le dossier, et y lisent les pièces le signataire, le chef de mission, le collaborateur comptable, l'assistant et la consultation (cabinets.md l. 17 et l. 25 ; isolation-cabinets.md l. 23) (F14.11).

Deux façons de faire :
- reprendre chaque page ;
- ou, comme F26.21 l'a fait pour « Déconnexion », une page « Correction proposée » par partie, partant de `R16.1-synthese-tenue-par-mon-cabinet` pour la partie 16, de `R17.1-tva-preparee` pour la 17, de `R18.2-paie-et-dsn-dsn-a-deposer` pour la 18, de `R23.2-banque-versement-du-prestataire-affecte` pour la 23 et de `F26.2-fiche-chef-de-mission-atelier-morel` pour la 26. Chacune dirait que les autres pages listées prennent l'onglet à leur prochain dessin.

Pages à corriger (liste complète dans `defauts-ouverts/outils/sans-ventes.txt`) :
- 0427, partie 16 (26 pages) : N16.2-saisie-ecriture-desequilibree, N16.2-saisie-ecriture-mois-fige, N16.2-saisie-ecriture-prete, N16.2-saisie-ecriture-sans-piece, N16.3-balance-agee-et-relance, N16.3-lettrage-partiel, N16.3-lettrage-total, N16.5-edition-livre-journal, N16.5-editions-du-dossier, N16.6-fiche-ecriture-brouillard, N16.6-fiche-ecriture-validee, Q16.2-tuiles-et-graphique-de-la-synthese, R16.1-synthese-a-faire-de-la-comptabilite, R16.1-synthese-tenue-par-mon-cabinet, R16.2-fiche-chef-de-mission, R16.3-pieces-assistante, R16.3-pieces-tenue-par-mon-cabinet, R16.4-banque-tenue-par-mon-cabinet, R16.5-ecritures-brouillards, R16.5-ecritures-exercice-clos, R16.5-ecritures-validees-et-extourne, R16.6-comptes-balance, R16.6-comptes-clients, R16.6-comptes-fournisseurs, R16.6-comptes-grand-livre, R16.6-comptes-grand-livre-sans-mouvement.
- 0512, partie 16 (5 pages) : N16.4-importer-un-releve, N16.4-importer-un-releve-deja-importe, N16.4-releves-et-continuite, R16.1-synthese-lien-insuffisant, R16.4-banque-non-partagee.
- 0427, partie 17 (41 pages) : N17.1-cloture-etape-1-controles-bloquants à N17.1-cloture-etape-6-cloture-definitive (6 pages), N17.1-cloture-exercice-clos, N17.1-cloture-role-refuse, N17.2-liasse-deposee-et-notee, N17.2-liasse-preparee, N17.2-noter-le-depot-de-la-liasse, N17.3-attestation-refusee, N17.3-livrables-composer-et-attestation, N17.3-livrables-remis-et-remplaces, N17.3-remettre-au-client, N17.4-temps-passe-du-dossier-par-membre, N17.6-lettre-de-mission-envoyer-au-client-et-versions, N17.6-lettre-de-mission-modele-et-rubriques, N17.6-lettre-de-mission-signer-pour-le-cabinet, R17.1-tva-a-preparer, R17.1-tva-accord-donne, R17.1-tva-collaboratrice-prepare-sans-valider, R17.1-tva-envoyee-pour-accord, R17.1-tva-lettre-de-mission-non-signee, R17.1-tva-preparee, R17.1-tva-rectificative-a-la-baisse, R17.1-tva-rectificative-apres-la-date-limite, R17.1-tva-rejetee, R17.1-tva-rejetee-apres-l-echeance, R17.1-tva-remplace-un-depot, R17.1-tva-sans-chef-de-mission, R17.1-tva-teletransmise, R17.2-controles, R17.2-controles-assistante-lecture, R17.2-controles-collaboratrice-comptable, R17.2-controles-exercice-clos, R17.2-revision-cycles-et-visas, R17.4-mission-chef-de-mission, R17.4-mission-collaboratrice-son-temps, R17.4-mission-signataire-lettre-a-signer, R17.4-mission-temps-au-dela-du-budget.
- 0512, partie 17 (2 pages) : N17.1-cloture-societe-suspendue, R17.1-tva-societe-suspendue.
- 0427, partie 18 (11 pages) : F18.2-R16.2-fiche-chef-de-mission, F18.6-N17.6-lettre-de-mission-signer-pour-le-cabinet, F18.9-R16.1-synthese-tenue-par-mon-cabinet, R18.1-conseil-et-is-estimation-preparee, R18.1-conseil-et-is-estimation-remise, R18.1-conseil-et-is-taux-normal-conditions-non-cochees, R18.1-onglets-partage-ferme-paie, R18.2-paie-et-dsn-depot-remplace, R18.2-paie-et-dsn-dsn-a-deposer, R18.2-paie-et-dsn-dsn-deposee, R18.2-paie-et-dsn-dsn-rejetee.
- 0512, partie 18 (4 pages) : R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice, R18.1-onglets-societe-suspendue, R18.3-juridique-distribution, R18.3-juridique-fenetre-distribution.
- 0427, partie 23 (2 pages) : R23.2-banque-versement-du-prestataire-a-affecter, R23.2-banque-versement-du-prestataire-affecte.
- 0427, partie 26 (1 page) : F26.2-fiche-chef-de-mission-atelier-morel.

À laisser sans l'onglet, parce que Marc L., juriste, ne lit pas les pièces à ce seul titre (`equipe-du-cabinet.md` l. 40) : R18.3-juridique-comptes-approuves, R18.3-juridique-fenetre-formalite (0427) et R18.1-onglets-partage-ferme-juridique (0512).

**b) Écran 100 « Identité et paramètres fiscaux », (c) maquette unique : « Correction proposée »**

Page de départ : `images-module-14/E14.4-identite-en-lecture-seule`.

Ligne du bandeau :

> Changé · « Type d'activité Commerce ou atelier » devient « Type d'activité Entreprise » : les types d'activité de la société sont « Entreprise » et « Cabinet d'expertise comptable » (inscription-et-verification.md l. 60 à 62) (F14.11).

La valeur est celle que montre déjà `N25.4-fiche-societe-*` (fiche de la société vue par l'éditeur). Les autres pages de l'écran 100 qui portent l'ancienne valeur (`E7.9-identite-de-la-societe-mediateur`, `E8.7-identite-attestations`, `F8.1-identite-assurance-professionnelle`, `E9.9-identite-taille-de-l-entreprise`) la prennent à leur prochain dessin. Le libellé du champ est discuté au § 4.

### Parties 15 et 16 · F16.10

Écran 141 « Dr A. K. · Échanges », (d) à moderniser. Page à reprendre : `images-module-15/R15.1-echanges-dossier-non-relie`.

Changement dû à la règle :
- « Une fois relié, les onze mois de relevés arrivent d'un coup et sont catégorisés automatiquement : Assurance maladie, Urssaf, CARMF, loyer… » devient « Une fois la demande acceptée, et la banque partagée, vous lisez les relevés que le Dr A. K. importe ; PILIQI propose une catégorie pour chaque opération, que vous validez. », la phrase déjà dessinée sur `R16.1-synthese-client-non-lie` et `R16.4-recettes-et-depenses`.
- Ligne du bandeau : « Changé · la promesse … devient … : chaque classement proposé par PILIQI est validé par un rôle qui valide, et la banque entre par l'import de ses relevés (production-comptable-du-cabinet.md l. 26 ; comptabilite.md l. 90) (F16.10). »
- Le bandeau actuel dit que les phrases sont « gardées » : sa ligne « Changé · … gardent leurs phrases et leur bouton » est à retoucher en conséquence.

Pour la cohérence des données de la démonstration (aucune règle ne l'exige), le dossier 0388 est « Demande de lien reçue » dans `R13.4-equipes-des-dossiers` et `R16.1-synthese-client-non-lie`. Le bloc pourrait donc reprendre celui de R16.1 : « Le Dr A. K. demande à relier son espace PILIQI », « Demande de lien reçue le 01/12/2027 · expire le 08/12/2027 », boutons « Accepter » et « Refuser », au lieu de « … n'a pas encore relié son espace » et « Inviter le Dr A. K. à relier son espace ».

### Partie 18 · F18.19

Écran 222 « Atelier Morel · Paie et DSN », (d) à moderniser. Page de départ : `images-module-18/R18.2-paie-et-dsn-dsn-a-deposer`, vue par Sarah V., dont la ligne de rôle dit « saisit au brouillard ».

1. Dans la carte « Pièces de paie de novembre 2027 · déposées le 26/11/2027 », ajouter le bouton « Saisir l'écriture de paie ». Ligne du bandeau : « Ajout · « Saisir l'écriture de paie » ouvre la saisie au brouillard, le journal de paie déposé pour pièce ; aucune écriture de paie n'est passée seule (missions-du-cabinet.md l. 22 ; comptabilite.md l. 26) (F18.19). »
2. Ajouter une seconde page, partant de `images-module-16/N16.2-saisie-ecriture-prete` : la saisie ouverte par ce bouton, pièce « Journal de paie de novembre 2027 » jointe, montants repris des totaux du dépôt, état « Brouillard », validée ensuite par un rôle qui valide (comptabilite.md l. 26).
3. Mettre en accord `images-module-18/N18.1-cabinet-deposer-les-pieces-de-paie`. Son bandeau (l. 8) annonce un bouton qui n'est pas dans son corps : soit le dessiner après le dépôt, soit changer la ligne en renvoi vers la page R18.2 ci-dessus.

### Point 4, partie 13 : un même membre a deux rôles dans un dossier

Cette page s'ajoute aux 40 défauts.

Écran 219 « Équipe et droits », devenu « Membres et équipes », (d) à moderniser. Page à reprendre : `images-module-13/R13.4-equipes-des-dossiers`.
- Ligne « 0655 SARL Troc Multimédia » : Claire D. y est à la fois Signataire et Chef de mission. Or une personne n'a qu'un rôle par dossier parmi signataire, chef de mission, collaborateur comptable, assistant et consultation (`equipe-du-cabinet.md` l. 25).
- Changement proposé : la colonne « Chef de mission » passe de « CD Claire D. » à « PR Paul R. », ou à « — » (un dossier sans chef de mission est permis : `equipe-du-cabinet.md` l. 36).
- Ligne du bandeau : « Changé · Chef de mission de 0655 : une personne n'a qu'un rôle par dossier (equipe-du-cabinet.md l. 25). »
- Même correction dans `images-module-26/F26.2-fiche-collaboratrice-troc-multimedia`, bloc « Équipe du dossier » (« CD Claire D. Signataire », « CD Claire D. Chef de mission »).
- Recompter ensuite les rôles de Claire D. et de Paul R. sur `R13.4-membres`. Aujourd'hui, la ligne de Claire D. dit seulement « Signataire 6 dossiers », sans le rôle de chef de mission qu'elle tient sur 0641 dans le tableau des équipes.

## 3. À écrire

### F23.2 · le mode « Paiement en ligne » dans le code

La règle tient déjà le comportement (`paiements-et-avoirs.md` l. 16 et l. 36 ; `caisse-et-clotures.md` l. 44) : aucune règle n'est à écrire. Ce qui manque, c'est le point du code, dans le lot de la partie 23.

1. `cahier/5-plan-de-construction.md`, L82, ligne « Code existant » (l. 2481). Remplacer « aucun (`cahier/8-reprise-du-code-existant/` n'a aucune ligne pour L82) ; le lot écrit tout ce qu'il décrit. » par :
   > `app/Domain/Facturation/Enums/ModePaiement.php` (gardé par L22), où le lot ajoute le cas `PaiementEnLigne` ; le lot écrit tout le reste.
2. Même lot, « Ce que le lot écrit », nouvelle puce :
   > le cas `PaiementEnLigne` de `ModePaiement`, libellé « Paiement en ligne », avec son abréviation et sa phrase (« par paiement en ligne »), enregistré par PILIQI seul, jamais proposé à la saisie d'un paiement ni à la caisse (`aLaCaisse()` ne le donne pas), compté dans la clôture du jour de l'établissement et dans aucune caisse personnelle (`paiements-et-avoirs.md` ; `caisse-et-clotures.md`) ; `tests/Unit/ModePaiementTest.php` repris avec toutes ses assertions, adaptées au nouveau cas sans s'affaiblir (F23.2 de l'étude de la partie 23).
3. `cahier/8-reprise-du-code-existant/app-domain-facturation.md`, l. 54, à remplacer par :
   > | `app/Domain/Facturation/Enums/ModePaiement.php` | adapter | L22, L82 | L82 y ajoute le cas `PaiementEnLigne` (« Paiement en ligne »), enregistré par PILIQI seul, jamais proposé à la saisie (F23.2) |

Selon `nouveau-piliqi.md` l. 30, `cahier/5` et `cahier/8` ne sont plus tenus à jour, et le lot relit l'étude de sa partie à son début (l. 26), où F23.2 est écrit. Ces deux textes n'ont donc d'effet que si l'éditeur veut corriger ces documents. Ils suivent la place demandée par la consigne. Les deux points du § 4 sur `ModePaiement` restent à trancher.

### F17.25 · `cahier/1` l. 147

Ligne « Télédéclarations », à remplacer par :

> | Télédéclarations | La CA3 et son télérèglement partent en ligne vers l'administration par le partenaire EDI de PILIQI ; la liasse, les déclarations de résultats, l'impôt sur les sociétés et les comptes annuels n'y passent jamais : ils se déposent hors de PILIQI, qui en note le dépôt. | Procédures EDI de la DGFiP | EDI-TVA et EDI-Paiement (la CA3 et son télérèglement) et EDI-Requête par le partenaire EDI ; jamais EDI-TDFC |

Règles : `declaration-de-tva.md` l. 30 ; `production-comptable-du-cabinet.md` l. 38.

Retouche facultative, de même sens : `cahier/1` l. 942 (EF-M14-05), « Contrôles avant l'envoi, pour éviter un rejet. » devient « Contrôles avant le dépôt que fait le cabinet hors de PILIQI, pour éviter un rejet. ». Le glossaire (l. 1481) peut garder sa liste : il définit les procédures de la DGFiP, sans dire que PILIQI les fait toutes.

### Restes mineurs (hors compte, sans contradiction de règle)

- `cahier/5` L84 l. 2520 : « `cahier/8-reprise-du-code-existant/`, qui les marque « garder (L09) », est à corriger en « remplacer (L84) » » devient « `cahier/8-reprise-du-code-existant/` les marque « remplacer (L84) » » (F25.11).
- `cahier/5` L37 l. 1592 : « produit et téléchargé par le propriétaire ou l'expert-comptable déclaré (S76) » devient « … par le propriétaire ou l'expert-comptable de la société, déclaré ou cabinet lié, ce dernier depuis le dossier (S76 ; C16.4) » (F16.20 ; `comptabilite.md` l. 13).

## 4. Ce qui n'a pas pu être tranché, et ce qui a été vu en passant

**À soumettre à l'éditeur**

1. **`ModePaiement` et l'ordre des relevés (F23.2).** Le test existant `test_l_ordre_des_releves_compte_chaque_mode_une_fois_les_especes_d_abord` exige que `dansLOrdreDesReleves()` contienne tous les cas (`assertEqualsCanonicalizing(ModePaiement::cases(), …)`). Or un paiement en ligne n'entre dans aucune caisse personnelle, donc dans aucun relevé de caisse (`caisse-et-clotures.md` l. 44). Deux choix :
   - l'ajouter à l'ordre des relevés, où il ne paraîtra jamais ;
   - adapter le test à la règle nouvelle, tous les modes de caisse une fois chacun, les espèces d'abord, sans l'affaiblir (`nouveau-piliqi.md` l. 31).

   L'abréviation du nouveau cas est aussi à choisir, comme celles de D76 (CB, ESP, CHQ, VIR, PRLV).
2. **Libellé du type de la société.** La règle nomme le champ « Type d'activité de la société » (`inscription-et-verification.md` l. 60), et la page `N25.4` l'écrit « Type d'activité Entreprise ». En revanche, la Correction proposée F3.7 de l'écran 003 (`images-module-03/F3.7-la-societe-type-de-societe`) l'écrit « Type de société : Entreprise ». La consigne du § 2 b garde le mot de la règle. L'éditeur dira si F3.7 doit le reprendre.

**Vu en passant, sans page à ajouter**

- Les pages de la vue miroir « Le dossier vu par le cabinet » (098, vue par J. Morel) n'ont pas l'onglet « Ventes et achats » non plus : `F15.6-098-poser-une-question`, `F15.7-098-administrateur`, `F15.7-098-echanges-lecture-seule`, `F17.22-F15.6-098-poser-une-question`, `F17.22-F15.7-098-administrateur` et deux pages `F21b.2-F15.7-098-*`. Elles ne sont pas dans la liste du § 2 a : la vue miroir montre la production du cabinet (`cabinets.md` l. 40 ; `isolation-cabinets.md` l. 51), et le client lit ses pièces dans son propre espace. Aucune règle ne dit qu'elle doit porter cet onglet.

- « Se déconnecter » : les 33 pages `N25.8-*` relues pour F25.2, et les autres pages N25 de l'espace de l'éditeur, écrivent « Se déconnecter », alors que `ecrans.md` l. 77 veut « Déconnexion » partout, espace de l'éditeur compris. La page `images-module-26/F26.21-deconnexion-espace-de-l-editeur` le corrige déjà et dit que les autres pages prennent le mot à leur prochain dessin ; le `LISEZMOI.md` de la partie 25 (l. 62), qui dit la décision attendue, est seulement en retard. Hors des points vérifiés, les pages N26.8 (maintenances) et `N26.1-erreur-du-serveur-editeur`, dessinées en partie 26, écrivent encore « Se déconnecter ».
- « Type d'activité Vente au détail et réparation de téléphones » reste sur l'écran 003 dans `E26.8-la-societe-vincennes` (et « Épicerie fine et cave » dans `E26.8-la-societe-lyon`). C'est déjà couvert par la Correction proposée F3.7.
- `cahier/5` L22 (l. 1108) garde `ModePaiement.php` tel quel, et `cahier/8` l. 54 dit « il suit déjà la maquette et les règles ». En plus du paiement en ligne, il manque au code les modes « Titre-restaurant », « Chèque-vacances » (`paiements-et-avoirs.md` l. 16 et 17), « Reprise » (l. 23) et « Dépôt de garantie » (l. 84), et aucun lot ne les nomme. C'est hors de F23.2, mais c'est le même fichier.
- Aucune page relue n'écrit « magasin ». Le mot n'apparaît dans le corps que de `images-module-2c/PR2-postes-reconnus-telephone-v2`, hors des points vérifiés, non relue.
