# `tests/Feature/TableauDeBord/EcartDesPrixDAchatVolumeDeLaPageTest.php`

- **Sort du fichier** : adapter
- **Module** : 11 (1)
- **Objet** : Tableau de bord et graphiques.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 17 ; sorts : adapter 1

## `test_la_page_de_12_000_achats_lit_les_lignes_une_seule_fois_ecrit_les_deux_affichages_et_reste_bornee`

- **Ligne** : 68
- **Sort** : adapter
- **Module** : 11
- **Clé** : à reprendre par le module 11
- **Données de départ** : aides : `ouvrirUneSociete()`, `semer()`, `proprietaireDe()` ; horloge : `$this->travelTo(self::aParis('2026-11-13 10:00:00'))` ; comptes : ceux des aides, ou aucun ; constantes lues : `PRODUITS`, `TAILLE_MAXIMALE_DU_HTML`.
- **Geste** : `app(PreferencesDesGraphiques::class)` ; `Livewire::test(GrilleDesGraphiques::class, ['ecran' => 'societe'])`.
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
  - A2 : l'écran se code comme celui de la maquette, la règle protégée reste (`ecrans.md`).
- **Assertions** (17) :

~~~~~
1. $this->assertFalse($proprietaire !== null && (array_key_exists('siren', $options) || array_key_exists('type', $options)), 'Le SIREN et le type d\'activité d\'une société existante ne changent jamais.') ⟵ TestCase::ouvrirUneSociete()
2. $this->assertSame(12000, DB::table('lignes_achat')->where('magasin_id', $magasin->getKey())->count())
3. $this->assertSame(self::PRODUITS, DB::table('produits')->where('magasin_id', $magasin->getKey())->count())
4. $this->assertSame(1, $lectures, 'La lecture des lignes d\'achat est une seule requête.')
5. $this->assertStringContainsString('Écart total du mois : nov. 2026', $page)
6. $this->assertStringContainsString('Comment nov. 2026 est calculé, achat par achat', $page)
7. $this->assertStringContainsString('Comment mars 2026 est calculé, achat par achat', $page, 'Le calcul de chaque mois est écrit : choisir un mois n\'appelle pas le serveur.')
8. $this->assertStringContainsString('Comment les 12 mois (déc. 2025 à nov. 2026) sont calculés, achat par achat', $page, 'Le calcul des douze mois est écrit : le menu « Afficher : » n\'appelle pas le serveur.')
9. $this->assertSame(13, substr_count($page, 'Comment '))
10. $this->assertSame(1, substr_count($page, 'data-ecart="graphique"'), 'Le dessin, le même d\'un mois à l\'autre, est écrit une fois.')
11. $this->assertSame(0, substr_count($page, '<tr><td'), 'Les lignes du calcul ne sont pas écrites en HTML.')
12. $this->assertIsInt($debutDuJson, 'La page porte les lignes du calcul en JSON.')
13. $this->assertSame(count($calculs['classes']) - 1, substr_count($json, LectureDeLaPage::PREFIXE_DES_CLASSES), 'Le préfixe des classes n\'est écrit que dans la table des classes, une fois par classe, jamais dans une ligne ni une cellule : répété, il en faisait près de la moitié.')
14. $this->assertGreaterThan(12000, $lignes, 'Les lignes de chaque mois et des douze mois, une par achat affiché, sont dans le JSON.')
15. $this->assertLessThanOrEqual(self::TAILLE_MAXIMALE_DU_HTML, strlen($page))
16. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
17. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
