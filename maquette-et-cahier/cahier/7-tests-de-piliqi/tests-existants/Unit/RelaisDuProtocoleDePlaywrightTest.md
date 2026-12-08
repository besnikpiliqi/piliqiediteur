# `tests/Unit/RelaisDuProtocoleDePlaywrightTest.php`

- **Sort du fichier** : garder
- **Module** : tests généraux (7)
- **Objet** : Relais du protocole de Playwright des tests en navigateur.
- **Tests** : 7 ; **assertions** (développées dans les aides) : 11 ; sorts : garder 7

## `test_le_delai_des_parametres_est_recopie_dans_les_metadonnees_sans_rien_changer_d_autre`

- **Ligne** : 41
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_le_delai_des_parametres_est_recopie_dans_les_metadonnees_sans_rien_changer_d_autre` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame('{"id":"a1","guid":"frame@1","method":"click","params":{"timeout":15000,"selector":"#ok","strict":true,"position":{"x":1.5,"y":2},"arg":{}},"metadata":{"timeout":15000}}', RelaisDuProtocoleDePlaywright::adapter($appel),)
~~~~~

## `test_un_delai_en_nombre_a_virgule_se_recopie_dans_des_metadonnees_deja_remplies`

- **Ligne** : 51
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_delai_en_nombre_a_virgule_se_recopie_dans_des_metadonnees_deja_remplies` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame('{"id":"a2","guid":"page@1","method":"goto","params":{"timeout":2500.5,"url":"http:\/\/127.0.0.1\/"},"metadata":{"title":"Aller","timeout":2500.5}}', RelaisDuProtocoleDePlaywright::adapter($appel),)
~~~~~

## `test_un_delai_deja_dans_les_metadonnees_n_est_pas_remplace`

- **Ligne** : 61
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_delai_deja_dans_les_metadonnees_n_est_pas_remplace` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($appel, RelaisDuProtocoleDePlaywright::adapter($appel))
~~~~~

## `test_un_message_qui_n_a_rien_a_adapter_reste_tel_quel`

- **Ligne** : 88
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_message_qui_n_a_rien_a_adapter_reste_tel_quel` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp, DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame($message, RelaisDuProtocoleDePlaywright::adapter($message))
~~~~~

## `test_les_fichiers_d_un_champ_de_fichier_partent_par_leur_nom_et_leur_contenu`

- **Ligne** : 93
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_les_fichiers_d_un_champ_de_fichier_partent_par_leur_nom_et_leur_contenu` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (1) :

~~~~~
1. $this->assertSame(['id' => 'c1', 'guid' => 'frame@1', 'method' => 'setInputFiles', 'params' => ['timeout' => 15000, 'selector' => 'input[type=file]', 'strict' => true, 'payloads' => [['name' => 'facture 1.pdf', 'buffer' => base64_encode("%PDF-1.4\n\x00\xFF binaire")], ['name' => 'pièce.txt', 'buffer' => base64_encode('contenu accentué')],],], 'metadata' => ['timeout' => 15000],], $adapte)
~~~~~

## `test_un_fichier_qui_n_existe_pas_est_refuse_en_le_nommant`

- **Ligne** : 125
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_un_fichier_qui_n_existe_pas_est_refuse_en_le_nommant` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (2) :

~~~~~
1. $this->expectException(RuntimeException::class)
2. $this->expectExceptionMessage($this->dossier.'/absent.pdf n\'existe pas ou ne se lit pas')
~~~~~

## `test_le_relais_envoie_l_appel_adapte_et_laisse_passer_le_reste`

- **Ligne** : 133
- **Sort** : garder
- **Module** : tests généraux
- **Clé** : `tests/Browser/Socle/HarnaisDuNavigateurTest` · `test_le_compteur_de_requetes_compte_juste`
- **Entrée à créer** : `tests/Unit/RelaisDuProtocoleDePlaywrightTest` · `test_le_relais_envoie_l_appel_adapte_et_laisse_passer_le_reste` ; l'entrée citée en clé est la plus proche, elle ne porte pas ce test (compte rendu de l'état des lieux).
- **Données de départ** : préparation : setUp ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Ce qui change** : rien ; le nouveau PILIQI garde ce comportement et ces assertions telles quelles.
- **Assertions** (4) :

~~~~~
1. $connexion->expects($this->once())
2. $connexion->expects($this->once())
3. $connexion->expects($this->once())
4. $this->assertTrue($relais->isClosed())
~~~~~
