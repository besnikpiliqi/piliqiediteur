# `tests/Feature/Facturation/MentionsFiscalesTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (4)
- **Objet** : Ventes, factures, avoirs, paiements, caisse et clôtures.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 16 ; sorts : adapter 4

## `test_chaque_variante_de_la_note_de_calcul_explique_son_calcul_et_le_pu_ht_du_document_qui_le_montre`

- **Ligne** : 48
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CALCUL_VENTE`, `PU_HT_D_UN_ARTICLE`, `CALCUL_RETOUR`, `PU_HT_EXACT`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre($particulier, [])` ; `$this->emettre($professionnel, [])` ; `$this->emettre($particulier, [ 'nature_operation' => NatureOperation::ExportHorsUe, 'livraison_adresse' => '1 Main Street', 'livraison_code_postal' =…` ; `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertSame([self::CALCUL_VENTE.' '.self::PU_HT_D_UN_ARTICLE, self::CALCUL_RETOUR.' '.self::PU_HT_D_UN_ARTICLE, self::CALCUL_VENTE.' '.self::PU_HT_D_UN_ARTICLE, self::CALCUL_RETOUR.' '.self::PU_HT_D_UN_ARTICLE, 'Vente sans TVA française : chaque produit, et chaque service à son prix de référence, se vend à son prix catalogue TTC moins la TVA française de son taux (pour chaque ligne, cette TVA est le TTC × taux ÷ (1 + taux), arrondie une fois au centime ; un centime peut être ajusté sur une ligne pour que, pour chaque taux, elle soit celle du TTC total du taux, calculée de même) ; un autre service, à son prix sans TVA. '.self::PU_HT_D_UN_ARTICLE, 'Vente sans TVA française : chaque retour rend, pour tous les articles d\'une ligne rendus jusqu\'ici, le calcul de la vente sur cette quantité, sans dépasser le HT de la ligne, déduction faite des avoirs déjà émis sur la même ligne ; le dernier retour solde la ligne au centime. '.self::PU_HT_D_UN_ARTICLE,], $notes)
2. $this->assertSame(self::CALCUL_VENTE.' '.self::PU_HT_D_UN_ARTICLE.' '.self::PU_HT_EXACT, app(MentionsFiscales::class)->calcul($facture, surLePdf: true))
3. $this->assertSame(self::CALCUL_VENTE, app(MentionsFiscales::class)->calcul($ticket, surLePdf: true))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vente_en_franchise_en_base_n_a_pas_de_note_de_calcul`

- **Ligne** : 78
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin (avecLaSociete)`, `Client` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->avecLaSociete(['regime_tva' => RegimeTva::FranchiseEnBase])->create())` ; `$this->emettre($client, [])` ; `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (3) :

~~~~~
1. $this->assertSame([null, null], $notes)
2. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
3. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_note_d_un_document_qui_montre_le_pu_ht_est_la_meme_quel_que_soit_le_nombre_d_articles`

- **Ligne** : 96
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)`, `Produit` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `CALCUL_VENTE`, `PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `app(EmettreFactureAction::class)` ; `->handle(self::auteur(), app(CreerFactureAction::class)->handle(self::auteur(), $professionnel, [ ['produit_id' => Produit::factory()->create(['prix_…` ; `app(CreerFactureAction::class)` ; `->handle(self::auteur(), $professionnel, [ ['produit_id' => Produit::factory()->create(['prix_vente_ttc' => '7.00', 'taux_tva' => 20, 'suivi_stock' =…` ; `$this->emettre($professionnel, [])` ; `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['0.833333', '83333.33'], [$grande->lignes->last()->prix_unitaire_ht, $grande->lignes->last()->montant_ht])
2. $this->assertSame([self::CALCUL_VENTE.' '.self::PU_HT_D_UN_ARTICLE, self::CALCUL_VENTE.' '.self::PU_HT_D_UN_ARTICLE,], array_map(app(MentionsFiscales::class)->calcul(...), [$grande, $ordinaire]))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_avoir_d_une_ligne_rendue_en_trois_fois_garde_la_note_du_pu_ht_d_un_article`

- **Ligne** : 123
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Magasin`, `Client (professionnel)` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun ; constantes lues : `PU_HT_D_UN_ARTICLE`.
- **Geste** : `app(TenantContext::class)` ; `->set(Magasin::factory()->create())` ; `$this->emettre($professionnel, [])` ; `app(MentionsFiscales::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (4) :

~~~~~
1. $this->assertSame(['5.83', '5.83', '5.84'], array_map(fn (Avoir $avoir): string => $avoir->lignes->sole()->montant_ht, $avoirs))
2. $this->assertStringEndsWith(self::PU_HT_D_UN_ARTICLE, (string) app(MentionsFiscales::class)->calcul($avoir))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
