# `tests/Feature/Contacts/ConsultationViesTest.php`

- **Sort du fichier** : garder
- **Module** : 4 (4)
- **Objet** : Clients et fournisseurs de la société, VIES.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 19 ; sorts : garder 4

## `test_une_consultation_ne_se_modifie_ni_ne_se_supprime_par_le_modele`

- **Ligne** : 48
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertThrows(fn () => $consultation->forceFill(['valide' => false])->save(), DonneeFiscaleInalterableException::class, 'Une vérification VIES est une preuve : elle ne se modifie ni ne se supprime. Modification refusée : valide.',)
2. $this->assertThrows(fn () => $consultation->delete(), DonneeFiscaleInalterableException::class, 'Une vérification VIES est une preuve : elle ne se modifie ni ne se supprime. Suppression refusée.',)
3. $this->assertTrue($consultation->fresh()->valide)
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_base_refuse_de_modifier_ou_de_supprimer_une_consultation`

- **Ligne** : 66
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::table('consultations_vies')`.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('consultations_vies')->where('id', $id)->update(['valide' => false])), QueryException::class, 'consultations_vies : table en ajout seul, modification refusée')
2. $this->assertThrows($this->dansUnPointDeSauvegarde(fn () => DB::table('consultations_vies')->where('id', $id)->delete()), QueryException::class, 'consultations_vies : table en ajout seul, suppression refusée')
3. $this->assertSame(1, DB::table('consultations_vies')->where('id', $id)->where('valide', true)->count())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_une_consultation_compte_pour_son_jour_a_paris`

- **Ligne** : 82
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (5) :

~~~~~
1. $this->assertSame([$veilleAuSoir->id], ConsultationVies::query()->duJour(Calendrier::deParis(), '2026-10-09')->pluck('id')->all())
2. $this->assertSame([$lendemainANuit->id, $inconnuLeLendemain->id], ConsultationVies::query()->duJour(Calendrier::deParis(), '2026-10-10')->orderBy('id')->pluck('id')->all())
3. $this->assertSame([$lendemainANuit->id, $inconnuLeLendemain->id], ConsultationVies::query()->duJour(Calendrier::deParis(), Calendrier::deParis()->jourDe(self::aParis('2026-10-10 12:00')))->orderBy('id')->pluck('id')->all())
4. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
5. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_la_reference_cite_le_numero_de_consultation_quand_vies_en_a_donne_un`

- **Ligne** : 94
- **Sort** : garder
- **Module** : 4
- **Clé** : à reprendre par le module 4
- **Données de départ** : aides : `clientAllemand()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $this->assertSame('consultation WAPIAAAAW1234567 du 09/10/2026 à 14:32', $this->consultation($client, self::aParis('2026-10-09 14:32:10'))->fresh()->reference())
2. $this->assertSame('consultation du 09/10/2026 à 14:32', $this->consultation($client, self::aParis('2026-10-09 14:32:10'), identifiant: null)->fresh()->reference())
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
