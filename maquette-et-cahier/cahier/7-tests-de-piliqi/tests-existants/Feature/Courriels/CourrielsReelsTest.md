# `tests/Feature/Courriels/CourrielsReelsTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (1)
- **Objet** : Envoi des e-mails.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 27 ; sorts : adapter 1

## `test_chaque_e_mail_de_piliqi_arrive_dans_la_boite_de_test`

- **Ligne** : 174
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_e_mail_demande_ne_part_que_si_le_droit_reste`
- **Données de départ** : préparation : setUp ; horloge : `$this->travelTo(self::aParis('2026-11-12 10:00:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->envoyerLesEMails()` ; `$this->envoyerLesNotifications()` ; `$this->envoyerLesDocuments()`.
- **Ce qui change** :
  - A9 : la part du site de démonstration sort de l'assertion (`demonstration.md`).
- **Assertions** (27) :

~~~~~
1. $this->markTestSkipped('Groupe courriels-reels : MAILTRAP_API_TOKEN et MAILTRAP_INBOX_ID manquent.') ⟵ setUp()
2. $this->markTestSkipped('Groupe courriels-reels : MAILTRAP_API_TOKEN manque.') ⟵ setUp()
3. $this->markTestSkipped('Groupe courriels-reels : MAILTRAP_INBOX_ID manque.') ⟵ setUp()
4. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesEMails() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
5. $this->assertTrue($this->partir($envoi), 'La boîte de test limite encore les envois dix secondes plus tard.') ⟵ CourrielsReelsTest::envoyerLesEMails() → CourrielsReelsTest::envoyer()
6. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesEMails() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
7. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CourrielsReelsTest::envoyerLesNotifications() → TestCase::ouvrirUneSociete()
8. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesNotifications() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
9. $this->assertTrue($this->partir($envoi), 'La boîte de test limite encore les envois dix secondes plus tard.') ⟵ CourrielsReelsTest::envoyerLesNotifications() → CourrielsReelsTest::envoyer()
10. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesNotifications() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
11. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ CourrielsReelsTest::envoyerLesDocuments() → TestCase::ouvrirUneSociete()
12. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
13. $this->assertTrue($this->partir($envoi), 'La boîte de test limite encore les envois dix secondes plus tard.') ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer()
14. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
15. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
16. $this->assertTrue($this->partir($envoi), 'La boîte de test limite encore les envois dix secondes plus tard.') ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer()
17. $this->assertSame(StatutEnvoi::Envoye, $resultat->statut, "Un document n'est pas parti : {$resultat->erreur}") ⟵ CourrielsReelsTest::envoyerLesDocuments() → CourrielsReelsTest::envoyer() → CourrielsReelsTest::partir()
18. $this->assertSame(count($documents) + 1, EnvoiDocument::query()->where('statut', StatutEnvoi::Envoye)->count(), 'Un document n\'est pas parti.') ⟵ CourrielsReelsTest::envoyerLesDocuments()
19. $this->assertCount($attendus, $this->envoyes, 'PILIQI n\'a pas remis au transport chaque e-mail attendu.')
20. $this->assertCount($attendus, $recus, 'Des e-mails attendus ne sont pas arrivés dans la boîte de test.')
21. $this->assertNotNull($recu, "« {$objet} » n'est pas arrivé dans la boîte de test.") ⟵ CourrielsReelsTest::assertArriveTelQuIlEstParti()
22. $this->assertSame([$expediteur->getAddress(), $expediteur->getName()], [$recu['from_email'], $recu['from_name']], "Expéditeur de « {$objet} »") ⟵ CourrielsReelsTest::assertArriveTelQuIlEstParti()
23. $this->assertSame(array_map(fn (Address $adresse): string => $adresse->getAddress(), $envoye->getTo()), [$recu['to_email']], "Destinataire de « {$objet} »") ⟵ CourrielsReelsTest::assertArriveTelQuIlEstParti()
24. $this->assertSame($attendues, $arrivees, "Pièces jointes de « {$objet} »") ⟵ CourrielsReelsTest::assertArriveTelQuIlEstParti()
25. $this->assertArriveTelQuIlEstParti($envoye, $recus)
26. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
27. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
