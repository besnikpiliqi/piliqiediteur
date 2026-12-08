# `tests/Feature/Demonstration/BasesModelesTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (3)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 3 ; **assertions** (développées dans les aides) : 131 ; sorts : retirer 3

## `test_le_modele_commerce_ne_contient_que_maison_ferrand_avec_fort_de_france_et_son_expert_comptable_declare`

- **Ligne** : 49
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (47) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue(File::isDirectory(DossiersDeLaDemonstration::duModele($modele->nom_de_la_base)), 'Les fichiers du modèle (pièces, documents) sont sous son dossier, que chaque copie recopie.') ⟵ BasesModelesTest::construireEtLire()
3. $this->assertSame(['MAISON FERRAND'], $lecture['societes'])
4. $this->assertStringContainsString('plusieurs magasins,', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Commerce), 'La carte « À créer » décrit ce modèle : six magasins.')
5. $this->assertSame([['Maison Ferrand Entrepôt', 'metropole'], ['Maison Ferrand Fort-de-France', 'martinique'], ['Maison Ferrand Halles', 'metropole'], ['Maison Ferrand Marché', 'metropole'], ['Maison Ferrand République', 'metropole'], ['Maison Ferrand Éphémère', 'metropole'],], $lecture['magasins'], 'Maison Ferrand compte six magasins (dans l\'ordre binaire de la base, où « É » vient après les lettres) : les trois premiers et trois magasins d\'achats.')
6. $this->assertGreaterThan(40, $achats['Maison Ferrand Entrepôt'] ?? 0, 'L\'Entrepôt porte les cas de la carte.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
7. $this->assertArrayNotHasKey('Maison Ferrand Éphémère', $achats, 'L\'Éphémère n\'a aucun achat validé.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
8. $this->assertSame(1, $achats['Maison Ferrand Marché'] ?? 0, 'Le Marché n\'a qu\'un produit, acheté une seule fois.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
9. $this->assertGreaterThan(0, $achats['Maison Ferrand Halles'] ?? 0) ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
10. $this->assertCasDeLEcartDesPrixDAchat($lecture)
11. $this->assertSame(['2.1', '8.5'], $lecture['taux_de_fort_de_france'], 'Les articles de Fort-de-France sont aux taux de la Martinique.')
12. $this->assertSame(['FDF' => 'euro', 'HALLES' => 'x9', 'REPUB' => 'cinq'], $lecture['formules_du_bareme'], 'Chaque magasin de Maison Ferrand règle sa formule d\'arrondi du prix de vente.')
13. $this->assertGreaterThan(0, $lecture['produits'])
14. $this->assertGreaterThan(0, $lecture['factures_achat'])
15. $this->assertSame(['Lina Martin', 'Paul Lefèvre'], $lecture['experts_comptables_actifs'], 'L\'expert-comptable déclaré par le SIREN du cabinet Martin, absent du modèle, a ses comptes actifs (Paul Lefèvre, qui a choisi son mot de passe, est au bandeau).')
16. $this->assertSame(['declare'], $lecture['liens_cabinet'], 'Maison Ferrand déclare son expert-comptable au lieu d\'être liée au cabinet Martin, absent du modèle.')
17. $this->assertSame([], $lecture['cabinets'])
18. $this->assertNotSame([], $lecture['courriels'], 'La page « E-mails qui seraient partis » d\'une copie neuve montre de vrais exemples de sa société (F.4).')
19. $this->assertSame(['MAISON FERRAND'], array_values(array_unique(array_column($lecture['courriels'], 'raison_sociale'))))
20. $this->assertIsArray($bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
21. $this->assertCount(count($attendus), $bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
22. $this->assertSame([$type === TypeDActivite::Cabinet ? 'MARTIN EXPERTISE COMPTABLE' : ($type === TypeDActivite::Commerce ? 'MAISON FERRAND' : 'CONSEIL VASSEUR')], array_values($societes), 'Seuls les comptes de la société mise en avant entrent au bandeau.') ⟵ BasesModelesTest::assertBandeauDuModele()
23. $this->assertSame($ligne['societe_id'], $ligne['societe_du_compte']) ⟵ BasesModelesTest::assertBandeauDuModele()
24. $this->assertNotSame('retire', $ligne['statut']) ⟵ BasesModelesTest::assertBandeauDuModele()
25. $this->assertTrue(Hash::check($modele->mot_de_passe, (string) $ligne['password']) || $ligne['name'] === 'Inès Garcia', "Le compte {$ligne['name']} a le mot de passe de démonstration du modèle.") ⟵ BasesModelesTest::assertBandeauDuModele()
26. $this->assertSame($attendus[$rang], $ligne['name']) ⟵ BasesModelesTest::assertBandeauDuModele()
27. $this->assertBandeauDuModele($modele, $lecture, TypeDActivite::Commerce)
28. $this->assertSame([], $lecture['jet_100_manquants'], 'Chaque magasin d\'une base modèle a son JET 100 (mode d\'entraînement).') ⟵ BasesModelesTest::assertCommunAuxModeles()
29. $this->assertSame(array_fill_keys(ConstruireUnModele::TABLES_TECHNIQUES, 0), $lecture['tables_techniques']) ⟵ BasesModelesTest::assertCommunAuxModeles()
30. $this->assertSame([], $lecture['regimes_manquants'], 'Chaque société qui vend a son régime de TVA.') ⟵ BasesModelesTest::assertCommunAuxModeles()
31. $this->assertSame(0, $lecture['preferences_du_bandeau'], 'Aucun compte du bandeau n\'a de préférence de tableau de bord : chacun ouvre toutes les cartes que son écran permet (précision du 16/11/2026 vers 23 h 59).') ⟵ BasesModelesTest::assertCommunAuxModeles()
32. $this->assertIsArray($lecture['courriels']) ⟵ BasesModelesTest::assertCommunAuxModeles()
33. $this->assertGreaterThanOrEqual($debut->getTimestamp(), CarbonImmutable::parse((string) $courriel['envoye_le'], 'UTC')->getTimestamp(), 'Seuls les e-mails des 7 derniers jours de l\'histoire semée sont écrits dans « E-mails qui seraient partis » (F.4).') ⟵ BasesModelesTest::assertCommunAuxModeles()
34. $this->assertSame(['accepte, signé chez le client, gratuit', 'accepte, gratuit', 'refuse, gratuit', 'expire, gratuit', 'envoye, gratuit', 'accepte, payant', 'brouillon, réglage du magasin d\'aujourd\'hui',], $lecture['devis_de_depannage']) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
35. $this->assertSame(1, $lecture['brouillons_de_depannage_sans_lieu'], 'Un brouillon fait avant que le magasin coche le réglage n\'a pas de lieu : son envoi le refuse.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
36. $this->assertSame([EnvoyerDocumentJob::MOTIF_DEVIS_ACCEPTE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE, EnvoyerDocumentJob::MOTIF_LIEN_RETIRE, EnvoyerDocumentJob::MOTIF_DEVIS_REFUSE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_DEVIS_EXPIRE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE_PUIS_RETIRE,], $lecture['envois_en_echec_dont_le_lien_ne_valait_plus_au_depart'], 'Six e-mails de devis ne sont pas partis, chacun avec sa vraie cause : le devis signé chez le client accepté au magasin avant son départ, le premier envoi remplacé par un second, le premier envoi dont le lien est retiré, le devis noté refusé avant son départ, le devis expiré avant son départ, le premier envoi remplacé par un second dont le lien a été retiré à son tour.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
37. $this->assertIsArray($acceptations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
38. $this->assertContains(true, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier demande que la prestation commence avant la fin du délai.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
39. $this->assertContains(false, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier ne le demande pas.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
40. $this->assertMatchesRegularExpression('/^ACC-[A-Z0-9]+-\d{4}-\d{6}$/', (string) $reference) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
41. $this->assertIsArray($courriels) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
42. $this->assertNotSame([], $envois) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
43. $this->assertNotSame([], $confirmations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
44. $this->assertSame([[]], array_values(array_unique(array_column($envois, 'pieces_jointes'), SORT_REGULAR)), 'L\'e-mail qui envoie un devis ne porte pas de PDF.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
45. $this->assertSame([['application/pdf']], array_values(array_unique(array_column($confirmations, 'pieces_jointes'), SORT_REGULAR)), 'La confirmation d\'une acceptation porte le devis signé.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
46. $this->assertDepannageEtAcceptationsSignees($lecture) ⟵ BasesModelesTest::assertCommunAuxModeles()
47. $this->assertCommunAuxModeles($lecture)
~~~~~

## `test_le_modele_services_ne_contient_que_conseil_vasseur_sans_article_avec_son_expert_comptable_declare`

- **Ligne** : 96
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (41) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue(File::isDirectory(DossiersDeLaDemonstration::duModele($modele->nom_de_la_base)), 'Les fichiers du modèle (pièces, documents) sont sous son dossier, que chaque copie recopie.') ⟵ BasesModelesTest::construireEtLire()
3. $this->assertSame(['CONSEIL VASSEUR'], $lecture['societes'])
4. $this->assertSame([['Conseil Vasseur Paris', 'metropole']], $lecture['magasins'])
5. $this->assertSame([], $lecture['achats_valides_par_magasin'], 'Une société de services n\'a aucun achat : elle n\'a pas la carte « Écart des prix d\'achat ».')
6. $this->assertSame([], $lecture['formules_du_bareme'], 'Une société de services n\'a aucun produit : elle n\'a pas de barème de prix de vente.')
7. $this->assertStringContainsString('un magasin,', CarteDeLaDemonstration::phraseACreer(TypeDActivite::Services), 'La carte « À créer » décrit ce modèle : un seul magasin.')
8. $this->assertSame(0, $lecture['produits'])
9. $this->assertSame(0, $lecture['factures_achat'])
10. $this->assertSame(['Marc Petit', 'Sophie Petit'], $lecture['experts_comptables_actifs'])
11. $this->assertSame([], $lecture['cabinets'])
12. $this->assertNotSame([], $lecture['courriels'], 'La page « E-mails qui seraient partis » d\'une copie neuve montre de vrais exemples de sa société (F.4).')
13. $this->assertSame(['CONSEIL VASSEUR'], array_values(array_unique(array_column($lecture['courriels'], 'raison_sociale'))))
14. $this->assertIsArray($bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
15. $this->assertCount(count($attendus), $bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
16. $this->assertSame([$type === TypeDActivite::Cabinet ? 'MARTIN EXPERTISE COMPTABLE' : ($type === TypeDActivite::Commerce ? 'MAISON FERRAND' : 'CONSEIL VASSEUR')], array_values($societes), 'Seuls les comptes de la société mise en avant entrent au bandeau.') ⟵ BasesModelesTest::assertBandeauDuModele()
17. $this->assertSame($ligne['societe_id'], $ligne['societe_du_compte']) ⟵ BasesModelesTest::assertBandeauDuModele()
18. $this->assertNotSame('retire', $ligne['statut']) ⟵ BasesModelesTest::assertBandeauDuModele()
19. $this->assertTrue(Hash::check($modele->mot_de_passe, (string) $ligne['password']) || $ligne['name'] === 'Inès Garcia', "Le compte {$ligne['name']} a le mot de passe de démonstration du modèle.") ⟵ BasesModelesTest::assertBandeauDuModele()
20. $this->assertSame($attendus[$rang], $ligne['name']) ⟵ BasesModelesTest::assertBandeauDuModele()
21. $this->assertBandeauDuModele($modele, $lecture, TypeDActivite::Services)
22. $this->assertSame([], $lecture['jet_100_manquants'], 'Chaque magasin d\'une base modèle a son JET 100 (mode d\'entraînement).') ⟵ BasesModelesTest::assertCommunAuxModeles()
23. $this->assertSame(array_fill_keys(ConstruireUnModele::TABLES_TECHNIQUES, 0), $lecture['tables_techniques']) ⟵ BasesModelesTest::assertCommunAuxModeles()
24. $this->assertSame([], $lecture['regimes_manquants'], 'Chaque société qui vend a son régime de TVA.') ⟵ BasesModelesTest::assertCommunAuxModeles()
25. $this->assertSame(0, $lecture['preferences_du_bandeau'], 'Aucun compte du bandeau n\'a de préférence de tableau de bord : chacun ouvre toutes les cartes que son écran permet (précision du 16/11/2026 vers 23 h 59).') ⟵ BasesModelesTest::assertCommunAuxModeles()
26. $this->assertIsArray($lecture['courriels']) ⟵ BasesModelesTest::assertCommunAuxModeles()
27. $this->assertGreaterThanOrEqual($debut->getTimestamp(), CarbonImmutable::parse((string) $courriel['envoye_le'], 'UTC')->getTimestamp(), 'Seuls les e-mails des 7 derniers jours de l\'histoire semée sont écrits dans « E-mails qui seraient partis » (F.4).') ⟵ BasesModelesTest::assertCommunAuxModeles()
28. $this->assertSame(['accepte, signé chez le client, gratuit', 'accepte, gratuit', 'refuse, gratuit', 'expire, gratuit', 'envoye, gratuit', 'accepte, payant', 'brouillon, réglage du magasin d\'aujourd\'hui',], $lecture['devis_de_depannage']) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
29. $this->assertSame(1, $lecture['brouillons_de_depannage_sans_lieu'], 'Un brouillon fait avant que le magasin coche le réglage n\'a pas de lieu : son envoi le refuse.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
30. $this->assertSame([EnvoyerDocumentJob::MOTIF_DEVIS_ACCEPTE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE, EnvoyerDocumentJob::MOTIF_LIEN_RETIRE, EnvoyerDocumentJob::MOTIF_DEVIS_REFUSE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_DEVIS_EXPIRE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE_PUIS_RETIRE,], $lecture['envois_en_echec_dont_le_lien_ne_valait_plus_au_depart'], 'Six e-mails de devis ne sont pas partis, chacun avec sa vraie cause : le devis signé chez le client accepté au magasin avant son départ, le premier envoi remplacé par un second, le premier envoi dont le lien est retiré, le devis noté refusé avant son départ, le devis expiré avant son départ, le premier envoi remplacé par un second dont le lien a été retiré à son tour.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
31. $this->assertIsArray($acceptations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
32. $this->assertContains(true, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier demande que la prestation commence avant la fin du délai.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
33. $this->assertContains(false, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier ne le demande pas.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
34. $this->assertMatchesRegularExpression('/^ACC-[A-Z0-9]+-\d{4}-\d{6}$/', (string) $reference) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
35. $this->assertIsArray($courriels) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
36. $this->assertNotSame([], $envois) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
37. $this->assertNotSame([], $confirmations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
38. $this->assertSame([[]], array_values(array_unique(array_column($envois, 'pieces_jointes'), SORT_REGULAR)), 'L\'e-mail qui envoie un devis ne porte pas de PDF.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
39. $this->assertSame([['application/pdf']], array_values(array_unique(array_column($confirmations, 'pieces_jointes'), SORT_REGULAR)), 'La confirmation d\'une acceptation porte le devis signé.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
40. $this->assertDepannageEtAcceptationsSignees($lecture) ⟵ BasesModelesTest::assertCommunAuxModeles()
41. $this->assertCommunAuxModeles($lecture)
~~~~~

## `test_le_modele_cabinet_contient_le_cabinet_martin_et_ses_clients_sans_compte_d_un_client_au_bandeau`

- **Ligne** : 115
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (43) :

~~~~~
1. $this->assertSame(0, Artisan::call('migrate:fresh', ['--database' => 'demo_admin', '--path' => SiteDePiliqiServiceProvider::CHEMIN_DES_MIGRATIONS_DU_REGISTRE, '--force' => true]), Artisan::output()) ⟵ setUp() → DemonstrationTestCase::preparerLeRegistre()
2. $this->assertTrue(File::isDirectory(DossiersDeLaDemonstration::duModele($modele->nom_de_la_base)), 'Les fichiers du modèle (pièces, documents) sont sous son dossier, que chaque copie recopie.') ⟵ BasesModelesTest::construireEtLire()
3. $this->assertSame(['EPICERIE LEMOINE', 'MAISON FERRAND', 'MARTIN EXPERTISE COMPTABLE'], $lecture['societes'])
4. $this->assertSame(['MARTIN EXPERTISE COMPTABLE'], $lecture['cabinets'])
5. $this->assertSame(0, $lecture['magasins_du_cabinet'], 'Un cabinet n\'a pas de magasin.')
6. $this->assertSame(['actif', 'actif'], $lecture['liens_cabinet'], 'Le cabinet est lié à ses deux clients.')
7. $this->assertSame(['EPICERIE' => 'aucun', 'FDF' => 'euro', 'HALLES' => 'x9', 'REPUB' => 'cinq'], $lecture['formules_du_bareme'], 'Les magasins de ses deux clients gardent leur barème : l\'Épicerie sans arrondi, Maison Ferrand ses trois formules.')
8. $this->assertGreaterThan(40, $achats['Maison Ferrand Entrepôt'] ?? 0, 'L\'Entrepôt porte les cas de la carte.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
9. $this->assertArrayNotHasKey('Maison Ferrand Éphémère', $achats, 'L\'Éphémère n\'a aucun achat validé.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
10. $this->assertSame(1, $achats['Maison Ferrand Marché'] ?? 0, 'Le Marché n\'a qu\'un produit, acheté une seule fois.') ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
11. $this->assertGreaterThan(0, $achats['Maison Ferrand Halles'] ?? 0) ⟵ BasesModelesTest::assertCasDeLEcartDesPrixDAchat()
12. $this->assertCasDeLEcartDesPrixDAchat($lecture)
13. $this->assertSame(['acceptee', 'expiree', 'ouverte', 'refusee', 'retiree'], $lecture['invitations'], 'L\'invitation acceptée par l\'Épicerie Lemoine, et celles à des entreprises qui ne s\'inscrivent pas, dans chaque état qui ne demande pas une autre société.')
14. $this->assertSame([], $lecture['experts_comptables_actifs'])
15. $this->assertNotSame([], array_filter($objetsDuCabinet, static fn (string $objet): bool => str_starts_with($objet, 'MARTIN EXPERTISE COMPTABLE vous invite sur ')), 'Les invitations du cabinet, envoyées hors de tout contexte après leur transaction, s\'écrivent dans les e-mails du cabinet (F.4).',)
16. $this->assertIsArray($bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
17. $this->assertCount(count($attendus), $bandeau) ⟵ BasesModelesTest::assertBandeauDuModele()
18. $this->assertSame([$type === TypeDActivite::Cabinet ? 'MARTIN EXPERTISE COMPTABLE' : ($type === TypeDActivite::Commerce ? 'MAISON FERRAND' : 'CONSEIL VASSEUR')], array_values($societes), 'Seuls les comptes de la société mise en avant entrent au bandeau.') ⟵ BasesModelesTest::assertBandeauDuModele()
19. $this->assertSame($ligne['societe_id'], $ligne['societe_du_compte']) ⟵ BasesModelesTest::assertBandeauDuModele()
20. $this->assertNotSame('retire', $ligne['statut']) ⟵ BasesModelesTest::assertBandeauDuModele()
21. $this->assertTrue(Hash::check($modele->mot_de_passe, (string) $ligne['password']) || $ligne['name'] === 'Inès Garcia', "Le compte {$ligne['name']} a le mot de passe de démonstration du modèle.") ⟵ BasesModelesTest::assertBandeauDuModele()
22. $this->assertSame($attendus[$rang], $ligne['name']) ⟵ BasesModelesTest::assertBandeauDuModele()
23. $this->assertBandeauDuModele($modele, $lecture, TypeDActivite::Cabinet)
24. $this->assertSame([], $lecture['jet_100_manquants'], 'Chaque magasin d\'une base modèle a son JET 100 (mode d\'entraînement).') ⟵ BasesModelesTest::assertCommunAuxModeles()
25. $this->assertSame(array_fill_keys(ConstruireUnModele::TABLES_TECHNIQUES, 0), $lecture['tables_techniques']) ⟵ BasesModelesTest::assertCommunAuxModeles()
26. $this->assertSame([], $lecture['regimes_manquants'], 'Chaque société qui vend a son régime de TVA.') ⟵ BasesModelesTest::assertCommunAuxModeles()
27. $this->assertSame(0, $lecture['preferences_du_bandeau'], 'Aucun compte du bandeau n\'a de préférence de tableau de bord : chacun ouvre toutes les cartes que son écran permet (précision du 16/11/2026 vers 23 h 59).') ⟵ BasesModelesTest::assertCommunAuxModeles()
28. $this->assertIsArray($lecture['courriels']) ⟵ BasesModelesTest::assertCommunAuxModeles()
29. $this->assertGreaterThanOrEqual($debut->getTimestamp(), CarbonImmutable::parse((string) $courriel['envoye_le'], 'UTC')->getTimestamp(), 'Seuls les e-mails des 7 derniers jours de l\'histoire semée sont écrits dans « E-mails qui seraient partis » (F.4).') ⟵ BasesModelesTest::assertCommunAuxModeles()
30. $this->assertSame(['accepte, signé chez le client, gratuit', 'accepte, gratuit', 'refuse, gratuit', 'expire, gratuit', 'envoye, gratuit', 'accepte, payant', 'brouillon, réglage du magasin d\'aujourd\'hui',], $lecture['devis_de_depannage']) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
31. $this->assertSame(1, $lecture['brouillons_de_depannage_sans_lieu'], 'Un brouillon fait avant que le magasin coche le réglage n\'a pas de lieu : son envoi le refuse.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
32. $this->assertSame([EnvoyerDocumentJob::MOTIF_DEVIS_ACCEPTE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE, EnvoyerDocumentJob::MOTIF_LIEN_RETIRE, EnvoyerDocumentJob::MOTIF_DEVIS_REFUSE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_DEVIS_EXPIRE_ENTRE_TEMPS, EnvoyerDocumentJob::MOTIF_LIEN_REMPLACE_PUIS_RETIRE,], $lecture['envois_en_echec_dont_le_lien_ne_valait_plus_au_depart'], 'Six e-mails de devis ne sont pas partis, chacun avec sa vraie cause : le devis signé chez le client accepté au magasin avant son départ, le premier envoi remplacé par un second, le premier envoi dont le lien est retiré, le devis noté refusé avant son départ, le devis expiré avant son départ, le premier envoi remplacé par un second dont le lien a été retiré à son tour.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
33. $this->assertIsArray($acceptations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
34. $this->assertContains(true, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier demande que la prestation commence avant la fin du délai.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
35. $this->assertContains(false, array_column($acceptations, 'debut_avant_la_fin_du_delai'), 'Un particulier ne le demande pas.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
36. $this->assertMatchesRegularExpression('/^ACC-[A-Z0-9]+-\d{4}-\d{6}$/', (string) $reference) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
37. $this->assertIsArray($courriels) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
38. $this->assertNotSame([], $envois) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
39. $this->assertNotSame([], $confirmations) ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
40. $this->assertSame([[]], array_values(array_unique(array_column($envois, 'pieces_jointes'), SORT_REGULAR)), 'L\'e-mail qui envoie un devis ne porte pas de PDF.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
41. $this->assertSame([['application/pdf']], array_values(array_unique(array_column($confirmations, 'pieces_jointes'), SORT_REGULAR)), 'La confirmation d\'une acceptation porte le devis signé.') ⟵ BasesModelesTest::assertCommunAuxModeles() → BasesModelesTest::assertDepannageEtAcceptationsSignees()
42. $this->assertDepannageEtAcceptationsSignees($lecture) ⟵ BasesModelesTest::assertCommunAuxModeles()
43. $this->assertCommunAuxModeles($lecture)
~~~~~
