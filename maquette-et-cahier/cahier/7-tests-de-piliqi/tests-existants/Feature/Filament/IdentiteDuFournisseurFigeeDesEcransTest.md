# `tests/Feature/Filament/IdentiteDuFournisseurFigeeDesEcransTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (9)
- **Objet** : Écrans des produits, des achats et du stock.
- **Tests** : 9 ; **assertions** (développées dans les aides) : 84 ; sorts : adapter 9

## `test_la_fiche_a_change_et_la_copie_de_l_achat_valide_et_de_son_avoir_garde_l_ancienne_identite`

- **Ligne** : 85
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `NOUVEAU_NOM`, `NOUVEAU_SIRET`, `ANCIEN_NOM`, `ANCIEN_SIRET`, `NOM_DE_MARSEILLE`.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->assertSame([self::NOUVEAU_NOM, self::NOUVEAU_SIRET], [$fiche->nom, $fiche->siret])
4. $this->assertSame([self::ANCIEN_NOM, self::ANCIEN_SIRET], [$valide->copieFournisseur()->nom, $valide->copieFournisseur()->siret])
5. $this->assertSame([self::ANCIEN_NOM, self::ANCIEN_SIRET], [$avoir->copieFournisseur()->nom, $avoir->copieFournisseur()->siret])
6. $this->assertSame([self::NOUVEAU_NOM, self::NOUVEAU_SIRET], [$brouillon->copieFournisseur()->nom, $brouillon->copieFournisseur()->siret])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_achat_valide_montre_le_fournisseur_fige_et_celle_d_un_brouillon_la_fiche`

- **Ligne** : 103
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `NOUVEAU_NOM`, `NOM_DE_MARSEILLE`, `ANCIEN_SIRET`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ViewFactureAchat::class, ['record' => $this->valide->getRouteKey()])` ; `Livewire::test(ViewFactureAchat::class, ['record' => $this->brouillon->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (12) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee(self::ANCIEN_NOM)
5. ->assertDontSee(self::NOUVEAU_NOM)
6. ->assertDontSee(self::NOM_DE_MARSEILLE)
7. ->assertSuccessful()
8. ->assertSee(self::NOUVEAU_NOM)
9. ->assertDontSee(self::ANCIEN_NOM)
10. ->assertDontSee(self::NOM_DE_MARSEILLE)
11. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
12. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fiche_d_un_avoir_fournisseur_montre_le_fournisseur_fige_de_sa_facture_d_achat`

- **Ligne** : 122
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `NOUVEAU_NOM`, `NOM_DE_MARSEILLE`, `ANCIEN_SIRET`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ViewAvoirFournisseur::class, ['record' => $this->avoir->getRouteKey()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertSee(self::ANCIEN_NOM)
5. ->assertDontSee(self::NOUVEAU_NOM)
6. ->assertDontSee(self::NOM_DE_MARSEILLE)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_factures_d_achat_montre_le_nom_fige_et_celui_de_la_fiche_d_un_brouillon`

- **Ligne** : 136
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `NOUVEAU_NOM`, `NOM_DE_MARSEILLE`, `ANCIEN_SIRET`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ListFacturesAchat::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableColumnStateSet('fournisseur.nom', self::ANCIEN_NOM, $this->valide)
4. ->assertTableColumnStateSet('fournisseur.nom', self::NOUVEAU_NOM, $this->brouillon)
5. ->assertCanSeeTableRecords([$this->valide, $this->brouillon])
6. ->assertCanNotSeeTableRecords([$this->deMarseille])
7. ->assertDontSee(self::NOM_DE_MARSEILLE)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_liste_des_avoirs_fournisseur_montre_le_nom_fige`

- **Ligne** : 150
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `NOUVEAU_NOM`, `NOM_DE_MARSEILLE`, `ANCIEN_SIRET`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertTableColumnStateSet('factureAchat.fournisseur.nom', self::ANCIEN_NOM, $this->avoir)
4. ->assertCanSeeTableRecords([$this->avoir])
5. ->assertDontSee(self::NOUVEAU_NOM)
6. ->assertDontSee(self::NOM_DE_MARSEILLE)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_des_factures_d_achat_trouve_l_achat_valide_par_le_nom_fige_et_le_brouillon_par_celui_de_la_fiche`

- **Ligne** : 165
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `ANCIEN_SIRET`, `NOM_DE_MARSEILLE`, `NOUVEAU_NOM`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ListFacturesAchat::class)` ; `->searchTable('Lyonnais')` ; `->searchTable('grossiste lyonnais')` ; `->searchTable('Rhône')` ; `->searchTable('rhone')` ; `->searchTable('Marseillaise')` ; `->searchTable('Grossiste')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$this->valide])
4. ->assertCanNotSeeTableRecords([$this->brouillon, $this->deMarseille])
5. ->assertCanSeeTableRecords([$this->valide])
6. ->assertCanNotSeeTableRecords([$this->brouillon])
7. ->assertCanSeeTableRecords([$this->brouillon])
8. ->assertCanNotSeeTableRecords([$this->valide, $this->deMarseille])
9. ->assertCanSeeTableRecords([$this->brouillon])
10. ->assertCanNotSeeTableRecords([$this->valide])
11. ->assertCanNotSeeTableRecords([$this->valide, $this->brouillon, $this->deMarseille])
12. ->assertCanSeeTableRecords([$this->valide, $this->brouillon])
13. ->assertCanNotSeeTableRecords([$this->deMarseille])
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_recherche_des_avoirs_fournisseur_trouve_l_avoir_par_le_nom_fige`

- **Ligne** : 192
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `ANCIEN_SIRET`, `NOM_DE_MARSEILLE`, `NOUVEAU_NOM`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->searchTable('Lyonnais')` ; `->searchTable('lyonnais')` ; `->searchTable('Rhône')` ; `->searchTable('Marseillaise')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertCanSeeTableRecords([$this->avoir])
4. ->assertCanSeeTableRecords([$this->avoir])
5. ->assertCanNotSeeTableRecords([$this->avoir])
6. ->assertCanNotSeeTableRecords([$this->avoir])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_choix_de_la_facture_d_achat_a_crediter_lit_le_nom_fige`

- **Ligne** : 210
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `ANCIEN_NOM`, `NOUVEAU_NOM`, `ANCIEN_SIRET`, `NOM_DE_MARSEILLE`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test(ListAvoirsFournisseur::class)` ; `->mountAction('creer_avoir_fournisseur')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertFormFieldExists('facture_achat_id', 'mountedActionForm', function (Select $champ): bool { $options = $champ->getOptions(); return array_keys($options) === [$this->valide->id] && str_contains((string) $options[$this->valide->id], self::ANCIEN_NOM) && ! str_contains((string) $options[$this->valide->id], self::NOUVEAU_NOM) && array_keys($champ->getSearchResults('Lyonnais')) === [$this->valide->id] && $champ->getSearchResults('Rhône') === [] && $champ->getSearchResults('Marseillaise') === []; })
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_fournisseur_d_une_autre_societe_ne_parait_dans_les_ecrans_d_achat`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `fournisseurCreeDans()`, `achatChez()`, `fournisseurModifiePar()`, `responsableDeTest()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `NOM_DE_MARSEILLE`, `ANCIEN_NOM`, `NOUVEAU_NOM`, `ANCIEN_SIRET`, `NOUVEAU_SIRET`.
- **Geste** : `Livewire::test($liste)` ; `->searchTable('Marseillaise')` ; `Livewire::test(ListFacturesAchat::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. ->assertSuccessful()
4. ->assertDontSee(self::NOM_DE_MARSEILLE)
5. ->assertDontSee(self::NOM_DE_MARSEILLE)
6. ->assertCanSeeTableRecords([$this->deMarseille])
7. ->assertCanNotSeeTableRecords([$this->valide, $this->brouillon])
8. ->assertDontSee(self::ANCIEN_NOM)
9. ->assertDontSee(self::NOUVEAU_NOM)
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
