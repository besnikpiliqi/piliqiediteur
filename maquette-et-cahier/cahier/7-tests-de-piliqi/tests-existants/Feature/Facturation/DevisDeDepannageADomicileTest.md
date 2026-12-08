# `tests/Feature/Facturation/DevisDeDepannageADomicileTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (17)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 17 ; **assertions** (développées dans les aides) : 138 ; sorts : adapter 17

## `test_sans_le_reglage_le_devis_d_un_particulier_n_imprime_aucune_mention_de_depannage`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true]))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([null, false, false, null], [$devis->lieu_d_intervention, $devis->signe_chez_le_client, $devis->depannage_a_domicile, $devis->prix_du_devis_de_depannage])
3. $this->assertStringNotContainsString($absent, $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_devis_d_un_particulier_imprime_le_lieu_le_devis_gratuit_et_les_pieces_remplacees`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true)` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => " 12 rue des Lilas\n75012 Paris "]))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => " 12 rue des Lilas\n75012 Paris "])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(["12 rue des Lilas\n75012 Paris", false, true, null], [$devis->lieu_d_intervention, $devis->signe_chez_le_client, $devis->depannage_a_domicile, $devis->prix_du_devis_de_depannage])
3. $this->assertStringContainsString($attendu, $html)
4. $this->assertStringNotContainsString(DroitDeRetractation::TITRE, $html)
5. $this->assertStringNotContainsString('Devis payant', $html)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_payant_imprime_son_prix_toutes_taxes_comprises`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true, '35.50')` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas']))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Devis payant : 35,50 € TTC', $html)
3. $this->assertStringNotContainsString('Devis gratuit', $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_devis_d_un_professionnel_n_imprime_rien_meme_quand_le_magasin_a_coche_le_reglage`

- **Ligne** : 102
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true, '35.00')` ; `$this->emettre($this->creer(Client::factory()->professionnel()->create(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => tru…` ; `$this->creer(Client::factory()->professionnel()->create(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame([null, false, false, null], [$devis->lieu_d_intervention, $devis->signe_chez_le_client, $devis->depannage_a_domicile, $devis->prix_du_devis_de_depannage])
3. $this->assertStringNotContainsString($absent, $html)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_reglage_et_le_prix_du_devis_se_figent_a_l_envoi`

- **Ligne** : 121
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true)` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas']))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas'])` ; `$this->regler(true, '50.00')` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '3 rue Lepic'])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $envoye->fresh(), $envoye->client, self::lignes(), ['lieu_d_intervention' => '12 rue des Lilas'])` ; `$this->emettre($modifie)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString('Devis gratuit', $this->html($envoye->fresh()))
3. $this->assertStringContainsString('Devis payant : 50,00 € TTC', $this->html($brouillon))
4. $this->assertSame([StatutDevis::Brouillon, null, null], [$modifie->statut, $modifie->depannage_a_domicile, $modifie->prix_du_devis_de_depannage])
5. $this->assertStringContainsString('Devis payant : 50,00 € TTC', $this->html($modifie))
6. $this->assertSame([true, '50.00'], [$renvoye->fresh()->depannage_a_domicile, $renvoye->fresh()->prix_du_devis_de_depannage])
7. $this->assertStringContainsString('Devis payant : 50,00 € TTC', $this->html($renvoye->fresh()))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_de_depannage_sans_lieu_d_intervention_est_refuse`

- **Ligne** : 142
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true)` ; `$this->creer(self::particulier(), $attributs)` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => str_repeat('a', 501)])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Le geste aurait dû être refusé : {$message}") ⟵ DevisDeDepannageADomicileTest::assertRefus()
3. $this->assertSame($message, $refus->getMessage()) ⟵ DevisDeDepannageADomicileTest::assertRefus()
4. $this->assertRefus(DepannageADomicile::REFUS_SANS_LIEU, fn () => $this->creer(self::particulier(), $attributs))
5. $this->fail("Le geste aurait dû être refusé : {$message}") ⟵ DevisDeDepannageADomicileTest::assertRefus()
6. $this->assertSame($message, $refus->getMessage()) ⟵ DevisDeDepannageADomicileTest::assertRefus()
7. $this->assertRefus('Le lieu de l\'intervention ne doit pas dépasser 500 caractères.', fn () => $this->creer(self::particulier(), ['lieu_d_intervention' => str_repeat('a', 501)]))
8. $this->assertSame(0, Devis::query()->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_devenu_un_devis_de_depannage_ne_part_pas_sans_lieu`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer(self::particulier())` ; `$this->regler(true)` ; `$this->emettre($devis->fresh())` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh(), $devis->client, self::lignes(), ['lieu_d_intervention' => '12 rue des Lilas'])` ; `$this->emettre($modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail("Le geste aurait dû être refusé : {$message}") ⟵ DevisDeDepannageADomicileTest::assertRefus()
3. $this->assertSame($message, $refus->getMessage()) ⟵ DevisDeDepannageADomicileTest::assertRefus()
4. $this->assertRefus(DepannageADomicile::REFUS_D_ENVOI_SANS_LIEU, fn () => $this->emettre($devis->fresh()))
5. $this->assertSame([StatutDevis::Brouillon, null, null], [$devis->fresh()->statut, $devis->fresh()->numero, $devis->fresh()->depannage_a_domicile])
6. $this->assertSame(StatutDevis::Envoye, $this->emettre($modifie)->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_qui_part_apres_que_le_magasin_a_decoche_le_reglage_perd_son_lieu_et_sa_signature`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->regler(true)` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true])` ; `$this->regler(false)` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])` ; `$this->emettre($devis->fresh())`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertDontSeeText('Lieu de l\'intervention')
3. ->assertDontSeeText('Oui : le devis imprime le droit de rétractation et son formulaire')
4. $this->assertSame([null, false, false], [$envoye->fresh()->lieu_d_intervention, $envoye->fresh()->signe_chez_le_client, $envoye->fresh()->depannage_a_domicile])
5. $this->assertSame($envoye->fresh()->empreinteDeSaVersion(), (clone $envoye->fresh())->forceFill(['lieu_d_intervention' => null, 'signe_chez_le_client' => false])->empreinteDeSaVersion())
6. $this->assertStringNotContainsString($absent, $html)
7. ->assertDontSeeText('Lieu de l\'intervention')
8. ->assertDontSeeText('Devis signé chez le client')
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lieu_de_l_intervention_s_imprime_une_ligne_par_ligne_saisie`

- **Ligne** : 208
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->regler(true)` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"]))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"])` ; `app(DevisPdfGenerator::class)` ; `Livewire::test(ViewDevis::class, ['record' => $devis->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('Le PDF n\'imprime pas la première ligne du lieu.')
3. $this->fail("Le PDF n'imprime pas « {$texte} » sur la ligne qui suit la précédente du lieu.")
4. $this->assertEqualsWithDelta($premiere['x'], $suivante['x'], 0.01)
5. ->assertSeeHtml("12 rue des Lilas<br>\nBâtiment B<br>\n75012 Paris")
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_d_un_brouillon_fait_avant_le_reglage_preremplit_le_lieu`

- **Ligne** : 239
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->creer(self::particulier())` ; `$this->regler(true)` ; `Livewire::test(EditDevis::class, ['record' => $devis->getRouteKey()])` ; `->call('save')` ; `$this->creer(Client::factory()->professionnel()->create())` ; `Livewire::test(EditDevis::class, ['record' => $devisDuProfessionnel->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsVisible('lieu_d_intervention')
3. ->assertFormSet(['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"])
4. ->assertHasNoFormErrors()
5. $this->assertSame("12 rue des Lilas\nBâtiment B\n75012 Paris", $devis->fresh()->lieu_d_intervention)
6. ->assertFormFieldIsHidden('lieu_d_intervention')
7. ->assertFormSet(['lieu_d_intervention' => null])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_reglage_coche_entre_temps_vaut_des_l_enregistrement_du_devis`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas'])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $devis, $devis->client, self::lignes(), ['lieu_d_intervention' => '14 rue des Lilas', 'signe_chez_le_client' => true])` ; `$this->emettre($modifie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse((bool) app(TenantContext::class)->magasin()->depannage_a_domicile)
3. $this->assertSame(['14 rue des Lilas', true], [$modifie->lieu_d_intervention, $modifie->signe_chez_le_client])
4. $this->assertSame([StatutDevis::Envoye, true], [$this->emettre($modifie)->statut, $modifie->fresh()->depannage_a_domicile])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_signe_chez_le_client_le_devis_imprime_le_droit_de_retractation_et_son_formulaire`

- **Ligne** : 283
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true)` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true]))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas', 'signe_chez_le_client' => true])` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas']))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertStringContainsString($attendu, $html)
3. $this->assertTrue($signe->signe_chez_le_client)
4. $this->assertStringNotContainsString(DroitDeRetractation::TITRE, $this->html($nonSigne))
5. $this->assertStringNotContainsString('Devis signé chez le client', $this->html($nonSigne))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lieu_et_la_signature_chez_le_client_changent_l_empreinte_du_devis`

- **Ligne** : 308
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->regler(true)` ; `$this->emettre($this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas']))` ; `$this->creer(self::particulier(), ['lieu_d_intervention' => '12 rue des Lilas'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertNotSame($empreinte, (clone $devis)->forceFill(['lieu_d_intervention' => '14 rue des Lilas'])->empreinteDeSaVersion())
3. $this->assertNotSame($empreinte, (clone $devis)->forceFill(['signe_chez_le_client' => true])->empreinteDeSaVersion())
4. $this->assertSame($empreinte, $devis->fresh()->empreinteDeSaVersion())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_depannage_sur_un_devis_de_professionnel_et_un_prix_de_devis_nul`

- **Ligne** : 326
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creer(Client::factory()->professionnel()->create())` ; `$this->creer(self::particulier())` ; `DB::table('devis')` ; `DB::table('magasins')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->fail('La base aurait dû refuser cette écriture.')
3. $this->assertStringContainsString('check', strtolower($refus->getMessage()))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_formulaire_preremplit_le_lieu_avec_l_adresse_du_particulier_et_le_cache_pour_un_professionnel`

- **Ligne** : 360
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client (professionnel)`, `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->regler(true)` ; `Livewire::test(CreateDevis::class)` ; `->fillForm(['client_id' => $professionnel->id])` ; `->fillForm(['client_id' => $particulier->id])` ; `->fillForm(['lieu_d_intervention' => '', 'signe_chez_le_client' => true])` ; `->call('recevoirLesProduitsChoisis', [['produit_id' => $produit->id, 'quantite' => 1]])` ; `->call('create')` ; `->fillForm(['lieu_d_intervention' => "12 rue des Lilas\n75012 Paris"])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFormFieldIsHidden('lieu_d_intervention')
3. ->assertFormFieldIsHidden('signe_chez_le_client')
4. ->assertFormFieldIsVisible('lieu_d_intervention')
5. ->assertFormFieldIsVisible('signe_chez_le_client')
6. ->assertFormSet(['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"])
7. ->assertHasFormErrors(['lieu_d_intervention' => 'required'])
8. ->assertHasNoFormErrors()
9. $this->assertSame(["12 rue des Lilas\n75012 Paris", true], [$devis->lieu_d_intervention, $devis->signe_chez_le_client])
10. ->assertSeeText('Lieu de l\'intervention')
11. ->assertSeeText('12 rue des Lilas')
12. ->assertSeeText('Oui : le devis imprime le droit de rétractation et son formulaire')
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_lieu_suit_le_client_choisi_tant_que_la_personne_ne_l_a_pas_retape`

- **Ligne** : 402
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Client (professionnel)` ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->regler(true)` ; `Livewire::test(CreateDevis::class)` ; `->fillForm(['client_id' => $paul->id])` ; `->fillForm(['client_id' => $sylvie->id])` ; `->fillForm(['client_id' => $professionnel->id])` ; `->fillForm(['client_id' => $sansAdresse->id])` ; `->fillForm(['lieu_d_intervention' => '5 chemin du Mas, 13100 Aix-en-Provence'])` ; `->fillForm(['lieu_d_intervention' => ' '])` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['lieu_d_intervention' => $adresseDePaul])
3. ->assertFormSet(['lieu_d_intervention' => "3 rue Lepic\n75018 Paris"])
4. ->assertFormFieldIsHidden('lieu_d_intervention')
5. ->assertFormSet(['lieu_d_intervention' => null])
6. ->assertFormSet(['lieu_d_intervention' => $adresseDePaul])
7. ->assertFormSet(['lieu_d_intervention' => null])
8. ->assertFormSet(['lieu_d_intervention' => "3 rue Lepic\n75018 Paris"])
9. ->assertFormSet(['lieu_d_intervention' => '5 chemin du Mas, 13100 Aix-en-Provence'])
10. ->assertFormSet(['lieu_d_intervention' => '5 chemin du Mas, 13100 Aix-en-Provence'])
11. ->assertFormSet(['lieu_d_intervention' => $adresseDePaul])
12. ->assertFormSet(['client_id' => $sylvie->id, 'lieu_d_intervention' => "3 rue Lepic\n75018 Paris"])
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_modification_d_un_brouillon_change_le_lieu_avec_le_client_sauf_un_lieu_retape`

- **Ligne** : 446
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `creer()` ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : `$this->actingAs($this->proprietaireDe($this->magasin))`.
- **Geste** : `$this->regler(true)` ; `$this->creer($paul, ['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"])` ; `$this->creer($paul, ['lieu_d_intervention' => '5 chemin du Mas, 13100 Aix-en-Provence'])` ; `Livewire::test(EditDevis::class, ['record' => $deLAdresseDuClient->getRouteKey()])` ; `->fillForm(['client_id' => $sylvie->id])` ; `->call('save')` ; `Livewire::test(EditDevis::class, ['record' => $aPart->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. ->assertFormSet(['lieu_d_intervention' => "12 rue des Lilas\nBâtiment B\n75012 Paris"])
3. ->assertFormSet(['lieu_d_intervention' => "3 rue Lepic\n75018 Paris"])
4. ->assertHasNoFormErrors()
5. ->assertFormSet(['lieu_d_intervention' => '5 chemin du Mas, 13100 Aix-en-Provence'])
6. ->assertHasNoFormErrors()
7. $this->assertSame(["3 rue Lepic\n75018 Paris", $sylvie->id], [$deLAdresseDuClient->fresh()->lieu_d_intervention, $deLAdresseDuClient->fresh()->client_id])
8. $this->assertSame(['5 chemin du Mas, 13100 Aix-en-Provence', $sylvie->id], [$aPart->fresh()->lieu_d_intervention, $aPart->fresh()->client_id])
9. $this->assertArrayNotHasKey('lieu_preremplit', $aPart->fresh()->getAttributes())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
