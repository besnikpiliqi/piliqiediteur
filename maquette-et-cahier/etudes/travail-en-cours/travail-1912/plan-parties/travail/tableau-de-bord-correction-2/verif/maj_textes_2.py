# Deuxième lot de remplacements exacts : volumes, entrées non essayées, F10b dans N7.5, propriétaires alignés sur etablissement/factures.
import sys
B = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/'
R = {
'tableau-de-bord.donnees-2.md': [
 ("tables proposées de point ouvert 14 en squelette, avec leur sécurité au niveau des lignes : 20 000 contrats de location, 72 000 préparations de modèles répétés, 20 000 contrats de dépôt, 48 000 désignations d'attestations dans l'établissement lu ;",
  "tables proposées du point ouvert 14 en squelette, avec leur sécurité au niveau des lignes : dans l'établissement lu, 20 000 contrats de location, 72 000 préparations de modèles répétés, 20 000 contrats de dépôt et 8 désignations d'attestations (48 016 dans la base) ;"),
 ("| onglet « Reçues » de « Factures d'achat » (factures-d-achat, facture électronique reçue) | celui de sa partie, à demander avec L40 |",
  "| onglet « Reçues » de « Factures d'achat » (factures-d-achat, facture électronique reçue) : `transmissions_pdp` de direction reçue (societe/facture-electronique, `cahier/2`), statut « à traiter » que fixe sa partie | celui de sa partie, à demander avec L40 : partiel des reçues à traiter, non essayé |"),
 ("| Rétractation : avoir à émettre, remboursement | devis, avoirs | à demander avec les entrées des devis |",
  "| Rétractation : avoir à émettre, remboursement | `devis` « Rétracté » et sa facture (`factures.devis_id`), date de réception proposée (`devis.retractation_recue_le`, point ouvert 14) ; l'avoir et son remboursement (avoirs) | à demander avec les entrées des devis, non essayé |"),
 ("`bordereaux_detaxe_a_viser_idx` (F10) ; filtres dans le navigateur |",
  "`bordereaux_detaxe_a_viser_idx`, visa et annulation cherchés pour chaque bordereau (F10b) ; filtres dans le navigateur |"),
 ("attestation : unicité des désignations, puis l'attestation par sa clé (T2) ;",
  "attestation : désignations de l'établissement, puis l'attestation par sa clé (T2) ;"),
 ("attestations-d-assurance : `attestations_assurance_etablissements`, `attestations_assurance` ;",
  "attestations-d-assurance : `attestations_assurance_etablissements`, `attestations_assurance` (societe/identite, qui les dépose) ;"),
 ("Plus demandé : `transmissions_pdp_a_suivre_idx ON",
  "Non essayés : factures reçues à traiter (index de sa partie, L40) ; rétractation (index à demander avec L25) ; `reversements_taxe_sejour`, non lue (la période garde le reversement noté) ; `oppositions_retenue`, non lue (le geste tient `totaux_a_encaisser`) ; `rachats.nature`, non lue ici (le contrat de dépôt vise l'inscription). Ces entrées ne se codent qu'avec leur index essayé dans le lot de leur partie.\n\nPlus demandé : `transmissions_pdp_a_suivre_idx ON"),
],
'tableau-de-bord.donnees.md': [
 ("`comptes_paiement_en_ligne` n'est pas lu dans le panneau :",
  "Sources du point ouvert 14, sans table dans `cahier/2` ni le découpage (`periodes_taxe_sejour`, `attestations_assurance_etablissements` et `attestations_assurance`, `depots_garantie` et `contrats_location`, `preparations_modele_repete`, `contrats_depot`) : tables, index et essais T1 à T5 dans `tableau-de-bord.donnees-2.md`, « Entrées » et « Index à demander et essai ».\n\n`comptes_paiement_en_ligne` n'est pas lu dans le panneau :"),
],
'tableau-de-bord.md': [
 ("Chaque lecture de la partie, et ces tables avec leurs contraintes, sont essayées sur PostgreSQL 18 :",
  "Les lectures de la partie, et ces tables avec leurs contraintes, sont essayées sur PostgreSQL 18, hors celles dites « non essayées » :"),
 ("10. Trou : index à demander, chacun essayé sur PostgreSQL 18 avec son résultat",
  "10. Trou : index à demander, chacun essayé sur PostgreSQL 18 avec son résultat, hors ceux dits « non essayés »,"),
 ("attestations d'assurance (attestations-d-assurance),",
  "attestations d'assurance (societe/identite),"),
],
}
erreurs = 0
textes = {}
for f, rs in R.items():
    t = open(B + f).read()
    for a, b in rs:
        n = t.count(a)
        if n != 1:
            print('COMPTE', n, f, a[:90]); erreurs += 1
        else:
            t = t.replace(a, b)
    textes[f] = t
if '--ecrire' in sys.argv and not erreurs:
    for f, t in textes.items():
        open(B + f, 'w').write(t)
    print('écrit')
print('erreurs', erreurs)
