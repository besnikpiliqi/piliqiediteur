# `tests/Feature/CaisseSecurisee/EmpreinteDeLaCaisseEtDesPdfTest.php`

- **Sort du fichier** : adapter
- **Module** : 6 (1)
- **Objet** : Caisse sécurisée : registre, signature, JET, intégrité.
- **Tests** : 1 ; **assertions** (développées dans les aides) : 10 ; sorts : adapter 1

## `test_la_caisse_et_les_pdf_rendent_au_caractere_pres_leur_empreinte_d_avant_l_analyse_statique`

- **Ligne** : 110
- **Sort** : adapter
- **Module** : 6
- **Clé** : à reprendre par le module 6
- **Données de départ** : fabriques : `Client (professionnel)`, `Service (auPrixDe)`, `Fournisseur` ; aides : `magasin()`, `proprietaireDe()`, `creerLeClientComptoir()`, `creer()`, `produit()` ; horloge : `$this->travelTo(self::aParis('2026-10-09 08:30:00'))` ; `$this->travelTo(self::aParis('2026-10-09 09:30:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:15:00'))` ; `$this->travelTo(self::aParis('2026-10-09 10:45:00'))` ; comptes : ceux des aides, ou aucun.
- **Geste** : `$this->signerAvecLaCleFixe()` ; `$this->nommer('users', 'vendeur', $vendeur->getKey())` ; `$this->nommer('users', 'proprietaire', $this->proprietaireDe($magasin)->getKey())` ; `$this->creerLeClientComptoir()` ; `$this->creer('clients', 'atelier', Client::factory()->professionnel()->create([ 'nom' => 'Atelier Dupont SARL', 'adresse' => '8 rue des Tanneurs', 'c…` ; `$this->creer('produits', 'cafe', $this->produit('CAF-250', 'Café moulu 250 g', '12.00', '20'))` ; `$this->creer('produits', 'the', $this->produit('THE-100', 'Thé vert 100 g', '6.50', '5.5'))` ; `$this->creer('produits', 'coffret', $this->produit('COF-DEG', 'Coffret dégustation', '45.00', '20'))` ….
- **Ce qui change** :
  - A1 : « magasin » devient « établissement » (`CLAUDE.md`, « Vocabulaire »).
- **Assertions** (10) :

~~~~~
1. $this->assertNotFalse($cle) ⟵ EmpreinteDeLaCaisseEtDesPdfTest::signerAvecLaCleFixe()
2. $this->assertTrue(openssl_pkey_export($cle, $clePrivee)) ⟵ EmpreinteDeLaCaisseEtDesPdfTest::signerAvecLaCleFixe()
3. $this->assertIsArray($details) ⟵ EmpreinteDeLaCaisseEtDesPdfTest::signerAvecLaCleFixe()
4. $this->assertCount(2, $recus)
5. $this->assertSame([$virement->getKey()], $recuDuVirement->paiements()->pluck('id')->all())
6. $this->assertSame([$contrePassation->getKey()], $recuDeLaContrePassation->paiements()->pluck('id')->all())
7. $this->assertSame($signaturesDesPrecedents, $precedentes)
8. $this->assertSame($this->empreinte(array_keys($obtenu), $signatures), $obtenu)
9. throw new AssertionFailedError('Le test laisse un état que la base refuserait à la validation de sa transaction : '.($refus->errorInfo[2] ?? $refus->getMessage())) ⟵ tearDown() → TestCase::faireJouerLesGardesDifferees()
10. throw new AssertionFailedError($refus) ⟵ tearDown() → TestCase::refuserLesEcrituresSansBaseDeTest()
~~~~~
