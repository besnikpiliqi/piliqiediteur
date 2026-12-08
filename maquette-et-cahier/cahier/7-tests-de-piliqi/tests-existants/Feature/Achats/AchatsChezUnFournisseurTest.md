# `tests/Feature/Achats/AchatsChezUnFournisseurTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (11)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 76 ; sorts : adapter 11

## `test_dans_le_magasin_ne_rend_que_les_achats_et_avoirs_de_ce_magasin`

- **Ligne** : 93
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([[StatutFactureAchat::Brouillon, '2026-10-03', 700], [StatutFactureAchat::Validee, '2026-10-02', 2000]], array_map(fn (array $ligne): array => [$ligne['statut'], $ligne['jour'], $ligne['ht']], $lus['achats']),)
4. $this->assertSame([StatutAvoirFournisseur::Emise, StatutAvoirFournisseur::Brouillon], array_map(fn (array $ligne): StatutAvoirFournisseur => $ligne['statut'], array_reverse($lus['avoirs'])))
5. $this->assertSame([1000, 500], array_map(fn (array $ligne): int => $ligne['ht'], array_reverse($lus['avoirs'])))
6. $this->assertSame([2000, 1000], [$lus['total_achats_ht'], $lus['total_avoirs_ht']])
7. $this->assertSame(2400, $lus['total_achats_ttc'])
8. $this->assertSame(1200, $lus['total_avoirs_ttc'])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_total_de_lyon_1_ne_compte_ni_le_brouillon_ni_lyon_2`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertCount(3, $lus['achats'])
4. $this->assertSame([], $lus['avoirs'])
5. $this->assertSame([10003, 0], [$lus['total_achats_ht'], $lus['total_avoirs_ht']])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_par_magasin_compte_les_achats_valides_et_les_avoirs_emis_de_chaque_magasin_en_centimes`

- **Ligne** : 131
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['Lyon 1', 2, 10003, 0, 0, '2026-10-05'], ['Lyon 2', 1, 2000, 1, 1000, '2026-10-02'],], self::sansLeModele($lignes))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_achat_est_une_ligne_de_zeros`

- **Ligne** : 147
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['Lyon 1', 1, 1250, 0, 0, '2026-10-01'], ['Lyon 2', 0, 0, 0, 0, null],], self::sansLeModele($lignes))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_ne_lit_que_les_magasins_de_sa_portee`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `administrateur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([['Lyon 1', 2, 10003, 0, 0, '2026-10-05']], $lire($deLyon1))
4. $this->assertSame([['Lyon 2', 1, 2000, 1, 1000, '2026-10-02']], $lire($deLyon2))
5. $this->assertSame(['Lyon 1', 'Lyon 2'], array_column($lire($detous), 0))
6. $this->assertSame(['Lyon 1'], $this->service()->magasinsDeLaPortee($deLyon1, $societe)->pluck('nom')->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_par_magasin_ne_compte_jamais_une_autre_societe`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([2, 1], array_column($lignes, 'achats'))
4. $this->assertSame(['Lyon 1', 'Lyon 2'], array_map(fn (array $ligne): string => $ligne['magasin']->nom, $lignes))
5. $this->assertThrows(fn () => app(TenantContext::class)->runAsSociete($societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $societe, $deMarseille)), ModelNotFoundException::class,)
6. $this->assertCount(0, $this->service()->magasinsDeLaPortee($this->proprietaireDe($this->marseille), $societe))
7. $this->assertSame([], $this->service()->parMagasin($this->proprietaireDe($this->marseille), $societe, $this->fournisseur))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_archive_garde_ses_totaux`

- **Ligne** : 210
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->archiverLeFournisseurDeLaSociete($this->fournisseur)` ; `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([1, 0], array_column($lignes, 'achats'))
4. $this->assertSame([1250, 0], array_column($lignes, 'achats_ht'))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_achat_recu_sans_date_prend_le_jour_de_sa_validation_dans_le_calendrier_du_magasin`

- **Ligne** : 227
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `ouvrirUnAutreMagasinSitue()`, `achatChez()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aLHeureDe(Territoire::Martinique, '2027-01-31 23:30:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertInstanceOf(FauxRepertoireSirene::class, $repertoire) ⟵ TestCase::ouvrirUnAutreMagasinSitue() → TestCase::repertoireSireneFactice()
4. $this->assertSame([['Fort-de-France', 1, 3000, 0, 0, '2027-01-31']], self::sansLeModele($deLaMartinique))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_ttc_de_la_fiche_est_celui_qu_ecrit_la_facture_du_fournisseur`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatAuxMontantsDuFournisseur()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['10.00', '2.01', '12.01'], [(string) $achat->total_ht, (string) $achat->total_tva, (string) $achat->total_ttc])
4. $this->assertSame([[2000, 1000, 201]], $this->tauxEnregistres($achat))
5. $this->assertSame(['achats' => [[1000, 1201]], 'total_ht' => 1000, 'total_ttc' => 1201], $this->lusDans($this->lyon1))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_deux_achats_de_trois_centimes_font_huit_centimes_ttc`

- **Ligne** : 297
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame(['achats' => [[3, 4], [3, 4]], 'total_ht' => 6, 'total_ttc' => 8], $this->lusDans($this->lyon1))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_plusieurs_taux_additionnent_les_montants_enregistres_de_chaque_taux`

- **Ligne** : 313
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatAuxMontantsDuFournisseur()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([[2000, 1000, 201], [550, 333, 18]], $this->tauxEnregistres($deuxTaux))
4. $this->assertSame([[550, 200, 11]], $this->tauxEnregistres($unTaux))
5. $this->assertSame(['achats' => [[200, 211], [1333, 1552]], 'total_ht' => 1533, 'total_ttc' => 1763], $this->lusDans($this->lyon1))
6. $this->assertSame([['Lyon 1', 2, 1533, 0, 0, '2026-10-02'], ['Lyon 2', 0, 0, 0, 0, null]], self::sansLeModele(app(TenantContext::class)->runAsSociete($this->lyon1->societe, fn (): array => $this->service()->parMagasin($this->proprietaireDe($this->lyon1), $this->lyon1->societe, $this->fournisseur))))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
