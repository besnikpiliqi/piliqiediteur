"""Deuxième passe sur sortie/etablissement/factures.md : taille du principal assemblé sous 36 000 caractères.
Étape 7 de l'émission : les colonnes des tables de totaux restent dans leurs fiches (factures.donnees-2.md) ; la ligne
« Tables de totaux » se fond dans l'étape 7 ; la liste des onze tables de factures.donnees-2.md s'y lit."""
S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/factures.md'
t = open(S, encoding='utf-8').read()


def r(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90])
    t = t.replace(a, b)


r("7. Tables de totaux de la partie, par `AjouterAuxTotauxDesVentes` (contrat `TableDeTotaux` de L91, inscrite au `RegistreDesTotaux`), `INSERT … ON CONFLICT … DO UPDATE`, jour du calendrier de l'établissement : `totaux_ventes_jour` (établissement, jour, vendeur ; HT et TTC, nombre de factures, particuliers ou professionnels, articles ou services, coût de sortie, sans débours, taxe de séjour ni dépôts), `totaux_ventes_taux_jour` (territoire, taux, nature, dont `oss` et `marge`), `totaux_produits_jour`, `totaux_clients_jour` (`vitesse-et-tables-de-totaux.md`:22–27).",
  "7. `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour` (colonnes : leurs fiches, `factures.donnees-2.md`), par `AjouterAuxTotauxDesVentes` (`TableDeTotaux::ajouter` de L91, inscrite au `RegistreDesTotaux`), `INSERT … ON CONFLICT … DO UPDATE`, au jour du calendrier de l'établissement (`vitesse-et-tables-de-totaux.md`:22–27) ; un avoir et un paiement l'appellent aussi ; jamais recalculées, contrôlées chaque nuit (`app:verifier-totaux`, L91).")
r("\n\n- Tables de totaux : écrites seulement dans la transaction du geste, par `AjouterAuxTotauxDesVentes` (un avoir et un paiement l'appellent), jamais recalculées ; contrôle de chaque nuit (`app:verifier-totaux`, L91) : `factures.donnees-2.md`.\n", "\n")
r("Les 13 tables de la partie, une fiche chacune : `factures.donnees.md` (`sequences_documents`, `factures`) et `factures.donnees-2.md` (`lignes_facture`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `tickets_bordereau_detaxe`, `annulations_bordereau_detaxe`, `visas_detaxe`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour`).",
  "Les 13 tables de la partie, une fiche chacune : `factures.donnees.md` (`sequences_documents`, `factures`) et `factures.donnees-2.md` (les onze autres : lignes, preuves, détaxe, totaux).")
open(S, 'w', encoding='utf-8').write(t)
print(len(t))
