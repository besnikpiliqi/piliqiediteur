# `tests/Feature/Authorization/DevisPolicyTest.php`

- **Sort du fichier** : adapter
- **Module** : 7 (11)
- **Objet** : Autorisations des devis.
- **Tests** : 11 ; **assertions** (développées dans les aides) : 54 ; sorts : adapter 7, garder 4

## `test_envoyer_un_devis_selon_le_role`

- **Ligne** : 49
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($peutEnvoyer, $membre->can('envoyer', $devis))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_refuser_un_devis_selon_le_role`

- **Ligne** : 63
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, $peutRefuser], [$membre->can('view', $devis), $membre->can('refuser', $devis)])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_convertir_un_devis_exige_de_creer_les_factures`

- **Ligne** : 77
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `membre()`, `creerUnDevis()`, `proprietaireDe()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, false, false], [$vendeur->can('convertir', $devis), $this->proprietaireDe($magasin)->can('convertir', $devis), $observateur->can('convertir', $devis),])
3. $this->assertTrue($this->proprietaireDe($magasin)->can('view', $devis))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_supprimer_un_brouillon_jamais_envoye_selon_le_role`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; aides : `ouvrirUneSociete()`, `membre()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A5 : le type d'activité devient le type de la société et les activités cochées par établissement (`societe-et-etablissements.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame($peutSupprimer, $membre->can('deleteAny', Devis::class))
3. $this->assertSame($peutSupprimer, $membre->can('delete', $devis))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_numerote_ne_se_supprime_plus`

- **Ligne** : 140
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : préparation : DataProvider ; fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $this->creerUnDevis(['date_validite' => '2026-10-08']))` ; `$this->creerUnDevis(['date_validite' => '2026-10-08'])` ; `app(ModifierDevisAction::class)` ; `->handle(self::auteur(), $envoye, $envoye->client, [['produit_id' => $envoye->lignes->sole()->produit_id, 'quantite' => 2]])` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), $envoye)` ; `app(RefuserDevisAction::class)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([$statut, 'DEV-MABOUT-2026-000001'], [$devis->statut, $devis->numero])
3. $this->assertFalse($proprietaire->can('delete', $devis))
4. $this->assertThrows(fn () => $devis->delete(), LogicException::class, 'Ce devis ne peut pas être supprimé : seul un brouillon jamais envoyé se supprime, un devis numéroté reste.')
5. $this->assertNotSoftDeleted($devis)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_numerote_apres_son_chargement_ne_se_supprime_pas`

- **Ligne** : 167
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $chargeBrouillon)`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertThrows(fn () => $chargeBrouillon->delete(), LogicException::class, 'Ce devis ne peut pas être supprimé : seul un brouillon jamais envoyé se supprime, un devis numéroté reste.')
3. $this->assertNotSoftDeleted($chargeBrouillon)
4. $this->assertSame('DEV-MABOUT-2026-000001', $chargeBrouillon->fresh()->numero)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_accepter_un_devis_n_est_plus_permis_une_fois_sa_validite_depassee`

- **Ligne** : 185
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : `$this->travelTo(self::aParis('2026-10-05 10:00:00'))` ; `$this->travelTo(self::aParis('2026-10-08 23:59:00'))` ; `$this->travelTo(self::aParis('2026-10-09 00:01:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $this->creerUnDevis(['date_validite' => '2026-10-08']))` ; `$this->creerUnDevis(['date_validite' => '2026-10-08'])`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame([true, false], [$leDernierJour, $leLendemain])
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_devis_converti_en_facture_ne_se_supprime_plus`

- **Ligne** : 204
- **Sort** : garder
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()` ; `app(AccepterDevisAction::class)` ; `->handle(self::auteur(), app(EmettreDevisAction::class)->handle(self::auteur(), $devis))` ; `app(EmettreDevisAction::class)` ; `->handle(self::auteur(), $devis)` ; `app(CreerFactureDepuisDevisAction::class)` ; `->handle(self::auteur(), $devis->fresh())`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire->can('delete', $devis->fresh()))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_personne_ne_restaure_ni_n_efface_definitivement_un_devis`

- **Ligne** : 221
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : `$this->actingAs($proprietaire)`.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse(DevisResource::canRestore($devis))
3. $this->assertFalse(DevisResource::canForceDelete($devis))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_personne_ne_supprime_le_devis_d_un_autre_magasin`

- **Ligne** : 233
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaireB->can('delete', $devisDeA))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_personne_n_envoie_le_devis_d_un_autre_magasin`

- **Ligne** : 243
- **Sort** : adapter
- **Module** : 7
- **Clé** : à reprendre par le module 7
- **Données de départ** : fabriques : `User` ; aides : `ouvrirUneSociete()`, `creerUnDevis()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->creerUnDevis()`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (5) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
3. $this->assertFalse($proprietaireB->can('envoyer', $devisDeA))
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
