# `tests/Feature/Stock/InventaireOuvertureTest.php`

- **Sort du fichier** : adapter
- **Module** : 5 (20)
- **Objet** : Achats, avoirs des fournisseurs et stock.
- **Tests** : 20 ; **assertions** (développées dans les aides) : 141 ; sorts : adapter 10, garder 10

## `test_un_produit_nait_de_la_validation_d_un_inventaire_d_ouverture_avec_son_cout`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `valider()` ; horloge : `$this->travelTo(self::aParis('2026-10-18 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20', 'seuil_alerte' => 3]…` ; `$this->valider($brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(0, Produit::query()->count())
3. $this->assertSame([StatutInventaireOuverture::Brouillon, null, '33.00'], [$brouillon->statut, $brouillon->numero, $brouillon->valeur_ht])
4. $this->assertSame([['CARNET-A5', 'Carnet A5', '4.90', '20.00', '1.5000', null, 12, 3, true], ['PRD-000001', 'Stylo bleu', '1.20', '20.00', '0.3000', null, 50, 0, true],], Produit::query()->orderBy('id')->get()->map(fn (Produit $produit): array => [$produit->reference, $produit->nom, $produit->prix_vente_ttc, $produit->taux_tva, $produit->cmup_ht, $produit->fournisseur_id, $produit->stock_quantite, $produit->seuil_alerte, $produit->suivi_stock,])->all(),)
5. $this->assertSame([StatutInventaireOuverture::Valide, "INV-{$magasin->code}-2026-000001", '33.00', self::auteur()->id], [$inventaire->statut, $inventaire->numero, $inventaire->valeur_ht, (int) $inventaire->valide_par])
6. $this->assertSame([[Produit::query()->where('reference', 'CARNET-A5')->value('id'), 'CARNET-A5', null], [Produit::query()->where('reference', 'PRD-000001')->value('id'), 'PRD-000001', null]], $inventaire->lignes()->get()->map(fn ($ligne): array => [$ligne->produit_id, $ligne->reference, $ligne->nouveau_produit])->all(),)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_inventaire_d_ouverture_entre_le_stock_au_cout_saisi_et_s_inscrit_au_journal_d_audit`

- **Ligne** : 125
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet(), ['produit_id' => $tasse->id, 'quantite' => 4, 'cout_unitaire_ht' => '3.25']])` ; `$this->valider($brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::InventaireOuvertureValide))
3. $this->assertSame([[$carnet->id, 'inventaire_ouverture', 10, '2.0000', 'inventaire_ouverture', $inventaire->id, $note, self::auteur()->id], [$tasse->id, 'inventaire_ouverture', 4, '3.2500', 'inventaire_ouverture', $inventaire->id, $note, self::auteur()->id],], MouvementStock::query()->orderBy('id')->get()->map(fn (MouvementStock $mouvement): array => [$mouvement->produit_id, $mouvement->type->value, $mouvement->quantite, $mouvement->cout_unitaire_ht, $mouvement->source_type, (int) $mouvement->source_id, $mouvement->note, (int) $mouvement->cree_par,])->all(),)
4. $this->assertSame([['2.0000', 10], ['3.2500', 4]], [[$carnet->cmup_ht, $carnet->stock_quantite], [$tasse->fresh()->cmup_ht, $tasse->fresh()->stock_quantite]])
5. $this->assertCount(1, $entrees)
6. $this->assertSame([(int) $magasin->id, self::auteur()->id, CategorieAudit::Operations, 'inventaire_ouverture', $inventaire->id, null], [(int) $entrees[0]->magasin_id, (int) $entrees[0]->auteur_id, $entrees[0]->categorie, $entrees[0]->cible_type, (int) $entrees[0]->cible_id, $entrees[0]->anciennes_valeurs],)
7. $this->assertSame(['inventaire' => $inventaire->numero, 'lignes' => [['cout_unitaire_ht' => '2.00', 'produit_cree' => true, 'quantite' => 10, 'reference' => 'CARNET-A5', 'suivi_stock' => true], ['cout_unitaire_ht' => '3.25', 'produit_cree' => false, 'quantite' => 4, 'reference' => 'TASSE', 'suivi_stock' => true],], 'valeur_ht' => '33.00',], $entrees[0]->nouvelles_valeurs)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_qui_ne_suit_pas_son_stock_ne_recoit_que_son_cout_sans_valeur_de_stock`

- **Ligne** : 171
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([ ['produit' => ['nom' => 'Carnet A5', 'reference' => 'CARNET-A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20', 'suivi_stock' => fal…` ; `$this->valider($brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['15.00', [[false, '0.00'], [true, '15.00']]], [$brouillon->valeur_ht, $this->suiviEtValeurDesLignes($brouillon)])
3. $this->assertSame([['CARNET-A5', false, 0, '2.0000'], ['STYLO', true, 50, '0.3000']], Produit::query()->orderBy('reference')->get()->map(fn (Produit $produit): array => [$produit->reference, $produit->suivi_stock, $produit->stock_quantite, $produit->cmup_ht])->all(),)
4. $this->assertSame([Produit::query()->where('reference', 'STYLO')->value('id')], MouvementStock::query()->pluck('produit_id')->all())
5. $this->assertSame(['15.00', [[false, '0.00'], [true, '15.00']]], [$inventaire->fresh()->valeur_ht, $this->suiviEtValeurDesLignes($inventaire)])
6. $this->assertSame(['inventaire' => $inventaire->numero, 'lignes' => [['cout_unitaire_ht' => '2.00', 'produit_cree' => true, 'quantite' => 10, 'reference' => 'CARNET-A5', 'suivi_stock' => false], ['cout_unitaire_ht' => '0.30', 'produit_cree' => true, 'quantite' => 50, 'reference' => 'STYLO', 'suivi_stock' => true],], 'valeur_ht' => '15.00',], $this->entreesDAudit($magasin->societe, ActionAuditee::InventaireOuvertureValide)[0]->nouvelles_valeurs)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_validation_relit_le_suivi_du_stock_de_chaque_produit`

- **Ligne** : 205
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([['produit_id' => $tasse->id, 'quantite' => 4, 'cout_unitaire_ht' => '3.25']])` ; `$this->valider($brouillon)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['13.00', [[true, '13.00']]], [$brouillon->valeur_ht, $this->suiviEtValeurDesLignes($brouillon)])
3. $this->assertSame(['0.00', [[false, '0.00']]], [$inventaire->fresh()->valeur_ht, $this->suiviEtValeurDesLignes($inventaire)])
4. $this->assertSame([0, '3.2500', 0], [$tasse->fresh()->stock_quantite, $tasse->fresh()->cmup_ht, MouvementStock::query()->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_inventaire_d_ouverture_n_est_plus_possible_apres_la_premiere_vente`

- **Ligne** : 236
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_APRES_LA_PREMIERE_VENTE`.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `$this->valider($brouillon)` ; `app(ModifierInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $brouillon, [self::ligneDUnNouveauCarnet()])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->valider($brouillon), LogicException::class, self::REFUS_APRES_LA_PREMIERE_VENTE)
3. $this->assertThrows(fn () => app(ModifierInventaireOuvertureAction::class)->handle(self::auteur(), $brouillon, [self::ligneDUnNouveauCarnet()]), LogicException::class, self::REFUS_APRES_LA_PREMIERE_VENTE)
4. $this->assertThrows(fn () => $this->saisir([self::ligneDUnNouveauCarnet()]), LogicException::class, self::REFUS_APRES_LA_PREMIERE_VENTE)
5. $this->assertSame([$vendu->id], Produit::query()->pluck('id')->all())
6. $this->assertSame([[StatutInventaireOuverture::Brouillon]], InventaireOuverture::query()->get()->map(fn (InventaireOuverture $inventaire): array => [$inventaire->statut])->all())
7. $this->assertFalse(self::auteur()->can('create', InventaireOuverture::class))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_valider_un_inventaire_exige_les_droits_choisis`

- **Ligne** : 272
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `membre()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()], $this->proprietaireDe($magasin))` ; `$this->valider($brouillon, $membre)` ; `$this->saisir([self::ligneDUnNouveauCarnet()], $membre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->valider($brouillon, $membre), AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertThrows(fn () => $this->saisir([self::ligneDUnNouveauCarnet()], $membre), AuthorizationException::class, LecteurDesDroits::REFUS)
4. $this->assertSame(0, Produit::query()->count())
5. $this->assertSame([StatutInventaireOuverture::Brouillon, 1], [$brouillon->fresh()->statut, InventaireOuverture::query()->count()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_membre_autorise_a_valider_les_achats_et_a_creer_des_produits_saisit_et_valide_un_inventaire`

- **Ligne** : 289
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->valider($this->saisir([self::ligneDUnNouveauCarnet()], $membre), $membre)` ; `$this->saisir([self::ligneDUnNouveauCarnet()], $membre)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutInventaireOuverture::Valide, $membre->id], [$inventaire->statut, (int) $inventaire->valide_par])
3. $this->assertSame(10, Produit::query()->sole()->stock_quantite)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_compte_de_cabinet_consulte_un_inventaire_et_ne_le_saisit_que_si_le_client_lui_accorde_achats_et_produits`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()], $this->proprietaireDe($magasin))` ; `$this->valider($brouillon, $collaborateur)` ; `app(ReglerLesAutorisationsDuCabinetAction::class)` ; `->handle($this->proprietaireDe($magasin), $lien, [...PermissionRegistry::parDefautDuCabinet(TypeDActivite::Commerce), PermissionRegistry::FACTURE_ACH…` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
  - A11 : ce que le test permet au cabinet chez son client hors des huit cases devient refusé ; ses refus restent, sans condition (`cabinets.md`).
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([true, false, false, false], [$collaborateur->can('view', $brouillon), $collaborateur->can('create', InventaireOuverture::class), $collaborateur->can('update', $brouillon), $collaborateur->can('valider', $brouillon),])
5. $this->assertThrows(fn () => $this->valider($brouillon, $collaborateur), AuthorizationException::class, LecteurDesDroits::REFUS)
6. $this->assertSame(0, Produit::query()->count())
7. $this->assertSame([true, true, true], [$collaborateur->can('create', InventaireOuverture::class), $collaborateur->can('update', $brouillon), $collaborateur->can('valider', $brouillon),])
8. $this->assertSame([StatutInventaireOuverture::Valide, $collaborateur->id], [$inventaire->statut, (int) $inventaire->valide_par])
9. $this->assertSame(1, Produit::query()->count())
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_inventaire_d_un_autre_magasin_est_introuvable`

- **Ligne** : 342
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `proprietaireDe()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `$this->valider($inventaireDeA)` ; `app(ModifierInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $inventaireDeA, [self::ligneDUnNouveauCarnet()])` ; `$this->saisir([['produit_id' => $tasseDeA->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']])` ; `app(TenantContext::class)` ; `->set($magasinA)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($this->proprietaireDe($magasinA)->can('view', $inventaireDeA))
3. $this->assertThrows(fn () => $this->valider($inventaireDeA), LogicException::class, InventaireOuverture::REFUS_INTROUVABLE)
4. $this->assertThrows(fn () => app(ModifierInventaireOuvertureAction::class)->handle(self::auteur(), $inventaireDeA, [self::ligneDUnNouveauCarnet()]), LogicException::class, InventaireOuverture::REFUS_INTROUVABLE)
5. $this->assertThrows(fn () => $this->saisir([['produit_id' => $tasseDeA->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']]), InvalidArgumentException::class, 'Ce produit est introuvable dans le magasin.')
6. $this->assertSame([0, 0], [InventaireOuverture::query()->count(), Produit::query()->count()])
7. $this->assertSame(StatutInventaireOuverture::Brouillon, $inventaireDeA->fresh()->statut)
8. $this->assertSame([$tasseDeA->id], Produit::query()->pluck('id')->all())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_inventaire_valide_ne_se_modifie_plus`

- **Ligne** : 364
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_VALIDE`.
- **Geste** : `$this->valider($this->saisir([self::ligneDUnNouveauCarnet()]))` ; `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `app(ModifierInventaireOuvertureAction::class)` ; `->handle(self::auteur(), $inventaire, [self::ligneDUnNouveauCarnet()])` ; `$this->valider($inventaire)` ; `$this->supprimer($inventaire)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (11) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => app(ModifierInventaireOuvertureAction::class)->handle(self::auteur(), $inventaire, [self::ligneDUnNouveauCarnet()]), LogicException::class, self::REFUS_VALIDE)
3. $this->assertThrows(fn () => $this->valider($inventaire), LogicException::class, 'Cet inventaire d\'ouverture est déjà validé.')
4. $this->assertThrows(fn () => $inventaire->fresh()->delete(), LogicException::class, self::REFUS_VALIDE)
5. $this->assertThrows(fn () => $inventaire->lignes()->sole()->update(['quantite' => 99]), LogicException::class, self::REFUS_VALIDE)
6. $this->assertThrows(fn () => $this->supprimer($inventaire), LogicException::class, self::REFUS_VALIDE)
7. $this->assertSame([10, 1, 10], [Produit::query()->sole()->stock_quantite, MouvementStock::query()->count(), $inventaire->lignes()->sole()->quantite])
8. $this->assertFalse(self::auteur()->can('update', $inventaire->fresh()))
9. $this->assertFalse(self::auteur()->can('delete', $inventaire->fresh()))
10. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
11. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_lu_avant_sa_validation_ne_se_supprime_plus_une_fois_valide`

- **Ligne** : 388
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `REFUS_VALIDE`.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `$this->valider($brouillon)` ; `$this->supprimer($brouillon)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutInventaireOuverture::Brouillon, $brouillon->statut)
3. $this->assertThrows(fn () => $this->supprimer($brouillon), LogicException::class, self::REFUS_VALIDE)
4. $this->assertThrows(fn () => $brouillon->delete(), LogicException::class, self::REFUS_VALIDE)
5. $this->assertSame([StatutInventaireOuverture::Valide, $numero, 1], [$brouillon->fresh()->statut, $brouillon->fresh()->numero, $brouillon->lignes()->count()])
6. $this->assertSame([10, 1], [Produit::query()->sole()->stock_quantite, MouvementStock::query()->count()])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_brouillon_se_supprime_sans_rien_creer_meme_apres_la_premiere_vente`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `membre()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `$this->supprimer($brouillon, $membre)` ; `$this->supprimer($brouillon)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->supprimer($brouillon, $membre), AuthorizationException::class, LecteurDesDroits::REFUS)
3. $this->assertThrows(fn () => $this->supprimer($brouillon), LogicException::class, 'Ce magasin est suspendu : seules la consultation et les téléchargements restent possibles.')
4. $this->assertSame(1, InventaireOuverture::query()->count())
5. $this->assertSame([0, 0, [$vendu->id]], [InventaireOuverture::query()->count(), LigneInventaireOuverture::query()->count(), Produit::query()->pluck('id')->all()])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_deja_recu_n_est_pas_inventorie_de_nouveau`

- **Ligne** : 433
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur`, `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $cable->id, 'quantite' => 2, 'pr…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $cable->id, 'quantite' => 2, 'prix_unitaire_ht' => 1]], ['date_facture' => '2026-01-15'])` ; `$this->saisir([['produit_id' => $cable->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']])` ; `$this->saisir([self::ligneDUnNouveauCarnet(), ['produit_id' => $tasse->id, 'quantite' => 3, 'cout_unitaire_ht' => '2.00']])` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $tasse->id, 'quantite' => 5, 'pr…` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $tasse->id, 'quantite' => 5, 'prix_unitaire_ht' => 2]], ['date_facture' => '2026-01-15'])` ….
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->saisir([['produit_id' => $cable->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']]), LogicException::class, 'Le produit « Câble USB-C » a déjà été reçu : seul un produit jamais reçu entre dans un inventaire d\'ouverture.',)
3. $this->assertThrows(fn () => $this->valider($brouillon), LogicException::class, 'Le produit « Tasse » a déjà été reçu : seul un produit jamais reçu entre dans un inventaire d\'ouverture.',)
4. $this->assertSame([StatutInventaireOuverture::Brouillon, 0, 5], [$brouillon->fresh()->statut, Produit::query()->where('nom', 'Carnet A5')->count(), $tasse->fresh()->stock_quantite])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_archive_n_entre_pas_dans_un_inventaire_d_ouverture`

- **Ligne** : 464
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([['produit_id' => $archive->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']])` ; `$this->saisir([self::ligneDUnNouveauCarnet(), ['produit_id' => $tasse->id, 'quantite' => 3, 'cout_unitaire_ht' => '2.00']])` ; `$this->valider($brouillon)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->saisir([['produit_id' => $archive->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00']]), LogicException::class, $message('Lampe'))
3. $this->assertThrows(fn () => $this->valider($brouillon), LogicException::class, $message('Tasse'))
4. $this->assertSame([StatutInventaireOuverture::Brouillon, 0], [$brouillon->fresh()->statut, Produit::query()->where('nom', 'Carnet A5')->count()])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_invalide_est_refusee_et_rien_n_est_enregistre`

- **Ligne** : 545
- **Sort** : adapter
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir($lignes)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->saisir($lignes), InvalidArgumentException::class, $message)
3. $this->assertSame(0, InventaireOuverture::query()->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_ligne_a_ses_bornes_est_acceptee`

- **Ligne** : 582
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([$ligne])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($valeur, $this->saisir([$ligne])->valeur_ht)
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_lignes_se_rangent_dans_leur_ordre_et_un_champ_vide_prend_sa_valeur_par_defaut`

- **Ligne** : 595
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([ 'premiere-ligne' => ['produit' => ['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '', 'reference' => ''], 'quantite'…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['Carnet A5', 0], ['Carnet A4', 1]], $inventaire->lignes()->get()->map(fn ($ligne): array => [$ligne->description, (int) $ligne->ordre])->all())
3. $this->assertSame([['nom' => 'Carnet A5', 'prix_vente_ttc' => '4.90', 'taux_tva' => '20.00', 'suivi_stock' => true, 'seuil_alerte' => 0], ['nom' => 'Carnet A4', 'prix_vente_ttc' => '5.90', 'taux_tva' => '20.00', 'suivi_stock' => true, 'seuil_alerte' => 0],], $inventaire->lignes()->orderBy('ordre')->get()->map(fn ($ligne): array => $ligne->nouveau_produit)->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_ou_une_reference_deja_pris_est_refuse`

- **Ligne** : 615
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([['produit_id' => $tasse->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00'], ['produit_id' => $tasse->id, 'quantite' => 2, 'cout_unita…` ; `$this->saisir([['produit' => ['nom' => 'Autre tasse', 'reference' => 'tasse', 'prix_vente_ttc' => '9.90'], 'quantite' => 1, 'cout_unitaire_ht' => '1.…`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->saisir([['produit_id' => $tasse->id, 'quantite' => 1, 'cout_unitaire_ht' => '1.00'], ['produit_id' => $tasse->id, 'quantite' => 2, 'cout_unitaire_ht' => '1.00']]), LogicException::class, 'Le produit « Tasse » figure déjà sur une autre ligne de cet inventaire d\'ouverture.',)
3. $this->assertThrows(fn () => $this->saisir([['produit' => ['nom' => 'Autre tasse', 'reference' => 'tasse', 'prix_vente_ttc' => '9.90'], 'quantite' => 1, 'cout_unitaire_ht' => '1.00']]), InvalidArgumentException::class, 'La référence « tasse » est déjà celle d\'un autre produit.',)
4. $this->assertSame(0, InventaireOuverture::query()->count())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_validation_repetee_avec_le_meme_jeton_rend_l_inventaire_deja_valide`

- **Ligne** : 638
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `$this->valider($brouillon, null, $jeton)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$premiere->id, $premiere->numero], [$seconde->id, $seconde->numero])
3. $this->assertSame([1, 10, 1], [Produit::query()->count(), Produit::query()->sole()->stock_quantite, MouvementStock::query()->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reception_corrigee_rejoue_l_entree_de_l_inventaire_a_son_cout`

- **Ligne** : 657
- **Sort** : garder
- **Module** : 5
- **Clé** : à reprendre par le module 5
- **Données de départ** : fabriques : `Fournisseur` ; aides : `ouvrirUneSociete()`, `valider()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->valider($this->saisir([self::ligneDUnNouveauCarnet()]))` ; `$this->saisir([self::ligneDUnNouveauCarnet()])` ; `app(ValiderFactureAchatAction::class)` ; `->handle(self::auteur(), app(CreerFactureAchatAction::class)->handle(self::auteur(), $fournisseur, [['produit_id' => $carnet->id, 'quantite' => 10, '…` ; `app(CreerFactureAchatAction::class)` ; `->handle(self::auteur(), $fournisseur, [['produit_id' => $carnet->id, 'quantite' => 10, 'prix_unitaire_ht' => 4]], ['date_facture' => '2026-01-15'])` ; `app(ModifierFactureAchatAction::class)` ; `->handle(self::auteur(), $achat, $fournisseur, [['produit_id' => $carnet->id, 'quantite' => 10, 'prix_unitaire_ht' => 6]])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame('3.0000', $carnet->fresh()->cmup_ht)
3. $this->assertSame(['4.0000', 20], [$carnet->fresh()->cmup_ht, $carnet->fresh()->stock_quantite])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
