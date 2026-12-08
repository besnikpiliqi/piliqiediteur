# `tests/Unit/CauseDEchecDEnvoiTest.php`

- **Sort du fichier** : adapter
- **Module** : 1 (4)
- **Objet** : Cause en clair d'un échec d'envoi d'un e-mail.
- **Tests** : 4 ; **assertions** (développées dans les aides) : 14 ; sorts : adapter 4

## `test_chaque_erreur_du_transport_se_classe_par_sa_cause`

- **Ligne** : 31
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_nouvel_essai_aux_trois_delais_puis_cause_en_clair`
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertSame($attendue, $cause)
2. $this->assertStringNotContainsString('smtp-user', $cause->messagePourLeMagasin('renvoyez-le'))
~~~~~

## `test_une_connexion_qui_ne_s_etablit_pas_donne_les_remedes_du_port_ferme_et_du_port_filtre`

- **Ligne** : 44
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_plafonds_par_membre_et_par_etablissement`
- **Entrée à créer** : `tests/Unit/CauseDEchecDEnvoiTest` · `test_une_connexion_qui_ne_s_etablit_pas_donne_les_remedes_du_port_ferme_et_du_port_filtre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (3) :

~~~~~
1. $this->assertStringContainsString('vérifiez MAIL_HOST et MAIL_PORT', $remede)
2. $this->assertStringContainsString('MAIL_PORT=587', $remede)
3. $this->assertStringContainsString('Test-NetConnection sandbox.smtp.mailtrap.io -Port 2525', $remede)
~~~~~

## `test_un_envoi_d_une_seule_tentative_ne_parle_pas_de_chaque_tentative`

- **Ligne** : 57
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_nouvel_essai_aux_trois_delais_puis_cause_en_clair`
- **Entrée à créer** : `tests/Unit/CauseDEchecDEnvoiTest` · `test_un_envoi_d_une_seule_tentative_ne_parle_pas_de_chaque_tentative` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (2) :

~~~~~
1. $this->assertSame('L\'e-mail n\'est pas parti : le serveur d\'envoi ne répond pas, à chaque tentative. Plus tard, renvoyez-le ; si cela se répète, prévenez l\'éditeur.', CauseDEchecDEnvoi::ServeurMuet->messagePourLeMagasin('renvoyez-le'))
2. $this->assertSame('L\'e-mail n\'est pas parti : le serveur d\'envoi ne répond pas. Plus tard, renvoyez-le ; si cela se répète, prévenez l\'éditeur.', CauseDEchecDEnvoi::ServeurMuet->messagePourLeMagasin('renvoyez-le', apresChaqueTentative: false))
~~~~~

## `test_seule_une_adresse_refusee_fait_verifier_l_adresse`

- **Ligne** : 101
- **Sort** : adapter
- **Module** : 1
- **Clé** : `tests/Feature/Emails/EnvoiDesEmailsTest` · `test_domaines_reserves_refuses_en_production`
- **Entrée à créer** : `tests/Unit/CauseDEchecDEnvoiTest` · `test_seule_une_adresse_refusee_fait_verifier_l_adresse` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A10 : le texte vérifié devient le message du catalogue de la maquette, celui de l'entrée du cahier (`messages-fr.json`).
- **Assertions** (7) :

~~~~~
1. $this->assertStringContainsString('vérifiez l\'adresse du destinataire', $message)
2. $this->assertFalse($cause->tientALaPlateforme())
3. $this->assertFalse($cause->vautUneNouvelleTentative())
4. $this->assertStringNotContainsString('vérifiez l\'adresse', $message, $cause->name)
5. $this->assertMatchesRegularExpression('/renvoyez-le|prévenez l\'éditeur/', $message, $cause->name)
6. $this->assertTrue($cause->tientALaPlateforme(), $cause->name)
7. $this->assertTrue($cause->vautUneNouvelleTentative(), $cause->name)
~~~~~
