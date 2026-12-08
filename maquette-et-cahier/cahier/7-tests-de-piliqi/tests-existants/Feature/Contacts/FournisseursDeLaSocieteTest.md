# `tests/Feature/Contacts/FournisseursDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (19)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 19 ; **assertions** (développées dans les aides) : 175 ; sorts : adapter 18, retirer 1

## `test_un_fournisseur_cree_dans_un_magasin_est_propose_dans_chaque_magasin_de_la_societe_et_jamais_ailleurs`

- **Ligne** : 80
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$fournisseur->id], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()))
4. $this->assertSame([$fournisseur->id], $contexte->runAs($this->lyon2, fn (): array => Fournisseur::query()->pluck('id')->all()))
5. $this->assertSame([], $contexte->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('id')->all()))
6. $this->assertTrue($contexte->runAs($this->lyon2, $existe))
7. $this->assertFalse($contexte->runAs($this->marseille, $existe))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_archivee_reste_de_la_societe_et_n_est_proposee_nulle_part`

- **Ligne** : 99
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseur)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertNotNull($contexte->runAs($magasin, fn (): ?Fournisseur => Fournisseur::withTrashed()->find($fournisseur->id)))
4. $this->assertNull($contexte->runAs($magasin, fn (): ?Fournisseur => Fournisseur::query()->find($fournisseur->id)))
5. $this->assertSame(0, $contexte->runAs($magasin, fn (): int => Fournisseur::withTrashed()->proposables()->count()))
6. $this->assertFalse($contexte->runAs($magasin, $existe))
7. $this->assertTrue($contexte->runAs($magasin, $existeParmiLesArchives))
8. $this->assertNull($contexte->runAs($this->marseille, fn (): ?Fournisseur => Fournisseur::withTrashed()->find($fournisseur->id)))
9. $this->assertFalse($contexte->runAs($this->marseille, $existeParmiLesArchives))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_d_une_autre_societe_deja_charge_est_refuse_sans_rien_ecrire`

- **Ligne** : 149
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp, DataProvider ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `TABLES_DES_ACHATS`.
- **Geste** : `app(TenantContext::class)` ; `->set($this->lyon1)` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $local, $lignes, ['date_facture' => '2026-10-09'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame($local->id, $geste(self::auteur(), $local, $lignes, $brouillon)->fournisseur_id)
4. $this->assertSame($deLyon2->id, $geste(self::auteur(), $deLyon2, $lignes, $brouillon)->fournisseur_id)
5. $this->assertThrows(fn () => $geste(self::auteur(), $etranger, $lignes, $brouillon), LogicException::class, Fournisseur::REFUS_AUTRE_SOCIETE)
6. $this->assertSame($avant, $this->instantaneDesTables(...self::TABLES_DES_ACHATS))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_d_un_autre_magasin_de_la_societe_sert_a_un_achat_et_au_produit_de_ce_seul_magasin`

- **Ligne** : 178
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 3, 'prix_unitaire_ht' => 4]], ['date_facture' => '2026-10-09'])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $facture)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([StatutFactureAchat::Validee, $fournisseur->id], [$validee->statut, $validee->fournisseur_id])
4. $this->assertSame($fournisseur->id, $produitDeLyon2->fournisseur_id)
5. $this->assertNull($contexte->runAs($this->lyon1, fn (): ?int => $produitDeLyon1->fresh()?->fournisseur_id))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_archive_d_une_autre_societe_ne_se_lit_pas_par_la_relation`

- **Ligne** : 204
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($fournisseurDeMarseille)` ; `->set($this->lyon1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
4. $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
5. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.") ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
6. $this->assertRefuseeParLaCleDeLaSociete($pointerVersMarseille, 'produits', 'fournisseur_id')
7. $this->assertNull($produit->fresh(['fournisseur'])?->fournisseur)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_fournisseur_archive_d_un_autre_magasin_de_la_societe_se_lit_par_la_relation`

- **Ligne** : 224
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($archive)` ; `->set($this->lyon2)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertNotNull($fournisseur)
4. $this->assertSame([$archive->id, true], [$fournisseur->id, $fournisseur->trashed()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_qu_un_achat_ou_un_produit_vise_le_fournisseur_d_une_autre_societe`

- **Ligne** : 244
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `FactureAchat`, `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->lyon1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
4. $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
5. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.") ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
6. $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs($table, $identifiant, ['fournisseur_id' => $deMarseille->id]), $table, 'fournisseur_id')
7. $this->assertSame(1, $this->dansUnPointDeSauvegarde(fn (): int => $this->ecrireSansDeclencheurs($table, $identifiant, ['fournisseur_id' => $deLyon2->id]))())
8. $this->assertSame($deLyon2->id, (int) DB::table($table)->where('id', $identifiant)->value('fournisseur_id'))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_societe_d_un_produit_et_d_un_achat_est_celle_de_leur_magasin_et_ne_change_jamais`

- **Ligne** : 265
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit`, `FactureAchat` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($this->lyon1)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$this->lyon1->societe_id, $this->lyon1->societe_id], [$produit->societe_id, $achat->societe_id])
4. $this->assertThrows(fn () => $donnee->forceFill(['societe_id' => $this->marseille->societe_id])->save(), LogicException::class, 'La société d\'une donnée d\'un magasin ne change jamais.')
5. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
6. $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
7. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.") ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
8. $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs('produits', $produit->id, ['societe_id' => $this->marseille->societe_id]), 'produits', 'magasin_id')
9. $this->fail('La base accepte qu\'un achat change de société.')
10. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage())
11. $this->assertStringContainsString('"factures_achat_societe_id_', (string) ($refus->errorInfo[2] ?? ''))
12. $this->assertSame($this->lyon1->societe_id, (int) DB::table($table)->where('id', $identifiant)->value('societe_id'))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fiche_de_fournisseur_ne_s_ecrit_pas_sans_societe_active`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `(new Fournisseur(['nom' => 'Grossiste forgé']))` ; `->fill(['telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => (new Fournisseur(['nom' => 'Grossiste forgé']))->noterSonAuteur($proprietaire)->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE)
4. $this->assertThrows(fn () => $lue->fill(['telephone' => '0400000000'])->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE)
5. $this->assertThrows(fn () => $lue->noterSonAuteur($proprietaire)->save(), LogicException::class, Fournisseur::REFUS_SANS_SOCIETE)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_ecriture_retient_le_magasin_ou_elle_est_faite`

- **Ligne** : 319
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'pays' => 'FR'])` ; `app(ModifierUneFicheAction::class)` ; `->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])` ; `$this->archiverLeFournisseurDeLaSociete($fiche)` ; `app(ArchiverUneFicheAction::class)` ; `->handle($proprietaire, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000001'])` ; `->set($this->lyon1)` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([$this->lyon1->id, $this->lyon1->id], $magasins())
4. $this->assertSame([$this->lyon1->id, $this->lyon2->id], $magasins())
5. $this->assertSame([$this->lyon1->id, null], $magasins())
6. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->restaurer($proprietaire, Fournisseur::withTrashed()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
7. $this->assertSame([$this->lyon1->id, null], $magasins())
8. $this->assertSame([$this->lyon1->id, null], $magasins())
9. $this->assertSame([$this->lyon1->id, $this->lyon2->id], $magasins())
10. $this->assertFalse($lue->isDirty())
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_un_magasin_d_ecriture_d_une_autre_societe`

- **Ligne** : 363
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame('23503', $refus->errorInfo[0] ?? null, $refus->getMessage()) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
4. $this->assertStringContainsString("\"{$table}_societe_id_{$colonne}_foreign\"", (string) ($refus->errorInfo[2] ?? '')) ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
5. $this->fail("La clé de {$table}.{$colonne} accepte une ligne d'une autre société.") ⟵ TestCase::assertRefuseeParLaCleDeLaSociete()
6. $this->assertRefuseeParLaCleDeLaSociete(fn (): int => $this->ecrireSansDeclencheurs('fournisseurs', $fiche->id, [$colonne => $this->marseille->id]), 'fournisseurs', $colonne)
7. $this->assertSame([$this->lyon1->id, $this->lyon1->id], array_map(intval(...), array_values((array) DB::table('fournisseurs')->where('id', $fiche->id)->first(['cree_dans_magasin_id', 'modifie_dans_magasin_id']))))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_siret_d_un_fournisseur_est_unique_dans_la_societe_et_libre_ailleurs`

- **Ligne** : 380
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerUneFicheAction::class)` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste Lyonnais', 'siret' => $siret, 'pays' => 'FR'])` ; `->handle($proprietaire, Fournisseur::class, ['nom' => 'Grossiste de Villeurbanne', 'siret' => $siret, 'pays' => 'FR'])` ; `->set($this->lyon2)` ; `$this->archiverLeFournisseurDeLaSociete($fiche)` ; `->set($this->marseille)` ; `->handle($this->proprietaireDe($this->marseille), Fournisseur::class, ['nom' => 'Grossiste Marseillais', 'siret' => $siret, 'pays' => 'FR'])` ; `DB::statement('ALTER TABLE fournisseurs DISABLE TRIGGER USER')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows($creerDansLyon2, LogicException::class, DoublonDUneFiche::SIRET_PRIS)
4. $this->assertSame('Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.', DoublonDUneFiche::SIRET_PRIS)
5. $this->assertStringNotContainsString('Lyon', DoublonDUneFiche::SIRET_PRIS)
6. $this->assertSame(1, Fournisseur::query()->count())
7. $this->assertThrows($creerDansLyon2, LogicException::class, DoublonDUneFiche::SIRET_PRIS)
8. $this->assertSame(0, Fournisseur::query()->where('nom', 'Grossiste de Villeurbanne')->count())
9. $this->assertSame(1, Fournisseur::withTrashed()->count())
10. $this->assertSame($siret, $accepte->siret)
11. $this->fail('L\'index unique (societe_id, siret) accepte un doublon.')
12. $this->assertSame('23505', $refus->errorInfo[0] ?? null, $refus->getMessage())
13. $this->assertStringContainsString('fournisseurs_societe_id_siret_unique', (string) ($refus->errorInfo[2] ?? ''))
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_societe_sans_magasin_n_a_aucun_fournisseur`

- **Ligne** : 425
- **Sort** : retirer
- **Module** : 4
- **Clé** : —
- **Données de départ** : préparation : setUp ; fabriques : `User`, `Societe (commeApresLInscription)` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)`.
- **Raison du retrait** : le test part d'une société inscrite sans aucun établissement : cet état n'existe plus (`societe-et-etablissements.md`, « Société et établissements » : « naît avec au moins un établissement (décision du 08/12/2026) » ; module 1, `tests/Feature/Inscription/PremierEtablissementTest` · `test_etablissements_choisis_a_l_inscription` (« au moins un »)).
- **Ce que les assertions deviennent** : l'inscription crée le ou les établissements cochés (module 1, `PremierEtablissementTest`) ; aucun écran ni aucune redirection « aucun établissement » ne sert à une société ; le cas réel qui reste, un compte sans établissement actif (tous fermés, ou aucun dans sa portée), est celui des tests « sans établissement actif ».
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(0, Fournisseur::query()->count())
4. $this->assertThrows(fn () => app(GererLesFournisseursDeLaSocieteAction::class)->creer($proprietaire, $proprietaire->societe, ['nom' => 'Grossiste forgé', 'pays' => 'FR']), LogicException::class, GererLesFournisseursDeLaSocieteAction::REFUS_SANS_MAGASIN)
5. $this->assertSame(0, Fournisseur::query()->count())
6. $this->assertSame(0, DB::table('fournisseurs')->where('societe_id', $proprietaire->societe_id)->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_d_un_autre_magasin_de_la_societe_modifie_la_fiche_pour_toute_la_societe_sans_l_archiver`

- **Ligne** : 444
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierUneFicheAction::class)` ; `->handle($responsable, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])` ; `app(ArchiverUneFicheAction::class)` ; `$this->archiverLeFournisseurDeLaSociete($fiche)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame('0400000000', $contexte->runAs($this->lyon1, fn (): ?string => Fournisseur::query()->findOrFail($fiche->id)->telephone))
4. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($responsable, Fournisseur::query()->findOrFail($fiche->id)), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
5. $this->assertSame([$fiche->id], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()))
6. $this->assertSame($responsable->id, $contexte->runAs($this->lyon1, fn (): ?int => Fournisseur::withTrashed()->findOrFail($fiche->id)->modifie_par))
7. $this->assertSame([], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->pluck('id')->all()))
8. $this->assertSame($this->proprietaireDe($this->lyon1)->id, $contexte->runAs($this->lyon1, fn (): ?int => Fournisseur::withTrashed()->findOrFail($fiche->id)->modifie_par))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_sans_le_droit_ou_d_une_autre_societe_ne_touche_pas_la_fiche`

- **Ligne** : 473
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `membre()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierUneFicheAction::class)` ; `->handle($vendeur, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000'])` ; `app(ArchiverUneFicheAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(ModifierUneFicheAction::class)->handle($vendeur, $lue, FicheLue::de($lue)->valeurs(), ['telephone' => '0400000000']), AuthorizationException::class)
4. $this->assertFalse(Gate::forUser($vendeur)->allows('update', $lue))
5. $this->assertThrows(fn () => app(ArchiverUneFicheAction::class)->archiver($responsableDeMarseille, $fiche), LogicException::class, ArchiverUneFicheAction::REFUS_FOURNISSEUR)
6. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs'))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_policy_ne_donne_la_fiche_que_dans_sa_societe_et_n_archive_jamais_dans_un_magasin`

- **Ligne** : 499
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `responsableDeTest()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `->set($this->lyon2)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(in_array($geste, ['view', 'update'], true), Gate::forUser($responsable)->allows($geste, $lue), $geste)
4. $this->assertFalse(Gate::forUser($responsable)->allows($geste, $deMarseille), "{$geste} sur une fiche d'une autre société")
5. $this->assertFalse(Gate::forUser($responsable)->allows('forceDelete', $lue))
6. $this->assertFalse(Gate::forUser($responsable)->allows($geste, $lue), "{$geste} sans magasin actif")
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_en_brouillon_d_un_autre_magasin_ne_se_valide_plus_apres_l_archivage`

- **Ligne** : 527
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $produit->id, 'quantite' => 2, 'prix_unitaire_ht' => 5]], ['date_facture' => '2026-10-09'])` ; `$this->archiverLeFournisseurDeLaSociete($fournisseur)` ; `->set($this->lyon2)` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), $brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertThrows(fn () => app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon), LogicException::class, 'Le fournisseur « Grossiste Lyonnais » a été archivé : sa restauration se demande dans l\'espace de la société avant de valider cette facture d\'achat.')
4. $this->assertSame(StatutFactureAchat::Brouillon, $brouillon->fresh()?->statut)
5. $this->assertSame(StatutFactureAchat::Validee, app(ValiderFactureAchatAction::class)->handle(self::auteur(), $brouillon)->statut)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_collaborateur_d_un_cabinet_ne_voit_dans_le_magasin_d_un_client_que_les_fournisseurs_de_ce_client`

- **Ligne** : 554
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `ouvrirUnCabinet()`, `lierLeCabinet()`, `collaborateur()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : `$this->actingAs($collaborateur)`.
- **Geste** : `$this->lierLeCabinet($cabinet, $this->lyon1)` ; `$this->lierLeCabinet($cabinet, $this->marseille)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::ouvrirUnCabinet()
4. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
5. $this->assertTrue($collaborateur->fresh()?->peutOuvrir($this->lyon1))
6. $this->assertTrue($collaborateur->fresh()?->peutOuvrir($this->marseille))
7. $this->assertSame(['Grossiste Lyonnais', 'Grossiste de Villeurbanne'], $contexte->runAs($this->lyon1, fn (): array => Fournisseur::query()->orderBy('id')->pluck('nom')->all()))
8. $this->assertSame(['Grossiste Marseillais'], $contexte->runAs($this->marseille, fn (): array => Fournisseur::query()->pluck('nom')->all()))
9. $this->assertSame(0, $contexte->runAsSociete($cabinet, fn (): int => Fournisseur::query()->count()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_scope_de_la_societe_echoue_ferme_sans_contexte_pour_un_fournisseur`

- **Ligne** : 577
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->expectException(TenantContextMissingException::class)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
