# `tests/Feature/Facturation/VisaDuBordereauTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (6)
- **Objet** : Devis, envois, relances, preuves d'opération et ventes hors de France.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 56 ; sorts : adapter 6

## `test_le_visa_se_note_une_fois_sur_le_bordereau_qui_fait_foi_et_s_inscrit_au_journal_d_audit`

- **Ligne** : 47
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($responsable, $ticket, '2026-10-12')` ; `->handle($responsable, $ticket, '2026-10-13')` ; `app(NoterBordereauDetaxeAction::class)` ; `->handle($responsable, $ticket, '2026FR000654321')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-10-12', $responsable->name, '2026FR000123456'], [$visa->date_visa, $visa->note_par_nom, $visa->bordereau->numero])
3. $this->assertCount(1, $entrees)
4. $this->assertEqualsCanonicalizing(['ticket' => $ticket->numero, 'bordereau' => '2026FR000123456', 'date_visa' => '2026-10-12'], $entrees[0]->nouvelles_valeurs)
5. $this->assertFalse(Facture::query()->whereKey($ticket->id)->visaANoter()->exists())
6. $this->assertThrows(fn () => app(NoterLeVisaDuBordereauAction::class)->handle($responsable, $ticket, '2026-10-13'), LogicException::class, 'Le visa du bordereau n° 2026FR000123456 est déjà noté, au 12/10/2026.')
7. $this->assertTrue(Facture::query()->whereKey($ticket->id)->visaANoter()->exists())
8. $this->assertSame(1, VisaDetaxe::query()->count())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_date_du_visa_est_bornee_et_un_ticket_sans_bordereau_n_en_recoit_pas`

- **Ligne** : 73
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($responsable, $vente, $jour)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $noter($sansBordereau, '2026-10-09'), LogicException::class, 'Le visa se note sur un ticket détaxé : notez d\'abord le n° de son bordereau de détaxe.')
3. $this->assertThrows(fn () => $noter($ticket, '2026-10-08'), InvalidArgumentException::class, 'Le visa ne peut pas précéder le ticket, du 09/10/2026.')
4. $this->assertThrows(fn () => $noter($ticket, '2026-10-10'), InvalidArgumentException::class, 'La date du visa ne peut pas être dans le futur.')
5. $this->assertThrows(fn () => $noter($ticket, '12/10/2026'), InvalidArgumentException::class, 'La date du visa n\'est pas une date valide.')
6. $this->assertSame(0, VisaDetaxe::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_ticket_detaxe_attend_son_visa_dans_l_a_faire_jusqu_a_ce_qu_il_soit_note`

- **Ligne** : 97
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($responsable, $premier, '2026-10-09')` ; `->handle($responsable, $second, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([UrgenceAFaire::Orange, false, 'Noter le visa', FactureResource::getUrl('view', ['record' => $premier]), '2026-10-09'], [$chose?->urgence, $chose?->aSurveiller, $chose?->bouton, $chose?->url, $chose?->date])
3. $this->assertSame([false, 'Noter le visa'], [$this->chose($this->proprietaireDe($magasin), $magasin, 'visas_detaxe')?->aSurveiller, $this->chose($this->proprietaireDe($magasin), $magasin, 'visas_detaxe')?->bouton])
4. $this->assertNull($this->chose($observateur, $magasin, 'visas_detaxe'))
5. $this->assertSame([2, FactureResource::urlDesVisasANoter()], [$chose?->nombre, $chose?->url])
6. ->assertCanSeeTableRecords([$premier, $second])
7. ->assertCanNotSeeTableRecords([$sansBordereau])
8. ->assertTableColumnStateSet('a_faire', ['À encaisser', 'Visa à noter'], $premier)
9. $this->assertNull($this->chose($responsable, $magasin, 'visas_detaxe'))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_note_le_visa_meme_dans_un_magasin_ferme`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FermerMagasinAction::class)` ; `->handle($proprietaire, Magasin::query()->findOrFail($magasin->id), MotifFermeture::Temporaire, 'password')` ; `Livewire::test(ViewFacture::class, ['record' => $ticket->getRouteKey()])` ; `->callAction('noter_visa_detaxe', ['date_visa' => '2026-10-09'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. ->assertActionHidden('noter_visa_detaxe')
3. ->assertSee('À noter dès qu\'il est connu')
4. ->assertHasNoActionErrors()
5. ->assertActionHidden('noter_visa_detaxe')
6. ->assertSee('le 09/10/2026, noté par '.$proprietaire->name)
7. $this->assertSame(1, VisaDetaxe::query()->count())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_ticket_detaxe_entierement_rendu_n_attend_plus_son_visa`

- **Ligne** : 162
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(ListFactures::class)` ; `Livewire::test(ViewFacture::class, ['record' => $rendu->getRouteKey()])` ; `Livewire::test(ViewFacture::class, ['record' => $enPartie->getRouteKey()])` ; `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($responsable, $rendu, '2026-10-09')` ; `app(ChosesAFaireDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertSame([1, FactureResource::getUrl('view', ['record' => $enPartie])], [$chose?->nombre, $chose?->url])
3. ->assertCanSeeTableRecords([$enPartie])
4. ->assertCanNotSeeTableRecords([$rendu])
5. ->assertActionHidden('noter_visa_detaxe')
6. ->assertActionVisible('noter_visa_detaxe')
7. $this->assertThrows(fn () => app(NoterLeVisaDuBordereauAction::class)->handle($responsable, $rendu, '2026-10-09'), LogicException::class, 'Ce ticket ne garde aucun bien taxé, tous ses articles ayant été rendus : aucune marchandise ne sort de l\'Union, et aucun visa n\'est attendu.')
8. $this->assertSame(0, VisaDetaxe::query()->count())
9. $this->assertContains(['groupe' => 'visa de détaxe à noter', 'nombre' => 1, 'montant' => null], app(ChosesAFaireDeLaSociete::class)->parMagasin($proprietaire)[$magasin->id] ?? [])
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_visa_ne_se_note_et_ne_se_compte_que_dans_le_magasin_actif`

- **Ligne** : 193
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `magasin()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)` ; `app(NoterLeVisaDuBordereauAction::class)` ; `->handle($responsable, $ticketAilleurs, '2026-10-09')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ VisaDuBordereauTest::magasin() → TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(NoterLeVisaDuBordereauAction::class)->handle($responsable, $ticketAilleurs, '2026-10-09'), LogicException::class, Facture::REFUS_INTROUVABLE)
3. $this->assertNull($this->chose($responsable, $magasin, 'visas_detaxe'))
4. $this->assertSame(1, $this->chose($responsableAilleurs, $ailleurs, 'visas_detaxe')?->nombre)
5. $this->assertSame(0, VisaDetaxe::query()->withoutGlobalScopes()->count())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
