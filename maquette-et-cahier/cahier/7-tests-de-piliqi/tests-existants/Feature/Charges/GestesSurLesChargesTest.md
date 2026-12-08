# `tests/Feature/Charges/GestesSurLesChargesTest.php`

- **Sort du fichier** : adapter
- **Module** : 10 (18)
- **Objet** : Charges et TVA de la société.
- **Tests** : 18 ; **assertions** (développées dans les aides) : 164 ; sorts : adapter 18

## `test_le_client_depose_une_charge_a_valider_ou_sa_seule_piece`

- **Ligne** : 70
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2026-05']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:electricite', null))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:gaz', null), avecLaPiece: false)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (13) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDeLaCharge::AValider, $chiffree->etat)
5. $this->assertSame([120000, 24000, 144000, 24000], [$chiffree->total_ht, $chiffree->total_tva, $chiffree->total_ttc, $chiffree->total_tva_deductible])
6. $this->assertSame(1, LigneDeCharge::query()->withoutGlobalScopes()->where('charge_id', $chiffree->getKey())->count())
7. $this->assertSame(1, PieceDeCharge::query()->withoutGlobalScopes()->where('charge_id', $chiffree->getKey())->count())
8. $this->assertSame(EtatDeLaCharge::PieceSansChiffres, $piece->etat)
9. $this->assertSame(0, LigneDeCharge::query()->withoutGlobalScopes()->where('charge_id', $piece->getKey())->count())
10. $this->assertSame(0, $piece->total_ttc)
11. $this->assertThrows(fn () => $this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:gaz', null), avecLaPiece: false), InvalidArgumentException::class, DeposerUneChargeAction::REFUS_SANS_RIEN)
12. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
13. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_sans_piece_ne_se_valide_pas`

- **Ligne** : 86
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, avecLaPiece: false)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:eau', null))` ; `->handle($this->collaborateur, $this->societe, $pieceSansChiffres->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDeLaCharge::AValider, $charge->etat)
5. $this->assertThrows(fn () => app(ValiderUneChargeAction::class)->handle($this->collaborateur, $this->societe, $charge->uuid), LogicException::class, ValiderUneChargeAction::REFUS_SANS_PIECE)
6. $this->assertSame(EtatDeLaCharge::AValider, $charge->fresh()?->etat)
7. $this->assertThrows(fn () => app(ValiderUneChargeAction::class)->handle($this->collaborateur, $this->societe, $pieceSansChiffres->uuid), LogicException::class, ValiderUneChargeAction::REFUS_ETAT)
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_renvoie_la_charge_et_le_client_la_corrige`

- **Ligne** : 98
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:publicite', null))` ; `app(RenvoyerUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, ' ')` ; `->handle($this->proprietaire, $this->societe, $charge->uuid, 'Illisible')` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, 'Pièce illisible')` ; `app(SaisirUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid, $this->saisie('piliqi:publicite', '180.00', champs: ['fournisseur' => 'Imprimerie', 'num…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (14) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(RenvoyerUneChargeAction::class)->handle($this->collaborateur, $this->societe, $charge->uuid, ' '), InvalidArgumentException::class, RenvoyerUneChargeAction::REFUS_SANS_MOT)
5. $this->assertThrows(fn () => app(RenvoyerUneChargeAction::class)->handle($this->proprietaire, $this->societe, $charge->uuid, 'Illisible'), AuthorizationException::class, RenvoyerUneChargeAction::REFUS_DROIT)
6. $this->assertSame(EtatDeLaCharge::Renvoyee, $renvoyee->etat)
7. $this->assertSame('Pièce illisible', $renvoyee->motif_renvoi)
8. $this->assertSame(EtatDeLaCharge::AValider, $corrigee->etat)
9. $this->assertNull($corrigee->motif_renvoi)
10. $this->assertSame('facture-lisible.pdf', PieceDeCharge::query()->withoutGlobalScopes()->where('charge_id', $charge->getKey())->value('nom'))
11. $this->assertCount(1, Storage::disk(PiecesDesCharges::DISQUE)->allFiles())
12. $this->assertCount(1, $this->entreesDAudit($this->societe, ActionAuditee::ChargeRenvoyee))
13. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
14. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_qui_ecrit_les_chiffres_d_une_piece_la_valide`

- **Ligne** : 117
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:honoraires', null))` ; `app(SaisirUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, $this->saisie('piliqi:honoraires', '450.00', champs: ['fournisseur' => 'Cabinet', 'nume…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDeLaCharge::Validee, $saisie->etat)
5. $this->assertSame(9000, $saisie->total_tva_deductible)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_validee_ne_se_saisit_plus_et_se_corrige_avec_un_motif`

- **Ligne** : 127
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid)` ; `app(SaisirUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00'))` ; `app(CorrigerUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00'), 'Erreur')` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00'), ' ')` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (15) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(SaisirUneChargeAction::class)->handle($this->proprietaire, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00')), LogicException::class, SaisirUneChargeAction::REFUS_VALIDEE)
5. $this->assertThrows(fn () => app(CorrigerUneChargeAction::class)->handle($this->proprietaire, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00'), 'Erreur'), AuthorizationException::class, CorrigerUneChargeAction::REFUS_DROIT)
6. $this->assertThrows(fn () => app(CorrigerUneChargeAction::class)->handle($this->collaborateur, $this->societe, $charge->uuid, $this->saisie(ht: '1000.00'), ' '), InvalidArgumentException::class, CorrigerUneChargeAction::REFUS_SANS_MOTIF)
7. $this->assertSame(EtatDeLaCharge::Validee, $corrigee->etat)
8. $this->assertSame(1, $corrigee->corrections)
9. $this->assertSame('2026-04', $corrigee->mois_tva)
10. $this->assertSame(20000, $corrigee->total_tva)
11. $this->assertSame([1], LigneDeCharge::query()->withoutGlobalScopes()->where('charge_id', $charge->getKey())->pluck('version')->all())
12. $this->assertSame('HT recopié de travers', $entree->nouvelles_valeurs['motif'] ?? null)
13. $this->assertSame(24000, $entree->anciennes_valeurs['total_tva'] ?? null)
14. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
15. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_seuls_qui_l_a_deposee_et_le_comptable_suppriment_une_charge_non_validee`

- **Ligne** : 148
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `administrateur()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($administrateur, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:gaz', champs: ['numero_piece' => 'G-1']))` ; `app(SupprimerUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $deLAdministrateur->uuid)` ; `->handle($administrateur, $this->societe, $deLAdministrateur->uuid)` ; `->handle($this->collaborateur, $this->societe, $duProprietaire->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A3 : le refus de page devient `page.introuvable` (404) ou `page.pas_ouverte` (403), jamais « Accès refusé » (`ecrans.md`).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(SupprimerUneChargeAction::class)->handle($this->proprietaire, $this->societe, $deLAdministrateur->uuid), AuthorizationException::class, SupprimerUneChargeAction::REFUS_DROIT)
5. $this->assertSame(0, Charge::query()->withoutGlobalScopes()->count())
6. $this->assertSame(0, PieceDeCharge::query()->withoutGlobalScopes()->count())
7. $this->assertSame([], Storage::disk(PiecesDesCharges::DISQUE)->allFiles())
8. $this->assertCount(2, $this->entreesDAudit($this->societe, ActionAuditee::ChargeSupprimee))
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_charge_validee_ne_s_efface_jamais`

- **Ligne** : 166
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid)` ; `app(SupprimerUneChargeAction::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(SupprimerUneChargeAction::class)->handle($this->collaborateur, $this->societe, $charge->uuid), LogicException::class, SupprimerUneChargeAction::REFUS_VALIDEE)
5. $this->assertNotNull($charge->fresh())
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_doublon_du_fournisseur_et_du_numero_est_refuse_et_un_doublon_probable_se_confirme`

- **Ligne** : 175
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2026-05']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['fournisseur' => 'sci DES halles', 'numero_piece' => 'q-2026-05']))` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:carburant', '60.00', champs: ['fournisseur' => 'Station', 'numero_piece' =>…` ; `$this->deposer($this->proprietaire, $this->societe, SaisieDeCharge::duFormulaire(['type' => 'piliqi:carburant', 'fournisseur' => 'Station', 'date_pie…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['fournisseur' => 'sci DES halles', 'numero_piece' => 'q-2026-05'])), InvalidArgumentException::class, ChargesDeLaSociete::REFUS_DOUBLON)
5. $this->assertThrows(fn () => $this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:carburant', '60.00', champs: ['fournisseur' => 'Station', 'numero_piece' => null])), ConfirmationRequiseException::class, 'est déjà saisie')
6. $this->assertSame(EtatDeLaCharge::AValider, $confirmee->etat)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_avertissement_dit_les_charges_du_meme_type_deja_saisies_ce_mois`

- **Ligne** : 188
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2026-05']))` ; `app(DroitsSurLesCharges::class)` ; `app(ChargesDeLaSociete::class)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertNotNull($acces)
5. $this->assertSame([['etat' => EtatDeLaCharge::AValider, 'fournisseur' => 'SCI des Halles', 'numero_piece' => 'Q-2026-05']], $dejaSaisies)
6. $this->assertSame([], app(ChargesDeLaSociete::class)->dejaSaisiesCeMois($acces, 'piliqi:loyer', '2026-06'))
7. $this->assertSame([], app(ChargesDeLaSociete::class)->dejaSaisiesCeMois($acces, 'piliqi:electricite', '2026-05'))
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_tva_qui_s_ecarte_de_plus_d_un_centime_se_confirme_et_se_marque`

- **Ligne** : 201
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, SaisieDeCharge::duFormulaire(['type' => 'piliqi:loyer', 'fournisseur' => 'SCI', 'numero_piece' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => $this->deposer($this->proprietaire, $this->societe, SaisieDeCharge::duFormulaire(['type' => 'piliqi:loyer', 'fournisseur' => 'SCI', 'numero_piece' => 'B', 'date_piece' => '2026-05-02', 'lignes' => [$ecart]])), ConfirmationRequiseException::class, 'la TVA saisie, 20,50 €, s\'écarte de 0,50 €')
5. $this->assertTrue($confirmee->tva_a_verifier)
6. $this->assertSame(2050, $confirmee->total_tva)
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_demande_repetee_rend_la_meme_charge_et_un_autre_contenu_sous_le_meme_jeton_est_refuse`

- **Ligne** : 214
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(DeposerUneChargeAction::class)` ; `->handle($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']), $this->piece(), $jeton)` ; `app(TenantContext::class)` ; `->handle($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']), $this->piece(), $jeton)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $une->uuid, $validation)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame($une->getKey(), $repetee->getKey())
5. $this->assertSame(1, Charge::query()->withoutGlobalScopes()->count())
6. $this->assertThrows(fn () => app(DeposerUneChargeAction::class)->handle($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-2']), $this->piece(), $jeton), LogicException::class, ActionsUniques::REFUS)
7. $this->assertSame($une->getKey(), app(ValiderUneChargeAction::class)->handle($this->collaborateur, $this->societe, $une->uuid, $validation)->getKey())
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_chaque_geste_s_inscrit_au_journal_d_audit_de_la_societe`

- **Ligne** : 230
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe)` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (10) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame('a_valider', $depot->nouvelles_valeurs['etat'] ?? null)
5. $this->assertSame(144000, $depot->nouvelles_valeurs['total_ttc'] ?? null)
6. $this->assertSame('cabinet', $validation->nouvelles_valeurs['validee_par'] ?? null)
7. $this->assertSame('quittance.pdf', $piece->nouvelles_valeurs['piece']['nom'] ?? null)
8. $this->assertSame('operations', $depot->categorie->value)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_ecrit_les_chiffres_d_une_charge_qui_a_deja_les_siens_et_la_valide`

- **Ligne** : 252
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:cadeaux', '50.00', champs: ['fournisseur' => 'Chocolatier', 'numero_piece' …` ; `$this->saisir($this->collaborateur, $this->societe, $cadeau, $this->saisie('piliqi:cadeaux', champs: ['fournisseur' => 'Chocolatier', 'numero_piece' …`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([EtatDeLaCharge::AValider, 0], [$cadeau->etat, $cadeau->total_tva_deductible])
5. $this->assertSame([EtatDeLaCharge::Validee, 1000, 1000], [$validee->etat, $validee->total_tva, $validee->total_tva_deductible])
6. $this->assertSame([[0, 1000]], LigneDeCharge::query()->withoutGlobalScopes()->where('charge_id', $cadeau->getKey())->get()->map(fn (LigneDeCharge $ligne): array => [$ligne->version, $ligne->tva_deductible])->all())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_ecrit_les_chiffres_d_une_charge_renvoyee_qui_a_ses_lignes_et_la_valide`

- **Ligne** : 263
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']))` ; `app(RenvoyerUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, 'Mauvais montant')` ; `$this->saisir($this->collaborateur, $this->societe, $charge, $this->saisie(ht: '1100.00', champs: ['numero_piece' => 'Q-1']))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame([EtatDeLaCharge::Validee, null, 22000], [$validee->etat, $validee->motif_renvoi, $validee->total_tva])
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_le_comptable_ecrit_les_chiffres_d_une_piece_sans_chiffres_en_remplacant_sa_piece`

- **Ligne** : 278
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->deposer($this->proprietaire, $this->societe, $this->saisie('piliqi:eau', null))` ; `$this->saisir($this->collaborateur, $this->societe, $charge, $this->saisie('piliqi:eau', '40.00', taux: 550, champs: ['fournisseur' => 'Eaux du Nord'…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (8) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame(EtatDeLaCharge::Validee, $validee->etat)
5. $this->assertSame(['facture-eau.pdf'], PieceDeCharge::query()->withoutGlobalScopes()->where('charge_id', $charge->getKey())->pluck('nom')->all())
6. $this->assertCount(1, Storage::disk(PiecesDesCharges::DISQUE)->allFiles())
7. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
8. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_l_expert_comptable_declare_ecrit_les_chiffres_d_une_charge_qui_a_les_siens_et_la_valide`

- **Ligne** : 289
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($proprietaire, $autre->societe, $this->saisie(champs: ['numero_piece' => 'Q-1']))` ; `$this->saisir($expert, $autre->societe, $charge, $this->saisie(ht: '1000.00', champs: ['numero_piece' => 'Q-1', 'lignes' => [['taux' => 2000, 'ht' =>…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
5. $this->assertSame([EtatDeLaCharge::Validee, ValideePar::ExpertComptable, 15000], [$validee->etat, $validee->validee_par, $validee->total_tva_deductible])
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_saisie_et_une_correction_qui_changent_le_magasin_l_inscrivent_au_journal`

- **Ligne** : 307
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()`, `ouvrirUnAutreMagasin()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TenantContext::class)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie(champs: ['numero_piece' => 'Q-1', 'magasin' => (string) $this->magasin->uuid]))` ; `$this->saisir($this->proprietaire, $this->societe, $charge, $this->saisie(champs: ['numero_piece' => 'Q-1', 'magasin' => (string) $paris->uuid]))` ; `app(ValiderUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid)` ; `app(CorrigerUneChargeAction::class)` ; `->handle($this->collaborateur, $this->societe, $charge->uuid, $this->saisie(champs: ['numero_piece' => 'Q-1', 'magasin' => (string) $this->magasin->u…`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (9) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertSame($paris->getKey(), $saisie->magasin_id)
5. $this->assertSame([$this->magasin->code, 'PARIS'], [$saisie->anciennes_valeurs['magasin']['code_magasin'] ?? null, $saisie->nouvelles_valeurs['magasin']['code_magasin'] ?? null])
6. $this->assertSame($this->magasin->getKey(), $correction->magasin_id)
7. $this->assertSame(['PARIS', $this->magasin->code], [$correction->anciennes_valeurs['magasin']['code_magasin'] ?? null, $correction->nouvelles_valeurs['magasin']['code_magasin'] ?? null])
8. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
9. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_type_de_la_societe_forge_est_refuse_sans_interroger_la_base`

- **Ligne** : 326
- **Sort** : adapter
- **Module** : 10
- **Clé** : à reprendre par le module 10
- **Données de départ** : préparation : setUp ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `collaborateurDuCabinetLie()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `app(TypesDeCharge::class)` ; `$this->deposer($this->proprietaire, $this->societe, $this->saisie('societe:abc'))`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A4 : « collaborateur » devient « membre du cabinet » (`cabinets.md`, « Équipe du cabinet »).
- **Assertions** (7) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ setUp() → TestCase::ouvrirUneSociete()
2. $this->assertInstanceOf(FauxAnnuaireDeLOrdre::class, $annuaire) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet()
3. $this->assertMatchesRegularExpression('/\b[0-9A-Z]{4}-[0-9A-Z]{4}-[0-9A-Z]{4}\b/', $texte) ⟵ setUp() → TestCase::collaborateurDuCabinetLie() → TestCase::ouvrirUnCabinet() → TestCase::saisirLeCodeDuCourrier() → TestCase::codeDuCourrier()
4. $this->assertThrows(fn () => app(TypesDeCharge::class)->resoudre($this->societe, 'societe:pas-un-uuid'), InvalidArgumentException::class, TypesDeCharge::REFUS_TYPE)
5. $this->assertThrows(fn () => $this->deposer($this->proprietaire, $this->societe, $this->saisie('societe:abc')), InvalidArgumentException::class, TypesDeCharge::REFUS_TYPE)
6. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
7. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
