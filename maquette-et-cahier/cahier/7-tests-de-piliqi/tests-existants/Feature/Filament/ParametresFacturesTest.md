# `tests/Feature/Filament/ParametresFacturesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (11)
- **Objet** : Écrans des ventes, paiements, avoirs, caisse et clôtures.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 72 ; sorts : adapter 11

## `test_le_proprietaire_regle_le_delai_et_les_mentions_de_ses_factures`

- **Ligne** : 28
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `PENALITES_PAR_DEFAUT`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm([ 'delai_paiement_jours' => '45', 'mention_penalites_retard' => 'Pénalités de retard : 10 % par an.', 'mention_indemnite_recouvrement' => …` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['delai_paiement_jours' => 30, 'mention_penalites_retard' => self::PENALITES_PAR_DEFAUT, 'mention_indemnite_recouvrement' => 'Indemnité forfaitaire pour frais de recouvrement en cas de retard de paiement : 40 €.', 'mention_escompte' => 'Pas d\'escompte pour paiement anticipé.',])
3. ->assertHasNoFormErrors()
4. ->assertNotified('Paramètres des factures et des devis enregistrés')
5. $this->assertSame([45, 'Pénalités de retard : 10 % par an.', 'Indemnité forfaitaire de recouvrement : 40 €.', 'Escompte de 1 % pour paiement sous 8 jours.'], [$magasin->fresh()->delai_paiement_jours, $magasin->fresh()->mention_penalites_retard, $magasin->fresh()->mention_indemnite_recouvrement, $magasin->fresh()->mention_escompte],)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_delai_invalide_est_refuse`

- **Ligne** : 69
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['delai_paiement_jours' => $delai])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['delai_paiement_jours'])
3. ->assertSee($message)
4. $this->assertSame(30, $magasin->fresh()->delai_paiement_jours)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_mention_vide_est_refusee`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()` ; constantes lues : `PENALITES_PAR_DEFAUT`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['mention_penalites_retard' => ''])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mention_penalites_retard'])
3. ->assertSee('Cette mention est obligatoire sur une facture à un professionnel.')
4. $this->assertSame(self::PENALITES_PAR_DEFAUT, $magasin->fresh()->mention_penalites_retard)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_mention_de_plus_de_500_caracteres_est_refusee`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['mention_escompte' => str_repeat('a', 501)])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['mention_escompte'])
3. ->assertSee('Au plus 500 caractères.')
4. $this->assertSame('Pas d\'escompte pour paiement anticipé.', $magasin->fresh()->mention_escompte)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_coche_le_depannage_a_domicile_et_regle_le_prix_du_devis`

- **Ligne** : 120
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['depannage_a_domicile' => true])` ; `->fillForm(['prix_du_devis_de_depannage' => '35.50'])` ; `->call('save')` ; `->fillForm(['prix_du_devis_de_depannage' => ''])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertSee('Devis de dépannage à domicile')
3. ->assertFormSet(['depannage_a_domicile' => false])
4. ->assertFormFieldIsHidden('prix_du_devis_de_depannage')
5. ->assertFormFieldIsVisible('prix_du_devis_de_depannage')
6. ->assertHasNoFormErrors()
7. ->assertNotified('Paramètres des factures et des devis enregistrés')
8. $this->assertSame([true, '35.50'], [$magasin->fresh()->depannage_a_domicile, $magasin->fresh()->prix_du_devis_de_depannage])
9. $this->assertEquals(['depannage_a_domicile' => false, 'prix_du_devis_de_depannage' => null], $entree->anciennes_valeurs)
10. $this->assertEquals(['depannage_a_domicile' => true, 'prix_du_devis_de_depannage' => '35.50'], $entree->nouvelles_valeurs)
11. ->assertFormSet(['depannage_a_domicile' => true, 'prix_du_devis_de_depannage' => '35.50'])
12. ->assertHasNoFormErrors()
13. $this->assertSame([true, null], [$magasin->fresh()->depannage_a_domicile, $magasin->fresh()->prix_du_devis_de_depannage])
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_prix_de_devis_invalide_est_refuse`

- **Ligne** : 163
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['depannage_a_domicile' => true, 'prix_du_devis_de_depannage' => $prix])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertHasFormErrors(['prix_du_devis_de_depannage'])
3. ->assertSee($message)
4. $this->assertSame([false, null], [$magasin->fresh()->depannage_a_domicile, $magasin->fresh()->prix_du_devis_de_depannage])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_proprietaire_ouvre_la_page_des_factures`

- **Ligne** : 176
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `$this->get(ParametresFactures::getUrl(tenant: $magasin))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertOk()
3. ->assertSee('Factures et devis : échéance et mentions')
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_vendeur_n_accede_pas_aux_parametres_des_factures`

- **Ligne** : 189
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertForbidden()
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_reglages_restent_ceux_du_magasin_actif`

- **Ligne** : 202
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['delai_paiement_jours' => '45', 'mention_escompte' => 'Escompte de 1 %.'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
3. ->assertHasNoFormErrors()
4. $this->assertSame([30, 'Pas d\'escompte pour paiement anticipé.'], [$autreMagasin->fresh()->delai_paiement_jours, $autreMagasin->fresh()->mention_escompte])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_page_ouverte_avant_la_correction_d_une_autre_personne_ne_l_efface_pas`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['mention_escompte' => 'Escompte de 1 % pour paiement sous 8 jours.'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ParametresFactures::AUTRES_PARAMETRES_CHANGES)
3. ->assertFormSet(['delai_paiement_jours' => 45])
4. $this->assertSame([45, 'Escompte de 1 % pour paiement sous 8 jours.'], [$magasin->fresh()->delai_paiement_jours, $magasin->fresh()->mention_escompte])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_d_un_parametre_change_entre_temps_est_refusee`

- **Ligne** : 249
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : `$this->connecterLeProprietaire()`.
- **Geste** : `Livewire::test(ParametresFactures::class)` ; `->fillForm(['delai_paiement_jours' => '60', 'mention_escompte' => 'Escompte de 1 % pour paiement sous 8 jours.'])` ; `->call('save')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ ParametresFacturesTest::connecterLeProprietaire() → TestCase::ouvrirUneSociete()
2. ->assertNotified(ModifierLesParametresDuMagasinAction::REFUS_PERIMES)
3. $this->assertSame([45, 'Pas d\'escompte pour paiement anticipé.'], [$magasin->fresh()->delai_paiement_jours, $magasin->fresh()->mention_escompte])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
