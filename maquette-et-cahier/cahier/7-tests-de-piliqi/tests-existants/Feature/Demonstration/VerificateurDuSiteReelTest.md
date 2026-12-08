# `tests/Feature/Demonstration/VerificateurDuSiteReelTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Site de démonstration (copies, bases modèles, lien, messages signés) : supprimé par le premier lot.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 10 ; sorts : retirer 2

## `test_le_registre_du_site_reel_ne_porte_jamais_le_marqueur_de_la_demonstration`

- **Ligne** : 24
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['export' => 'essai']))` ; `app(RegistreFiscal::class)` ; `app(VerificateurIntegrite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['260', '110'], $enregistrements->pluck('type')->all(), 'Aucun JET 100 au site réel.')
3. $this->assertSame([false, false], $enregistrements->map(fn (EnregistrementFiscal $enregistrement): bool => array_key_exists('demonstration', json_decode($enregistrement->contenu, true)))->all())
4. $this->assertTrue(app(VerificateurIntegrite::class)->verifier($magasin)->estConforme())
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~

## `test_un_enregistrement_d_une_copie_dans_une_base_reelle_est_signale`

- **Ligne** : 37
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : aides : `ouvrirUneSociete()` ; horloge : `$this->travelTo(self::aParis('2026-11-16 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `DB::transaction(fn (): EnregistrementFiscal => app(RegistreFiscal::class)->journaliser(CodeEvenement::ExportDeDonnees, ['export' => 'essai']))` ; `app(RegistreFiscal::class)` ; `app(VerificateurIntegrite::class)`.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (4) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(['Enregistrement n° 1 du journal des événements : il vient d\'une copie du site de démonstration (en-tête marqué « demonstration ») et n\'a pas sa place dans une base du site réel.', 'Enregistrement n° 2 du journal des événements : il vient d\'une copie du site de démonstration (JET 100 du mode d\'entraînement) et n\'a pas sa place dans une base du site réel.', 'Enregistrement n° 3 du journal des événements : il vient d\'une copie du site de démonstration (en-tête marqué « demonstration ») et n\'a pas sa place dans une base du site réel.',], array_map(fn (AnomalieFiscale $anomalie): string => $anomalie->message, $anomalies))
3. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
4. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
