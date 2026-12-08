# `tests/Feature/Societe/FermerEtRouvrirMagasinTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (31)
- **Objet** : Société, établissements, équipe, comptes et journal d'audit.
- **Tests** : 31 ; **assertions** (développées dans les aides) : 233 ; sorts : adapter 31

## `test_la_fermeture_exige_l_autorisation_dans_la_portee_et_le_mot_de_passe`

- **Ligne** : 88
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire, $sansLAutorisation, self::MOT_DE_PASSE_CHOISI)` ; `$this->fermer($magasin, MotifFermeture::Temporaire, $horsDeSaPortee, self::MOT_DE_PASSE_CHOISI)` ; `$this->fermer($magasin, MotifFermeture::Temporaire, $autorise, 'devine-au-hasard')` ; `$this->fermer($magasin, MotifFermeture::Temporaire, $autorise, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Temporaire, $sansLAutorisation, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
3. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Temporaire, $horsDeSaPortee, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
4. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Temporaire, $autorise, 'devine-au-hasard'), LogicException::class, MotDePasseRedemande::MESSAGE)
5. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
6. $this->assertSame([StatutMagasin::Ferme, StatutMagasin::Actif], [$magasin->fresh()->statut, $autre->fresh()->statut])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fermeture_cloture_les_journees_en_attente_et_s_inscrit_au_jet_270`

- **Ligne** : 113
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 15:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([['2026-10-05', 1, null], ['2026-10-06', 0, null], ['2026-10-07', 0, null]], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->nombre_ventes, $cloture->cree_par])->all(),)
3. $this->assertSame([['parametre' => 'statut_magasin', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => 'actif', 'nouvelle_valeur' => 'ferme', 'motif' => 'temporaire'], $proprietaire->id], [$evenement['donnees']['details'], $evenement['operateur']['id']],)
4. $this->assertSame(MotifFermeture::Temporaire, $magasin->fresh()->motif_fermeture)
5. $this->assertSame([self::aParis('2026-10-07 15:00:00')->getTimestamp(), MotifFermeture::Temporaire, $proprietaire->id, $proprietaire->name], [$periode->fin->getTimestamp(), $periode->motif_fin, (int) $periode->fermee_par, $periode->fermee_par_nom])
6. $this->assertSame([['statut' => 'actif'], ['motif' => 'temporaire', 'statut' => 'ferme'], $proprietaire->id], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, (int) $entree->auteur_id])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_passe_en_lecture_seule_et_ne_produit_plus_de_ticket_z`

- **Ligne** : 140
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 01:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Cessation)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([true, 'Ce magasin est fermé'], [$ferme->estEnLectureSeule(), $ferme->motifDeLectureSeule()])
4. $this->assertThrows(fn () => $this->vendre($magasin), VenteNonAutoriseeException::class, 'Ce magasin est fermé : seules la consultation et les téléchargements restent possibles.')
5. $this->assertSame(['2026-10-05'], ClotureCaisse::query()->pluck('date_cloture')->all())
6. $this->assertSame(1, Facture::query()->count())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reouverture_reprend_le_meme_registre_les_memes_series_et_les_memes_grands_totaux`

- **Ligne** : 158
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['TK-MABOUT-2026-000001', 'TK-MABOUT-2026-000002'], [$premier->numero, $second->numero])
3. $this->assertSame([[1, 1200], [2, 2400]], $ventes)
4. $this->assertSame(1, $evenements->where('type', '260')->count())
5. $this->assertSame(range(1, $evenements->count()), $evenements->pluck('sequence')->all())
6. $this->assertSame(['parametre' => 'statut_magasin', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => 'ferme', 'nouvelle_valeur' => 'actif'], $evenements->where('type', '270')->last()->contenuSigne()['donnees']['details'],)
7. $this->assertSame(2, PeriodeActivite::query()->where('magasin_id', $magasin->id)->count())
8. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_aucun_ticket_z_n_est_produit_pour_les_jours_de_fermeture`

- **Ligne** : 184
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-11 01:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `$this->artisan('app:cloturer-caisses-automatiquement')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. ->assertSuccessful()
3. $this->assertSame([['2026-10-05', 'Z-MABOUT-2026-000001'], ['2026-10-09', 'Z-MABOUT-2026-000002'], ['2026-10-10', 'Z-MABOUT-2026-000003']], ClotureCaisse::query()->orderBy('date_cloture')->get()->map(fn (ClotureCaisse $cloture): array => [$cloture->date_cloture, $cloture->numero])->all(),)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_premier_ticket_z_apres_la_reouverture_est_celui_du_premier_jour_non_cloture`

- **Ligne** : 203
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 09:00:00'))` ; `$this->travelTo(self::aParis('2026-10-07 19:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['2026-10-07'], $enAttente->all())
3. $this->assertSame(['2026-10-07', 'Z-MABOUT-2026-000002', 1], [$cloture->date_cloture, $cloture->numero, $cloture->nombre_ventes])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_fermer_et_rouvrir_le_meme_jour_ne_produit_qu_un_z_et_reprend_les_ventes_le_lendemain`

- **Ligne** : 227
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 11:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 12:00:00'))` ; `$this->travelTo(self::aParis('2026-10-06 09:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(CloturerLesJourneesAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->vendre($magasin), LogicException::class, 'La journée du 05/10/2026 est clôturée : les ventes reprennent demain.')
3. $this->assertSame([], app(CloturerLesJourneesAction::class)->journeesEnAttente(Calendrier::deParis()->aujourdhui())->all())
4. $this->assertSame('TK-MABOUT-2026-000002', $this->vendre($magasin)->numero)
5. $this->assertSame(['2026-10-05'], ClotureCaisse::query()->pluck('date_cloture')->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_fermeture_pour_cession_sort_le_stock_au_cout_moyen_et_remet_la_valeur_hors_taxe`

- **Ligne** : 253
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `produitEnStock()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `(new StockDuMagasinCede($magasin, '28.75', []))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(MotifFermeture::Cession, PeriodeActivite::query()->where('magasin_id', $magasin->id)->sole()->motif_fin)
3. $this->assertSame([[$carnet->id, 10, '2.5000', 'magasin', $magasin->id, $proprietaire->id], [$stylo->id, 3, '1.2500', 'magasin', $magasin->id, $proprietaire->id]], MouvementStock::query()->where('type', TypeMouvementStock::SortieCession->value)->orderBy('produit_id')->get() ->map(fn (MouvementStock $sortie): array => [$sortie->produit_id, $sortie->quantite, $sortie->cout_unitaire_ht, $sortie->source_type, (int) $sortie->source_id, (int) $sortie->cree_par])->all(),)
4. $this->assertSame([[0, '2.5000'], [0, '1.2500'], [-2, '0.8000'], [0, '5.0000']], array_map(fn (Produit $produit): array => [$produit->fresh()->stock_quantite, $produit->fresh()->cmup_ht], [$carnet, $stylo, $gomme, $service]))
5. $this->assertSame(['motif' => 'cession', 'produits_en_stock_negatif' => ["GOMME {$gomme->nom} (-2)"], 'produits_sortis' => 2, 'statut' => 'ferme', 'valeur_stock_sorti_ht' => '28.75'], $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinFerme)[0]->nouvelles_valeurs,)
6. Notification::assertSentTo($proprietaire, StockDuMagasinCede::class, fn (StockDuMagasinCede $avis): bool => $avis->valeurHt === '28.75' && $avis->produitsEnStockNegatif === ["GOMME {$gomme->nom} (-2)"])
7. $this->assertStringContainsString('Valeur du stock au coût moyen : 28,75 € HT', (new StockDuMagasinCede($magasin, '28.75', []))->toDatabase($proprietaire)['body'])
8. $this->assertTrue($magasin->fresh()->aEteCede())
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_cede_un_magasin_en_retapant_son_nom`

- **Ligne** : 282
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cession, $administrateur, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique')` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma boutique')` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, $administrateur, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique'), AuthorizationException::class)
3. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma boutique'), LogicException::class, FermerMagasinAction::MESSAGE_CONFIRMATION)
4. $this->assertSame(StatutMagasin::Actif, $magasin->fresh()->statut)
5. $this->assertTrue($magasin->fresh()->aEteCede())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cede_ne_se_rouvre_pas`

- **Ligne** : 296
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, RouvrirMagasinAction::MESSAGE_CEDE)
3. $this->assertSame([StatutMagasin::Ferme, 1], [$magasin->fresh()->statut, PeriodeActivite::query()->where('magasin_id', $magasin->id)->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reouverture_d_un_siret_ferme_a_l_insee_est_refusee`

- **Ligne** : 306
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, ControleSirene::MOTIF_ETABLISSEMENT_FERME)
3. $this->assertSame([StatutMagasin::Ferme, 1], [$magasin->fresh()->statut, PeriodeActivite::query()->where('magasin_id', $magasin->id)->count()])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reouverture_attend_la_confirmation_sirene_si_l_insee_ne_repond_pas`

- **Ligne** : 322
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `$this->vendre($magasin)` ; `app(TenantContext::class)` ; `$this->artisan('app:reverifier-sirene')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutMagasin::Actif, null, false], [$rouvert->statut, $rouvert->etablissement_verifie_le, $rouvert->peutVendre()])
3. $this->assertThrows(fn () => $this->vendre($magasin), VenteNonAutoriseeException::class)
4. ->assertSuccessful()
5. $this->assertTrue($magasin->fresh()->peutVendre())
6. $this->assertSame('TK-MABOUT-2026-000001', $this->vendre($magasin)->numero)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_ne_leve_jamais_la_suspension_de_l_editeur`

- **Ligne** : 341
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `$this->vendre($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(StatutMagasin::Actif, $rouvert->statut)
3. $this->assertNotNull($rouvert->suspendu_le)
4. $this->assertSame([true, 'Ce magasin est suspendu'], [$rouvert->estEnLectureSeule(), $rouvert->motifDeLectureSeule()])
5. $this->assertThrows(fn () => $this->vendre($magasin), VenteNonAutoriseeException::class)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_suspendu_peut_etre_ferme_et_reste_suspendu`

- **Ligne** : 356
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_etablissement_deja_ferme`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cessation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Cessation, $suspendu->getTimestamp()], [$ferme->statut, $ferme->motif_fermeture, $ferme->suspendu_le->getTimestamp()])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_evenements_de_fermeture_et_de_reouverture_sont_emis_pour_les_abonnements`

- **Ligne** : 376
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->creerLeMagasinDuSiege($societe, 'Boutique', substr(FauxRepertoireSirene::siretDeLaBoutique($societe->siren), 9))` ; `$this->fermer($boutique, MotifFermeture::Temporaire, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `$this->fermer($siege, MotifFermeture::Temporaire, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->rouvrir($siege, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->rouvrir($boutique, $proprietaire, self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. Event::assertNotDispatched(MagasinFerme::class)
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. Event::assertDispatchedTimes(SocieteValidee::class, 1)
4. Event::assertDispatched(SocieteValidee::class, fn (SocieteValidee $evenement): bool => $evenement->societe->is($societe))
5. $this->assertSame([[$siege->id, $premiere->id], [$boutique->id, $periodeDeLaBoutique->id]], Event::dispatched(MagasinOuvert::class)->map(fn (array $appel): array => [$appel[0]->magasin->id, $appel[0]->periode->id])->all(),)
6. $this->assertSame([[$siege->id, $premiere->id, MotifFermeture::Temporaire]], Event::dispatched(MagasinFerme::class)->map(fn (array $appel): array => [$appel[0]->magasin->id, $appel[0]->periode->id, $appel[0]->periode->motif_fin])->all())
7. $this->assertSame([[$siege->id, $seconde->id]], Event::dispatched(MagasinRouvert::class)->map(fn (array $appel): array => [$appel[0]->magasin->id, $appel[0]->periode->id])->all())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_ni_un_responsable_ni_un_compte_de_cabinet_ne_ferment_ne_rouvrent_ni_ne_cedent_un_magasin`

- **Ligne** : 408
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `responsable()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($ferme, MotifFermeture::Temporaire)` ; `$this->fermer($magasin, MotifFermeture::Temporaire, $compte, self::MOT_DE_PASSE_CHOISI)` ; `$this->fermer($magasin, MotifFermeture::Cession, $compte, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique')` ; `$this->rouvrir($ferme, $compte, self::MOT_DE_PASSE_CHOISI)` ; `app(ChangerSiretAction::class)` ; `->handle($compte, $magasin->fresh(), '00099', self::MOT_DE_PASSE_CHOISI)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
  - A8 : aucun compte d'un cabinet n'ouvre un établissement du client ; il lit dans le dossier du client (`cabinets.md`, 07/12/2026).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Temporaire, $compte, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
5. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, $compte, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique'), AuthorizationException::class)
6. $this->assertThrows(fn () => $this->rouvrir($ferme, $compte, self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
7. $this->assertThrows(fn () => app(ChangerSiretAction::class)->handle($compte, $magasin->fresh(), '00099', self::MOT_DE_PASSE_CHOISI), AuthorizationException::class)
8. $this->assertSame([StatutMagasin::Actif, StatutMagasin::Ferme], [$magasin->fresh()->statut, $ferme->fresh()->statut])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_fermeture_ferme_d_office_les_caisses_personnelles_et_garde_l_equipe`

- **Ligne** : 432
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 18:00:00'))` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([ModeFermetureCaisse::Automatique, [$ticket->id]], [$releve->mode_fermeture, $releve->factures->modelKeys()])
3. $this->assertSame($affectations, Affectation::query()->where('magasin_id', $magasin->id)->count())
4. $this->assertTrue($vendeur->fresh()->peutOuvrir($magasin->fresh()))
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_les_comptes_d_un_magasin_cede_ou_ferme_pour_cessation_sont_gardes`

- **Ligne** : 458
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($cede, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `$this->fermer($cesse, MotifFermeture::Cessation)` ; `app(ChangerStatutCompteAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutCompte::Actif, $identifiant, (int) $magasin->id], [$compte->statut, $compte->identifiantDeConnexion(), (int) $compte->magasinDeSonIdentifiant()?->id], $compte->name)
3. $this->assertSame(1, Affectation::query()->where('user_id', $compte->id)->where('magasin_id', $magasin->id)->count(), $compte->name)
4. $this->assertTrue($compte->peutOuvrir($magasin->fresh()), $compte->name)
5. $this->assertTrue($magasin->fresh()->estEnLectureSeule())
6. $this->assertSame(StatutCompte::Retire, $vendeurDuCede->refresh()->statut)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_faite_avant_le_verrou_du_registre_entre_dans_le_releve_ferme_d_office`

- **Ligne** : 492
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 18:00:00'))` ; `$this->travel(1)` ; comptes : `$this->actingAs($vendeur)`.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurCaissesPersonnelles::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(Facture::class, $ticket)
3. $this->assertSame([ModeFermetureCaisse::Automatique, [$ticket->id], 1], [$releve->mode_fermeture, $releve->factures->modelKeys(), $releve->paiements->count()])
4. $this->assertSame([1, '12.00'], [ClotureCaisse::query()->sole()->nombre_ventes, ClotureCaisse::query()->sole()->total_ttc])
5. $this->assertSame([], app(VerificateurCaissesPersonnelles::class)->vendeursAvecCaisseOuverte(Calendrier::deParis()->aujourdhui())->all())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cede_perd_l_indication_d_etablissement_principal`

- **Ligne** : 519
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ChoisirEtablissementPrincipalAction::class)` ; `->handle($proprietaire, $magasin->fresh(), true)` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, false], [$cede->aEteCede(), $cede->est_etablissement_principal])
3. $this->assertSame([true, false], [$entree->anciennes_valeurs['est_etablissement_principal'], $entree->nouvelles_valeurs['est_etablissement_principal']])
4. $this->assertThrows(fn () => app(ChoisirEtablissementPrincipalAction::class)->handle($proprietaire, $magasin->fresh(), true), LogicException::class, ChoisirEtablissementPrincipalAction::MESSAGE_CEDE)
5. $this->assertFalse($magasin->fresh()->est_etablissement_principal)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_sans_reponse_de_l_insee_garde_l_adresse_enregistree_par_la_societe`

- **Ligne** : 541
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(ModifierEtablissementAction::class)` ; `->handle($proprietaire, $magasin->fresh(), ['adresse' => '12 rue Corrigée par la société', 'complement_adresse' => 'Bâtiment B'])` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)` ; `app(TenantContext::class)` ; `$this->artisan('app:reverifier-sirene')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([null, null], [$magasin->fresh()->etablissement_verifie_le, $creePendantLaPanne->fresh()->etablissement_verifie_le])
3. ->assertSuccessful()
4. $this->assertSame([true, '12 rue Corrigée par la société', 'Bâtiment B', '75001'], [$rouvert->peutVendre(), $rouvert->adresse, $rouvert->complement_adresse, $rouvert->code_postal])
5. $this->assertSame([true, '1 RUE DE LA REPUBLIQUE', null, '75001'], [$nouveau->peutVendre(), $nouveau->adresse, $nouveau->complement_adresse, $nouveau->code_postal])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_la_validation_un_magasin_ferme_se_rouvre_sans_periode_d_activite_et_ne_se_cede_pas`

- **Ligne** : 570
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `$this->fermer($magasin, MotifFermeture::Cessation)` ; `$this->rouvrir($magasin)` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique'), LogicException::class, FermerMagasinAction::MESSAGE_CESSION_AVANT_VALIDATION)
3. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique'), LogicException::class, FermerMagasinAction::MESSAGE_CESSION_AVANT_VALIDATION)
4. $this->assertSame([StatutMagasin::Actif, null, false], [$rouvert->statut, $rouvert->motif_fermeture, $rouvert->peutVendre()])
5. $this->assertSame([0, 0], [PeriodeActivite::query()->where('magasin_id', $magasin->id)->count(), SiretMagasin::query()->where('magasin_id', $magasin->id)->count()])
6. $this->assertSame([['parametre' => 'statut_magasin', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => 'ferme', 'nouvelle_valeur' => 'actif'], $proprietaire->id], [$evenement['donnees']['details'], $evenement['operateur']['id']],)
7. $this->assertSame([['statut' => 'ferme', 'territoire' => 'metropole'], ['etablissement_verifie' => true, 'statut' => 'actif', 'territoire' => 'metropole'], $proprietaire->id], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, (int) $entree->auteur_id])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_avant_la_validation_la_reouverture_d_un_siret_ferme_a_l_insee_est_refusee`

- **Ligne** : 598
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, ControleSirene::MOTIF_ETABLISSEMENT_FERME)
3. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Temporaire], [$magasin->fresh()->statut, $magasin->fresh()->motif_fermeture])
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_rouvert_avant_la_validation_entre_en_activite_a_la_validation`

- **Ligne** : 616
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_ouvert_refuse`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `$this->fermer($siege, MotifFermeture::Temporaire, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->rouvrir($siege, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `$this->vendre($siege)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertSame(0, PeriodeActivite::query()->where('magasin_id', $siege->id)->count())
2. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
3. $this->assertSame([(string) $siege->siret], SiretMagasin::query()->where('magasin_id', $siege->id)->whereNull('retire_le')->pluck('siret')->all())
4. Event::assertDispatched(MagasinOuvert::class, fn (MagasinOuvert $evenement): bool => $evenement->magasin->is($siege) && $evenement->periode->is($periode))
5. $this->assertSame('TK-MABOUT-2026-000001', $this->vendre($siege)->numero)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_dont_le_siret_change_pendant_le_controle_sirene_est_refusee`

- **Ligne** : 664
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_proprietaire_rouvre_apres_le_controle_au_repertoire`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, RouvrirMagasinAction::MESSAGE_CONTROLE_PERIME)
3. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Temporaire, $nouveauSiret, null], [$refuse->statut, $refuse->motif_fermeture, $refuse->siret, $refuse->etablissement_verifie_le])
4. $this->assertSame([['concluante', $ancienSiret], ['indisponible', $nouveauSiret]], $this->controlesDeLEtablissement($magasin))
5. $this->assertSame(['ferme'], $this->changementsDeStatut($magasin))
6. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinRouvert))
7. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, ControleSirene::MOTIF_ETABLISSEMENT_FERME)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_reouverture_pendant_laquelle_la_societe_passe_en_lecture_seule_est_refusee`

- **Ligne** : 713
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->rouvrir($magasin), AuthorizationException::class, LecteurDesDroits::REFUS_DANS_LA_SOCIETE)
3. $this->assertTrue($magasin->societe->fresh()->estEnLectureSeule())
4. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Temporaire], [$magasin->fresh()->statut, $magasin->fresh()->motif_fermeture])
5. $this->assertSame($controles, $this->controlesDeLEtablissement($magasin))
6. $this->assertSame(['ferme'], $this->changementsDeStatut($magasin))
7. $this->assertSame([], $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinRouvert))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_temporairement_se_cede_sans_etre_rouvert_ni_recontrole_au_repertoire_sirene`

- **Ligne** : 740
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/FermerUnEtablissementTest` · `test_proprietaire_ferme_temporairement_ou_pour_cessation`
- **Données de départ** : aides : `ouvrirUneSociete()`, `proprietaireDe()`, `produitEnStock()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-05 18:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 11:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->vendre($magasin)` ; `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `app(TenantContext::class)` ; `->set($magasin)` ; `app(VerificateurIntegrite::class)` ; `$this->rouvrir($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Cession, true], [$cede->statut, $cede->motif_fermeture, $cede->aEteCede()])
3. $this->assertSame([self::aParis('2026-10-05 18:00:00')->getTimestamp(), MotifFermeture::Temporaire], [$periode->fin->getTimestamp(), $periode->motif_fin])
4. $this->assertSame([[$carnet->id, 10, '2.5000', 'magasin', $magasin->id, $proprietaire->id]], MouvementStock::query()->where('type', TypeMouvementStock::SortieCession->value)->get() ->map(fn (MouvementStock $sortie): array => [$sortie->produit_id, $sortie->quantite, $sortie->cout_unitaire_ht, $sortie->source_type, (int) $sortie->source_id, (int) $sortie->cree_par])->all(),)
5. $this->assertSame([['parametre' => 'motif_fermeture', 'magasin' => ['id' => $magasin->id, 'nom' => 'Ma Boutique'], 'ancienne_valeur' => 'temporaire', 'nouvelle_valeur' => 'cession'], $proprietaire->id], [$evenement['donnees']['details'], $evenement['operateur']['id']],)
6. $this->assertSame([['motif' => 'temporaire'], ['motif' => 'cession', 'produits_en_stock_negatif' => ['GOMME Gomme (-2)'], 'produits_sortis' => 1, 'valeur_stock_sorti_ht' => '25.00'], $proprietaire->id], [$entree->anciennes_valeurs, $entree->nouvelles_valeurs, (int) $entree->auteur_id],)
7. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinFerme))
8. Notification::assertSentTo($proprietaire, StockDuMagasinCede::class, fn (StockDuMagasinCede $avis): bool => $avis->valeurHt === '25.00' && $avis->produitsEnStockNegatif === ['GOMME Gomme (-2)'])
9. $this->assertSame(['2026-10-05'], ClotureCaisse::query()->pluck('date_cloture')->all())
10. $this->assertSame([], app(VerificateurIntegrite::class)->verifier($magasin)->anomalies())
11. $this->assertThrows(fn () => $this->rouvrir($magasin), LogicException::class, RouvrirMagasinAction::MESSAGE_CEDE)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seul_le_proprietaire_cede_un_magasin_ferme_en_retapant_son_nom`

- **Ligne** : 788
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : aides : `ouvrirUneSociete()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cessation)` ; `$this->fermer($magasin, MotifFermeture::Cession, $administrateur, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique')` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma boutique')` ; `$this->fermer($magasin, MotifFermeture::Cession, motDePasse: 'devine-au-hasard', confirmation: 'Ma Boutique')` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, $administrateur, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique'), AuthorizationException::class)
3. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma boutique'), LogicException::class, FermerMagasinAction::MESSAGE_CONFIRMATION)
4. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cession, motDePasse: 'devine-au-hasard', confirmation: 'Ma Boutique'), LogicException::class, MotDePasseRedemande::MESSAGE)
5. $this->assertSame(MotifFermeture::Cessation, $magasin->fresh()->motif_fermeture)
6. $this->assertSame(MotifFermeture::Cession, $magasin->fresh()->motif_fermeture)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cede_ne_se_ferme_ni_ne_se_cede_plus`

- **Ligne** : 808
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `produitEnStock()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Temporaire)` ; `$this->fermer($magasin, MotifFermeture::Cessation)` ; `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')` ; `$this->fermer($magasin, $motif, confirmation: 'Ma Boutique')` ; `app(TenantContext::class)` ; `->set($magasin)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $this->fermer($magasin, MotifFermeture::Cessation), LogicException::class, FermerMagasinAction::MESSAGE_DEJA_FERME)
3. $this->assertThrows(fn () => $this->fermer($magasin, $motif, confirmation: 'Ma Boutique'), LogicException::class, FermerMagasinAction::MESSAGE_DEJA_CEDE)
4. $this->assertSame(1, MouvementStock::query()->where('type', TypeMouvementStock::SortieCession->value)->count())
5. $this->assertCount(1, $this->entreesDAudit($magasin->societe, ActionAuditee::MagasinCede))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_ferme_avant_la_validation_se_cede_une_fois_la_societe_validee`

- **Ligne** : 831
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/CederUnEtablissementTest` · `test_seul_le_proprietaire_cede_une_societe_validee`
- **Données de départ** : aides : `inscrireUneSociete()`, `creerLeMagasinDuSiege()`, `produitEnStock()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerLeMagasinDuSiege($societe)` ; `app(TenantContext::class)` ; `->set($siege)` ; `$this->fermer($siege, MotifFermeture::Cessation, $proprietaire, self::MOT_DE_PASSE_CHOISI)` ; `$this->saisirLeCodeDuCourrier($societe)` ; `$this->fermer($siege, MotifFermeture::Cession, $proprietaire, self::MOT_DE_PASSE_CHOISI, 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
2. $this->assertTrue($societe->fresh()->estValidee())
3. $this->assertSame([MotifFermeture::Cession, 0], [$siege->fresh()->motif_fermeture, PeriodeActivite::query()->where('magasin_id', $siege->id)->count()])
4. $this->assertSame(0, $carnet->fresh()->stock_quantite)
5. $this->assertSame(['cessation', 'cession'], [$evenement['donnees']['details']['ancienne_valeur'], $evenement['donnees']['details']['nouvelle_valeur']])
6. $this->assertSame('10.00', $this->entreesDAudit($societe, ActionAuditee::MagasinCede)[0]->nouvelles_valeurs['valeur_stock_sorti_ht'])
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_magasin_cede_le_reste_meme_par_une_ecriture_directe`

- **Ligne** : 858
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Tenancy/RouvrirUnEtablissementTest` · `test_etablissement_cede_ne_se_rouvre_pas`
- **Données de départ** : aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->fermer($magasin, MotifFermeture::Cession, confirmation: 'Ma Boutique')`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $ouvert->fresh()->forceFill(['motif_fermeture' => MotifFermeture::Temporaire])->save(), LogicException::class, 'Un magasin ouvert n\'a pas de motif de fermeture : sa réouverture l\'efface.')
3. $this->assertThrows(fn () => $magasin->fresh()->forceFill(['statut' => StatutMagasin::Actif, 'motif_fermeture' => null])->save(), LogicException::class, 'Un magasin cédé ne se rouvre jamais et reste cédé.')
4. $this->assertThrows(fn () => $magasin->fresh()->forceFill(['motif_fermeture' => MotifFermeture::Temporaire])->save(), LogicException::class, 'Un magasin cédé ne se rouvre jamais et reste cédé.')
5. $this->assertSame([StatutMagasin::Ferme, MotifFermeture::Cession, null], [$magasin->fresh()->statut, $magasin->fresh()->motif_fermeture, $ouvert->fresh()->motif_fermeture])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
