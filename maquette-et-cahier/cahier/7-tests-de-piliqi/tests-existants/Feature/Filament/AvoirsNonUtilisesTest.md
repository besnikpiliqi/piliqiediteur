# `tests/Feature/Filament/AvoirsNonUtilisesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (4)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 29 ; sorts : adapter 4

## `test_un_bon_d_avoir_en_partie_utilise_montre_ce_qui_reste`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `produit()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirsNonUtilisesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([UrgenceAFaire::Gris, true, 'Voir', 1], [$chose?->urgence, $chose?->aSurveiller, $chose?->bouton, $chose?->nombre])
3. $this->assertSame('1 bon d\'avoir du comptoir n\'est pas encore utilisé : 18,00 € restant.', $chose?->phrase)
4. $this->assertSame([['libelle' => (string) $bon->numero, 'url' => AvoirResource::getUrl('view', ['record' => $bon]), 'description' => null, 'montant' => '18,00 €']], array_map(fn (array $ligne): array => array_intersect_key($ligne, array_flip(['libelle', 'url', 'description', 'montant'])), $chose?->lignes ?? []))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_credit_d_un_client_professionnel_se_montre_et_un_credit_entierement_impute_jamais`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)` ; aides : `magasin()`, `responsableDeTest()`, `facture()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EnregistrerPaiementAction::class)` ; `->handle($responsable, $atelier, ['mode_paiement' => ModePaiement::Virement->value, 'montant' => '50.00', 'recu_le' => $magasin->calendrier()->aujour…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirsNonUtilisesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, '1 client a un crédit d\'avoir non utilisé : 50,00 € restant.'], [$chose?->nombre, $chose?->phrase])
3. $this->assertSame(['Atelier Martin', ClientResource::getUrl('view', ['record' => $atelier]), 'Avoirs '.$avoir->numero, '50,00 €', null], [$ligne['libelle'] ?? null, $ligne['url'] ?? null, $ligne['description'] ?? null, $ligne['montant'] ?? null, $ligne['badge'] ?? null])
4. $this->assertNull($this->chose($responsable, $magasin, 'bons_d_avoir'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_avoirs_non_utilises_se_montrent_a_qui_voit_les_avoirs_et_jamais_au_cabinet`

- **Ligne** : 92
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `collaborateurDuCabinetLie()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirsNonUtilisesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotNull($this->chose($this->proprietaireDe($magasin), $magasin, 'bons_d_avoir'))
5. $this->assertNotNull($this->chose($responsable, $magasin, 'bons_d_avoir'))
6. $this->assertNotNull($this->chose($avecLesAvoirs, $magasin, 'bons_d_avoir'))
7. $this->assertNull($this->chose($sansLesAvoirs, $magasin, 'bons_d_avoir'))
8. $this->assertNull($this->chose($collaborateur, $magasin, 'bons_d_avoir'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_espace_de_la_societe_montre_leur_nombre_et_leur_montant_par_magasin_isoles`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasin()`, `ouvrirUneSociete()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ AvoirsNonUtilisesTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertSame([['groupe' => 'avoirs non utilisés', 'nombre' => 2, 'montant' => '42,00 €']], array_values(array_filter($nombres[$lyon->id], fn (array $groupe): bool => str_starts_with($groupe['groupe'], 'avoir'))))
4. $this->assertSame([], $nombres[$paris->id])
5. $this->assertArrayNotHasKey($ailleurs->id, $nombres)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
