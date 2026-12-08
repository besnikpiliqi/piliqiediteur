# `tests/Feature/Contacts/EnregistrerUneFicheSansRienChangerTest.php`

- **Sort du fichier** : adapter
- **Module** : 4 (6)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 6 ; **assertions** (développées dans les aides) : 49 ; sorts : adapter 6

## `test_un_fournisseur_enregistre_sans_rien_changer_depuis_un_autre_magasin_garde_l_auteur_le_magasin_et_la_date_de_sa_derniere_ecriture`

- **Ligne** : 134
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `fournisseurCreePar()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, $saisie)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
3. $this->assertFalse($enregistree->isDirty())
4. $this->assertSame([$this->lucie->id, 'Lucie Garnier', $this->lyon1->id], [$enregistree->modifie_par, $enregistree->modifie_par_nom, $enregistree->modifie_dans_magasin_id])
5. $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id))
6. $this->assertSame([], self::modificationsAuJournal($fiche))
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_correction_qu_une_autre_personne_a_deja_faite_n_ecrit_rien`

- **Ligne** : 160
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `fournisseurCreePar()`, `fournisseurModifiePar()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer($this->hugo, $this->lyon2, $fiche, $lueParHugo, [...$lueParHugo, 'telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
3. $this->assertSame(['0400000000', $this->lucie->id, $this->lyon1->id], [$enregistree->telephone, $enregistree->modifie_par, $enregistree->modifie_dans_magasin_id])
4. $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id))
5. $this->assertSame([[$this->lucie->id, $this->lyon1->id]], self::modificationsAuJournal($fiche))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_fournisseur_ecrit_en_dernier_dans_l_espace_de_la_societe_y_reste_apres_un_enregistrement_sans_changement_dans_un_magasin`

- **Ligne** : 184
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(GererLesFournisseursDeLaSocieteAction::class)` ; `app(TenantContext::class)` ; `$this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, self::saisieSansChangement($lue))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->instantaneDesTables('fournisseurs', 'journal_audit'))
3. $this->assertSame([$proprietaire->id, null], [$enregistree->modifie_par, $enregistree->modifie_dans_magasin_id])
4. $this->assertNull(DB::table('fournisseurs')->where('id', $fiche->id)->value('modifie_dans_magasin_id'))
5. $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('fournisseurs', $fiche->id))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_vraie_correction_ecrit_son_auteur_son_magasin_sa_date_et_son_entree_au_journal`

- **Ligne** : 207
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()`, `fournisseurCreePar()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->enregistrer($this->hugo, $this->lyon2, $fiche, $lue, [...self::saisieSansChangement($lue), 'telephone' => '0400000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame(['0400000000', $this->hugo->id, 'Hugo Martin', $this->lyon2->id], [$enregistree->telephone, $enregistree->modifie_par, $enregistree->modifie_par_nom, $enregistree->modifie_dans_magasin_id])
3. $this->assertNotNull($ligne)
4. $this->assertSame([$this->lucie->id, 'Lucie Garnier', $this->lyon1->id, self::aParis('2026-10-09 10:00:00')->toDateTimeString(), $this->hugo->id, $this->lyon2->id, self::aParis('2026-10-09 10:10:00')->toDateTimeString()], [(int) $ligne->cree_par, $ligne->cree_par_nom, (int) $ligne->cree_dans_magasin_id, $ligne->created_at, (int) $ligne->modifie_par, (int) $ligne->modifie_dans_magasin_id, $ligne->updated_at],)
5. $this->assertSame([[$this->hugo->id, $this->lyon2->id]], self::modificationsAuJournal($fiche))
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_client_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas`

- **Ligne** : 231
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Client` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->enregistrer($responsable, $this->lyon1, $client, $lueParPaul, $lueParPaul)` ; `$this->enregistrer($this->lucie, $this->lyon1, $client, $lueParLucie, ['telephone' => '0400000000'])` ; `$this->enregistrer($responsable, $this->lyon1, $client, $lueParPaul, [...$lueParPaul, 'telephone' => '0400000000'])` ; `$this->enregistrer($responsable, $this->lyon1, $client, $this->lueDans($this->lyon1, $client), ['telephone' => '0500000000'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->instantaneDesTables('clients', 'journal_audit'))
3. $this->assertSame(self::aParis('2026-10-09 10:00:00')->toDateTimeString(), self::modifieeLe('clients', $client->id))
4. $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('clients', $client->id))
5. $this->assertSame($avant, $this->instantaneDesTables('clients', 'journal_audit'))
6. $this->assertSame('0400000000', $enregistre->telephone)
7. $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('clients', $client->id))
8. $this->assertSame(['0500000000', self::aParis('2026-10-09 10:20:00')->toDateTimeString()], [DB::table('clients')->where('id', $client->id)->value('telephone'), self::modifieeLe('clients', $client->id)])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_produit_enregistre_sans_rien_changer_ou_avec_une_correction_deja_faite_ne_s_ecrit_pas`

- **Ligne** : 267
- **Sort** : adapter
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : préparation : setUp ; fabriques : `Produit` ; aides : `ouvrirUneSociete()`, `ouvrirUnAutreMagasin()`, `membre()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:05:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:10:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->enregistrer($responsable, $this->lyon1, $produit, $lueParPaul, $lueParPaul)` ; `$this->enregistrer($this->lucie, $this->lyon1, $produit, $this->lueDans($this->lyon1, $produit), ['taux_tva' => '5.5'])` ; `$this->enregistrer($responsable, $this->lyon1, $produit, $lueParPaul, [...$lueParPaul, 'taux_tva' => '5.5'])` ; `$this->enregistrer($responsable, $this->lyon1, $produit, $this->lueDans($this->lyon1, $produit), ['nom' => 'Coque bleue'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertSame($avant, $this->instantaneDesTables(...$tables))
3. $this->assertSame($creeLe, self::modifieeLe('produits', $produit->id))
4. $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('produits', $produit->id))
5. $this->assertSame($avant, $this->instantaneDesTables(...$tables))
6. $this->assertSame('5.50', $enregistre->taux_tva)
7. $this->assertSame(self::aParis('2026-10-09 10:10:00')->toDateTimeString(), self::modifieeLe('produits', $produit->id))
8. $this->assertSame(['Coque bleue', self::aParis('2026-10-09 10:20:00')->toDateTimeString()], [DB::table('produits')->where('id', $produit->id)->value('nom'), self::modifieeLe('produits', $produit->id)])
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
