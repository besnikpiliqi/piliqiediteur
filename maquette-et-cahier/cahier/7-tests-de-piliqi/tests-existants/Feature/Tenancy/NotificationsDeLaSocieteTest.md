# `tests/Feature/Tenancy/NotificationsDeLaSocieteTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Sociétés, établissements, panneaux et isolation.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 6 ; sorts : adapter 1

## `test_toute_notification_porte_sa_societe`

- **Ligne** : 55
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Notifications/NotificationsTest` · `test_destinataires_des_notifications_de_la_societe`
- **Données de départ** : fabriques : `EnvoiDocument (for)`, `Facture`, `Devis`, `Produit` ; aides : `ouvrirUneSociete()`, `proprietaireDe()`, `administrateur()`, `responsable()` ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : `(new ReponseDuDevis)` ; `app(TenantContext::class)` ; `(new TelechargementDeDocuments)`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (6) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertEqualsCanonicalizing(array_keys($notifications), $this->notificationsEnBase())
3. $this->assertSame((int) $societe->id, (int) $donnee['societe_id'], $classe)
4. $this->assertSame((int) $magasin->id, (int) $proprietaire->notifications()->where('type', $classe)->sole()->data['magasin_id'], $classe)
5. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
6. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
