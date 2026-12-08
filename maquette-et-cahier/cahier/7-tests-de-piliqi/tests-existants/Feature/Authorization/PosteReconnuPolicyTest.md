# `tests/Feature/Authorization/PosteReconnuPolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Rôles, autorisations et contrôle des droits.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 5 ; sorts : adapter 1

## `test_seuls_le_proprietaire_et_un_responsable_voient_reconnaissent_et_retirent_les_postes_du_magasin`

- **Ligne** : 22
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Browser/Equipe/PostesReconnusTest` · `test_postes_en_lecture_seule`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()`, `responsable()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, true, true, true, false, false], [$gerant->can('viewAny', PosteReconnu::class), $gerant->can('view', $poste), $gerant->can('create', PosteReconnu::class), $gerant->can('update', $poste), $gerant->can('update', $retire->fresh()), $gerant->can('view', $posteDAilleurs),], $gerant->name)
3. $this->assertSame([false, false, false, false], [$vendeur->can('viewAny', PosteReconnu::class), $vendeur->can('view', $poste), $vendeur->can('create', PosteReconnu::class), $vendeur->can('update', $poste),])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
