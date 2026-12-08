# `tests/Feature/Proprietes/DroitsEtIsolationAuHasardTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Droits et isolation tirés au hasard.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 18 ; sorts : adapter 1

## `test_un_compte_tire_au_hasard_ne_sort_jamais_de_son_magasin_ni_de_ses_droits`

- **Ligne** : 118
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Authorization/DroitsDesRolesTest` · `test_responsable_a_tous_les_droits_de_son_etablissement_jamais_de_la_societe`
- **Données de départ** : préparation : setUp ; fabriques : `Client`, `Produit`, `Fournisseur` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsableDeTest()`, `compte()` ; horloge : `$this->travelTo(self::aParis('2026-10-14 10:00:00'))` ; `$this->travelTo(self::aParis(Calendrier::ajouterJours('2026-10-14', ++$this->jour).' 10:00:00'))` ; comptes : `$this->actingAs($compte)` ; constantes lues : `GRAINE`, `NOMBRE_DE_CAS`, `CASES`.
- **Geste** : `app(TenantContext::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (18) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
3. $this->fail(sprintf("Le cas n° %d (graine %d) ne tient pas une règle.\nPlus petit cas qui échoue :\n%s\nÉchec : %s\nÀ garder comme test nommé, puis à corriger.", $rang, $tirage->graine, var_export($minimal, true), $echecMinimal->getMessage(),)) ⟵ VerifieDesProprietes::pourChaqueCas()
4. $this->assertSame($ouvre, $compte->peutOuvrir($autre), "Le {$cas['role']} du magasin {$cas['magasin']} ".($ouvre ? 'n\'ouvre pas' : 'ouvre')." {$autre->nom}.")
5. $this->assertSame($autorisations, $compte->autorisationsDans($autre), "Les autorisations du {$cas['role']} dans {$autre->nom} ne sont pas celles que le cas lui donne.")
6. $this->assertSame($ouvre && in_array($voir, $autorisations, true), $compte->can('viewAny', $modele), "{$modele} : la liste dans {$autre->nom} ne suit pas la case {$voir}.")
7. $this->assertSame($creationAttendue, $compte->can('create', $modele), "{$modele} : la création dans {$autre->nom} ne suit pas la case {$creer}".($modele === FactureAchat::class ? " ni la case {$voir}" : '').'.')
8. $this->assertFalse($fiche::query()->whereKey($fiche->getKey())->exists(), $fiche::class.' d\'un autre magasin se lit depuis '.$autre->nom.'.')
9. $this->assertFalse($compte->can('view', $fiche), $fiche::class.' d\'un autre magasin s\'ouvre depuis '.$autre->nom.'.')
10. $this->assertFalse($compte->can('update', $fiche), $fiche::class.' d\'un autre magasin se modifie depuis '.$autre->nom.'.')
11. $this->assertFalse(Fournisseur::query()->whereKey($fournisseur->getKey())->exists(), 'Un fournisseur d\'une autre société se lit depuis '.$autre->nom.'.')
12. $this->assertFalse($compte->can('view', $fournisseur), 'Un fournisseur d\'une autre société s\'ouvre depuis '.$autre->nom.'.')
13. $this->assertFalse($compte->can('update', $fournisseur), 'Un fournisseur d\'une autre société se modifie depuis '.$autre->nom.'.')
14. $this->assertTrue(Fournisseur::query()->whereKey($fournisseur->getKey())->exists(), 'Un fournisseur de la société ne se lit pas depuis '.$autre->nom.'.')
15. $this->assertSame($ouvre && in_array(PermissionRegistry::FOURNISSEUR_VIEW, $autorisations, true), $compte->can('view', $fournisseur), 'L\'ouverture d\'un fournisseur de la société depuis '.$autre->nom.' ne suit pas la case '.PermissionRegistry::FOURNISSEUR_VIEW.'.')
16. $this->assertSame($ouvre && in_array(PermissionRegistry::FOURNISSEUR_UPDATE, $autorisations, true) && in_array(PermissionRegistry::FOURNISSEUR_VIEW, $autorisations, true), $compte->can('update', $fournisseur), 'La modification d\'un fournisseur de la société depuis '.$autre->nom.' ne suit pas les cases '.PermissionRegistry::FOURNISSEUR_UPDATE.' et '.PermissionRegistry::FOURNISSEUR_VIEW.'.')
17. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
18. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
