# `tests/Unit/IdentifiantSqlTest.php`

- **Sort du fichier** : retirer
- **Module** : 19 (2)
- **Objet** : Noms des bases et des rôles PostgreSQL des copies du site de démonstration : supprimés avec le site.
- **Tests** : 2 ; **assertions** (développées dans les aides) : 4 ; sorts : retirer 2

## `test_un_nom_de_base_ou_de_role_s_ecrit_entre_guillemets_tel_quel`

- **Ligne** : 19
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->assertSame('"demo_copie_01m7m78dy5a23r47q6qqn9jyz7"', IdentifiantSql::de('demo_copie_01m7m78dy5a23r47q6qqn9jyz7'))
2. $this->assertSame('"demo_admin"', IdentifiantSql::de('demo_admin'))
~~~~~

## `test_un_nom_qui_porte_un_autre_caractere_est_refuse_sans_etre_echappe`

- **Ligne** : 41
- **Sort** : retirer
- **Module** : 19
- **Clé** : —
- **Données de départ** : préparation : DataProvider ; horloge : celle des aides et de la classe de base ; comptes : ceux des aides, ou aucun.
- **Geste** : aucun appel d'action dans le corps : le test lit l'état préparé (ou ses aides le font) et le compare.
- **Raison du retrait** : le site de démonstration n'existe plus : « le premier lot du code supprime ce site : son code, ses commandes et ses tâches, son réglage `PILIQI_SITE`, ses tables, ses tests et ses lignes de la matrice des décisions » (`demonstration.md`).
- **Ce que les assertions deviennent** : rien dans PILIQI : la démonstration publique est la maquette, une page à part sans serveur, que ses propres tests vérifient (`maquette/run-all.sh`).
- **Assertions** (2) :

~~~~~
1. $this->expectException(InvalidArgumentException::class)
2. $this->expectExceptionMessage(sprintf(IdentifiantSql::REFUS, $nom))
~~~~~
