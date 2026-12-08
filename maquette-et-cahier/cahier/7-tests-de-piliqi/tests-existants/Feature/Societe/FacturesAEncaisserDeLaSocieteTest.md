# `tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (5)
- **Objet** : Espace de la société : « À faire », caisses et factures à encaisser.
- **Tests** : 5 ; **assertions** (développées dans les aides) : 36 ; sorts : adapter 5

## `test_le_proprietaire_voit_une_ligne_par_magasin`

- **Ligne** : 41
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `facture()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-01 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-20 10:00:00'))` ; `$this->travelTo(self::aParis('2026-11-02 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturesAEncaisserDeLaSociete::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => ['nombre' => 2, 'restant_du' => 17000, 'nombre_en_retard' => 1, 'restant_du_en_retard' => 5000], $villeurbanne->id => ['nombre' => 0, 'restant_du' => 0, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0],], $totaux)
3. ->assertSeeInOrder(['À encaisser', 'Restant dû', 'dont en retard', 'Lyon Centre', '2', '170,00 €', '1 · 50,00 €', 'Villeurbanne Gratte-Ciel', '0', '0,00 €', '0 · 0,00 €'])
4. ->assertSee(htmlspecialchars(FactureResource::urlDesFacturesAEncaisser($lyon)), escape: false)
5. ->assertDontSee(['Atelier Martin', 'Garage Durand'])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_administrateur_d_une_selection_ne_voit_que_ses_magasins`

- **Ligne** : 65
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `facture()`, `responsable()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturesAEncaisserDeLaSociete::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => ['nombre' => 1, 'restant_du' => 5000, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $totaux)
3. ->assertSeeInOrder(['Lyon Centre', '1', '50,00 €'])
4. ->assertDontSee(['Villeurbanne Gratte-Ciel', '120,00 €'])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_sans_l_autorisation_de_voir_toutes_les_factures_n_a_pas_de_ligne`

- **Ligne** : 87
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `facture()`, `responsable()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturesAEncaisserDeLaSociete::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => ['nombre' => 1, 'restant_du' => 5000, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $totaux)
3. ->assertSeeInOrder(['Lyon Centre', '50,00 €', 'Villeurbanne Gratte-Ciel', '—', '—', '—'])
4. ->assertDontSee('120,00 €')
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_dont_l_administrateur_ne_peut_pas_ouvrir_la_liste_des_factures_n_a_pas_de_ligne`

- **Ligne** : 114
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `facture()`, `responsable()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturesAEncaisserDeLaSociete::class)` ; `$this->get(TableauDeBord::getUrl(panel: 'societe', tenant: $lyon->societe))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => ['nombre' => 1, 'restant_du' => 5000, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $totaux)
3. ->assertSee(htmlspecialchars(FactureResource::urlDesFacturesAEncaisser($lyon)), escape: false)
4. ->assertDontSee(htmlspecialchars(FactureResource::urlDesFacturesAEncaisser($villeurbanne)), escape: false)
5. ->assertDontSee('120,00 €')
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_lecture_ne_rend_aucun_nom_de_client`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `facture()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(FacturesAEncaisserDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$lyon->id => ['nombre' => 1, 'restant_du' => 5000, 'nombre_en_retard' => 0, 'restant_du_en_retard' => 0]], $totaux)
3. $this->assertCount(3, $surLesFactures)
4. $this->assertStringStartsWith('select "id", "magasin_id", "total_ttc", "date_echeance" from "factures"', $surLesFactures[0])
5. $this->assertStringStartsWith('select "id", "facture_id", "montant_alloue" from "paiement_allocations"', $surLesFactures[1])
6. $this->assertStringStartsWith('select "id", "facture_id", "montant_alloue" from "avoir_allocations"', $surLesFactures[2])
7. $this->assertStringNotContainsString('Atelier Martin', json_encode($totaux))
8. $this->assertStringNotContainsString($facture->numero, json_encode($totaux))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
