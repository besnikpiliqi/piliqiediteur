# `tests/Feature/Tenancy/FournisseurDesComptesTest.php`

- **Sort du fichier** : adapter
- **Module** : 2 (4)
- **Objet** : Connexion : compte désigné par la saisie, témoins des postes reconnus.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 24 ; sorts : adapter 3, garder 1

## `test_l_adresse_d_un_compte_s_enregistre_en_minuscules_sans_espaces`

- **Ligne** : 32
- **Sort** : garder
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; fabriques : `User` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (3) :

~~~~~
1. $this->assertSame('jeanne.martin@maboutique.fr', $compte->fresh()->email)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_connexion_reussit_quelle_que_soit_la_casse_de_l_adresse`

- **Ligne** : 39
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Connexion::class)` ; `->fillForm(['login' => ' Jeanne@MaBoutique.FR ', 'password' => 'mot-de-passe-de-jeanne'])` ; `->call('authenticate')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasNoFormErrors()
3. $this->assertAuthenticatedAs($proprietaire)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_mot_de_passe_faux_reste_refuse_quelle_que_soit_la_casse_de_l_adresse`

- **Ligne** : 52
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; fabriques : `User` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `Livewire::test(Connexion::class)` ; `->fillForm(['login' => 'Jeanne@MaBoutique.FR', 'password' => 'mauvais-mot-de-passe'])` ; `->call('authenticate')`.
- **Ce qui change** :
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertHasErrors(['data.login' => Connexion::MESSAGE_ECHEC])
3. $this->assertGuest()
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_adresse_ne_designe_qu_un_proprietaire_et_un_identifiant_designe_tout_compte`

- **Ligne** : 72
- **Sort** : adapter
- **Module** : 2
- **Clé** : à reprendre par le module 2
- **Données de départ** : préparation : setUp ; fabriques : `User` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($proprietaire->id, $designe(['login' => 'Jeanne@MaBoutique.fr']))
3. $this->assertSame($proprietaire->id, $designe(['email' => 'jeanne@maboutique.fr']))
4. $this->assertSame($proprietaire->id, $designe(['login' => (string) $proprietaire->identifiantDeConnexion()]))
5. $this->assertSame($vendeur->id, $designe(['login' => $ecriture]), $ecriture)
6. $this->assertNull($designe(['login' => 'paul@maboutique.fr']))
7. $this->assertNull($designe(['email' => 'paul@maboutique.fr']))
8. $this->assertNull($designe(['login' => '01234567']))
9. $this->assertNull($designe(['login' => 'Paul']))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
