"""Restructure les annexes de etablissement/factures (tour 1 de corrections).

Lit les copies d'origine de avant/, écrit les nouvelles annexes dans nouveau/.
Chaque remplacement doit trouver son texte exactement une fois.
"""
import re

W = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/factures-correction-2'


def lire(nom):
    t = open(f'{W}/avant/{nom}', encoding='utf-8').read()
    return re.sub(r'\A---\n.*?\n---\n\n', '', t, flags=re.S)


class Texte:
    def __init__(self, t):
        self.t = t

    def r(self, a, b):
        n = self.t.count(a)
        assert n == 1, f'{n} fois : {a[:90]!r}'
        self.t = self.t.replace(a, b)

    def couper(self, debut, fin=None):
        """Retire et rend le texte de `debut` (inclus) à `fin` (exclu, ou la fin)."""
        assert self.t.count(debut) == 1, debut
        i = self.t.index(debut)
        j = self.t.index(fin, i) if fin else len(self.t)
        bloc = self.t[i:j]
        self.t = self.t[:i] + self.t[j:]
        return bloc


def ecrire(nom, t):
    t = re.sub(r'\n{3,}', '\n\n', t).rstrip('\n') + '\n'
    open(f'{W}/nouveau/{nom}', 'w', encoding='utf-8').write(t)
    print(f'{nom} : {len(t)} caractères')


ECART = 'image à refaire accepter (protocole, point 8).'

# ---------------------------------------------------------------- écrans
ec = Texte(lire('factures.ecrans.md'))
ec.r("Annexe de `factures.md` (section 3). Elle décrit les 47 écrans de la partie,",
     "Annexe de `factures.md` (section 3). Avec `factures.ecrans-2.md`, elle décrit les 47 écrans de la partie,")
ec.r("qui les voit, leurs états et chacun de leurs boutons.",
     "qui les voit, leurs états et chacun de leurs boutons : ici les droits et les familles de boutons, dans `factures.ecrans-2.md` chaque écran, ses boutons, ses écarts de la maquette et les tests en navigateur.")
ec.r(" La cible « Aperçu de l'e-mail » de N7.5 est une erreur de la maquette : le code ouvre la fiche.",
     " La cible « Aperçu de l'e-mail » de N7.5 est un écart de la maquette (`factures.ecrans-2.md`, N7.5) : le code ouvre la fiche (`ecrans.md:35`).")
ec.r("Enregistre le brouillon, sans numéro (documents-de-vente.md:25, :121 ; `CreerFactureAction`) : ni total, ni compte des factures. L'émission se fait sur le brouillon (fichier principal, section 3 ; boutons non dessinés : section 9).",
     "Enregistre le brouillon, sans numéro, ni montant de ligne, ni total, ni compte des factures (documents-de-vente.md:25, :121 ; `CreerFactureAction`) : il n'est calculé qu'à son émission (fichier principal, section 3 ; « Émettre » non dessiné : écart à E4.10 de `factures.ecrans-2.md`).")
ec.r("et `lignes_facture` (produit_id ou service_id, nature, description, quantite, prix_unitaire_ht, prix_unitaire_ttc, taux_tva, remise_pourcentage, ordre)",
     "et `lignes_facture`, saisie seule (produit_id ou service_id, nature, quantite, prix_unitaire_ttc, taux_tva, remise_pourcentage, motif_exoneration, reference_piece_debours, ordre ; montant_ht, montant_tva, montant_ttc et chiffre_affaires_ht vides jusqu'à l'émission, `lignes_facture_montants_ensemble`)")
ec.r("« Modifier » (sans image : section 9, point 4), même formulaire. | vente | tables du modèle répété (sans nom : section 9)",
     "« Modifier » (sans image : écart à N6.14 de `factures.ecrans-2.md`), même formulaire. | vente | `modeles_repetes`, `lignes_modele_repete` (proposées : section 9, point 1)")
ec.r("et l'état de preuve (section 9)",
     "et `etats_preuve_facture` (proposée : section 9, point 2) ; pièce : `pieces_preuve_operation` (proposée : point 3)")
ec.r("`bordereaux_detaxe` (facture_id, numero, note_par, note_par_nom ; tickets couverts et TTC figé : section 9)",
     "`bordereaux_detaxe` (numero, total_ttc, premier_ticket_le, dernier_ticket_le, visa_au_plus_tard_le, note_par, note_par_nom) et `tickets_bordereau_detaxe` (bordereau_detaxe_id, facture_id), une ligne par ticket ; pièce : `pieces_bordereau_detaxe` (proposée : section 9, point 3)")
ec.r("Note la date du visa, une fois par bordereau, dans ses bornes ; la régularisation de TVA suit.",
     "Note la date du visa, une fois par bordereau, dans ses bornes ; la régularisation de TVA suit dans la même transaction (`regularisations_detaxe`, proposée : section 9, point 4).")
ec.r("`annulations_bordereau_detaxe` (bordereau_detaxe_id, date_annulation, numero_nouveau_bordereau, note_par, note_par_nom)",
     "`annulations_bordereau_detaxe` (bordereau_detaxe_id, date_annulation, numero_nouveau_bordereau, annulee_par, annulee_par_nom)")
ec.r("remboursement par l'action de etablissement/paiements (section 9)",
     "`remboursements_detaxe` (proposée à etablissement/paiements : section 9, point 5), par `RembourserLaDetaxe`")
ec.r("| comme E1 | `transmissions_pdp` (societe/facture-electronique) | section 9 | section 9 | 4 |",
     "| comme E1 (proposition de la section 9, point 10) | `transmissions_pdp` (societe/facture-electronique), par `Redeposer` | oui (proposition, point 10) | oui (proposition, point 10) | 4 |")
ecrans_ecrans = ec.couper('## Écrans\n')
ecrire('factures.ecrans.md', ec.t + '\nChaque écran, ses boutons et ses écarts de la maquette : `factures.ecrans-2.md`.\n')

e2 = Texte(ecrans_ecrans)


def ecart_apres_vu_par(code, texte):
    m = re.search(r'(### ' + re.escape(code) + r' [^\n]*\n\n- Vu par :[^\n]*\n)', e2.t)
    assert m, code
    e2.t = e2.t[:m.end()] + '- ' + texte + '\n' + e2.t[m.end():]


BROUILLON = ("Écart de la maquette : {quoi} ; le code suit `documents-de-vente.md:25` et `:121` (« Créer » enregistre un brouillon sans numéro, "
             "qui se modifie, se supprime et s'émet par « Émettre » ou « Émettre et encaisser », calculé une seule fois à son émission) ; " + ECART)
ecart_apres_vu_par('E4.10', BROUILLON.format(quoi="la note de ces pages fait de « Créer » l'émission de la facture, et aucune image ne montre « Émettre », « Émettre et encaisser », « Modifier » ni « Supprimer le brouillon » sur un brouillon"))
ecart_apres_vu_par('E8.3', BROUILLON.format(quoi="la note de ces pages fait de « Créer » l'émission de la facture, sans « Émettre » ni « Émettre et encaisser » sur le brouillon"))
ecart_apres_vu_par('E9.5', BROUILLON.format(quoi="« Créer » y est le seul geste qui mène à la facture, sans « Émettre » ni « Émettre et encaisser » sur le brouillon"))
ecart_apres_vu_par('N6.14', "Écart de la maquette : le modèle n'a ni « Modifier », ni le jour « dernier du mois », ni le choix de la période à échoir ou échue ; "
                   "le code suit `documents-de-vente.md:117` et `:118` ; " + ECART)
ecart_apres_vu_par('N26.5 (galerie E26.5)', "Écart de la maquette : au téléphone, la liste montre les onglets Tous, Actifs, Suspendus, Arrêtés que N6.13 n'a pas à 1280 pixels ; "
                   "le code suit `ecrans.md:36` (une liste de l'établissement s'affiche en cartes sur un téléphone) : un seul écran, avec ces onglets, dont N26.5 est la largeur de 390 ; " + ECART)
ecart_apres_vu_par('N6.13', "Écart de la maquette : la liste n'a pas les onglets Tous, Actifs, Suspendus, Arrêtés de N26.5 ; le code suit `ecrans.md:36` : la même liste à toute largeur, avec ces onglets ; " + ECART)
ecart_apres_vu_par('N7.5 (galerie F7.5)', "Écart de la maquette : « Voir <n°> » mène à l'aperçu d'un e-mail ; le code suit `ecrans.md:35` (tout numéro de document ouvre sa fiche) ; " + ECART)
ecart_apres_vu_par('E12.6', "Écart de la maquette : « Encaisser » de la facture mène à l'écran de l'occasion ; le code suit `paiements-et-avoirs.md:28` (« Encaisser » d'un document l'encaisse) et ouvre la fenêtre « Encaisser » de la fiche ; " + ECART)
PRO = ("Écart de la maquette : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — » ; "
       "le code suit `documents-de-vente.md:105` (une facture à un professionnel imprime toujours son échéance ; contrainte `factures_echeance_d_un_professionnel`) et montre la date enregistrée ; " + ECART)
for code in ('F7.7', 'N7.4', 'N7.7'):
    ecart_apres_vu_par(code, PRO)
e2.r("- La phrase « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. », sur cette page et presque chaque page de « Créer Facture » (E4.4, E4.10, E6.9, E8.3, E9.5…), ne se code sur aucune : tout acompte reçu avant la facture s'enregistre (`documents-de-vente.md:109`) ; l'image est à corriger.",
     "- Écart de la maquette : la phrase « Un acompte reçu avant la facture ne s’enregistre pas encore dans PILIQI. », sur cette page et presque chaque page de « Créer Facture » (E4.4, E4.10, E6.9, E8.3, E9.5…) ; "
     "le code suit `documents-de-vente.md:109` (tout acompte reçu avant la facture s'enregistre) et n'écrit cette phrase sur aucune page ; " + ECART)
assert e2.t.count('Écart de la maquette :') == 12, e2.t.count('Écart de la maquette :')

NAVIGATEUR = """## Tests en navigateur

Fichiers sous `tests/Browser`, un par écran de cette annexe ; chaque geste de chaque écran, à 1280 et à 390 pixels, clair et sombre (protocole, point 8) :

- Gestes d'affichage, sans aucune requête au serveur (vérifié par l'absence de requête réseau) : tuiles L1, onglets L2, tris L3, colonnes L4, pages L5, bulles « En savoir plus », lignes du formulaire C4 à C6 (ajout, suppression, déplacement), aperçu des totaux pendant la saisie, onglets des modèles répétés au téléphone (N26.5), impression du bon de livraison (N7.12, N7.13).
- Gestes qui écrivent : « Créer » et « Créer & Ajouter un autre » (le brouillon s'ouvre, sans numéro), « Émettre » et « Émettre et encaisser » du brouillon une fois leur image acceptée, chaque fenêtre (preuve, bordereau, visa, annulation, régularisation, transformation, redépôt, retransmission) validée puis fermée sans rien écrire ; chaque double clic n'écrit qu'une fois (jeton).
- Refus : chacun en alerte claire, en français, au bon endroit (adresse manquante, certification manquante, sans attestation, prix fixé sans l'autorisation, preuve datée de demain, preuve déjà notée, code de routage vide, quantité du bon de livraison au-delà du document).
- Droits : liste lue sans « Nouvelle facture » par l'observateur, en lecture seule et dans un établissement fermé (E6.2, N7.5) ; fiche d'un ticket sans « Avoir » (F6.10) ; vendeur limité à ses factures ; établissement d'un cabinet sans les écrans de `cabinets.md:100`.
- Liens : chaque numéro de document ouvre sa fiche (`ecrans.md:35`) ; fil d'Ariane « Factures » ; au téléphone, listes en cartes (`ecrans.md:36`).
- Écarts : les boutons d'un écart de la maquette ne se codent, et ne se testent, qu'une fois leur image acceptée ; jusque-là, le test vérifie la règle que le code suit (le numéro ouvre la fiche, l'échéance s'affiche, la phrase sur l'acompte n'est pas écrite).
"""
ecrire('factures.ecrans-2.md',
       "# Factures · etablissement · écrans (suite)\n\nSuite de `factures.ecrans.md`, dont les droits et les familles de boutons valent ici. "
       "Chaque écart de la maquette se lit à côté de son écran, sous la forme « Écart de la maquette : … » : le code suit la règle citée, et l'image est à refaire accepter avant que ses boutons se codent.\n\n"
       + e2.t + '\n' + NAVIGATEUR)

# ---------------------------------------------------------------- données (1)
d1 = Texte(lire('factures.donnees.md'))
lignes = d1.couper('### lignes_facture\n')
d1.r(d1.t[d1.t.index('Section 4 du plan de la partie.'):d1.t.index('\n\n## Tables de la partie')],
     "Section 4 du plan de la partie, en quatre fichiers : celui-ci (règles communes, `sequences_documents`, `factures`), "
     "`factures.donnees-2.md` (`lignes_facture`, preuves, détaxe, tables de totaux), `factures.donnees-3.md` (compte des factures, fonctions de lecture hors portée, "
     "tables d'autres parties, champs des écrans) et `factures.donnees-4.md` (essai du SQL, tests de la partie). Chaque fiche suit l'ordre de `tables-de-la-base.md`, « Le plan de chaque table ».")
ESSAI = ("## Essai du SQL\n\n"
     "Le SQL de ces fiches (tables, contraintes, déclencheurs, politiques, droits, index, fonctions et requêtes d'`app:verifier-isolation`) est essayé sur une grappe PostgreSQL 18 neuve, "
     "en mémoire (`/dev/shm`, port 55112), arrêtée et effacée après l'essai : script `plan-parties/travail/factures-correction-2/essai-factures.sql`, "
     "sortie `plan-parties/travail/factures-correction-2/essai-factures.sortie.txt`, lanceur `lancer.sh` (code de sortie 0). Les tables des autres parties y sont des squelettes "
     "(colonnes que lisent les clés et les gardes). Résultat : « Essais : tous passés » ; 81 refus attendus, chacun par la contrainte, le déclencheur ou la politique que nomme sa fiche ; "
     "95 vérifications réussies, dont les requêtes d'`app:verifier-isolation` (zéro ligne sur une base propre, chaque défaut glissé exprès trouvé) et 12 plans relevés sous la sécurité "
     "des lignes, chacun sur l'index nommé et sans tri en mémoire (`essai.plan`, qui refuse un nœud `Sort`, contre-essai compris) ; les plans des fonctions par `auto_explain`. "
     "Ce que l'essai a ajouté ou corrigé dans les fiches :\n\n"
     "- `lignes_facture` : montants vides dans un brouillon (`documents-de-vente.md:121`), `lignes_facture_montants_ensemble` refuse une ligne qui n'a qu'une partie de ses montants, "
     "et `factures_garde_emission` refuse l'émission d'un document dont une ligne n'est pas calculée ;\n"
     "- `factures` : les sept index des tris d'un vendeur (`tables-de-la-base.md:101`), lus sans tri, page suivante par curseur comprise ; `retenue_creditee` sous `factures_retenue_bornee` "
     "(section 9, point 12, option a) : avoir total d'une situation à retenue sans faux trop-perçu, retenue éteinte qui ne s'encaisse plus ;\n"
     "- fonctions hors portée : précédées, dans la transaction de la page, de `verrouiller_lien_du_cabinet` (`isolation-et-lectures.md:51`, `tables-de-la-base.md:167`) : lien fini et case retirée "
     "refusés avant toute lecture ; une fin de lien lancée par une seconde connexion (`dblink`) pendant la lecture attend le verrou partagé (délai dépassé, lien resté actif), passe après "
     "la lecture, et la lecture suivante est refusée (« lien fini »).\n")
d1.r("Le compte des factures est une table de societe/fonctions-et-options (section 9, point 1).",
     "Le compte des factures est `totaux_factures_jour`, table de societe/fonctions-et-options (`factures.donnees-3.md`).")
d1.r("passent par les fonctions de la base de `factures.donnees-2.md`, `SECURITY DEFINER`,",
     "passent par les fonctions de la base de `factures.donnees-3.md`, précédées de `verrouiller_lien_du_cabinet`, `SECURITY DEFINER`,")
d1.r("à aligner sur le fichier commun de la base (`factures.donnees-3.md`, point 8).",
     "à aligner sur le fichier commun de la base (section 9, point 16).")
d1.r("`RegistreDesTotaux` de cette partie ; ceux des autres parties) sont proposés, à fixer par la partie qui les code.",
     "`AjouterAuxTotauxDesVentes`, `LireLesTotauxDesVentes` de cette partie ; ceux des autres parties) sont proposés : ils sont dans `factures.md`, « Noms partagés », et demandés au registre par `factures.noms.tsv`.")
d1.r("- Conservation : dix ans sans purge ;",
     "- Écarts avec cahier/2, sans changer aucune décision : `societe_id` ajouté partout ; `varchar` devenu `text` avec contrôle ; `uuidv7()` ; horodatages non nuls ; `CASCADE` devenu `RESTRICT` ; "
     "unicité de la facture rectifiée limitée à l'établissement ; `facture_remplacee_id`, `lettre_mission_id` et `retenue_creditee` ajoutées ; `sequences_documents` en (série, année) au lieu de "
     "`period_key`/`type_document`, sans `prefixe` ; « En retard » calculé, jamais enregistré ; `restant_du`, `total_paye`, `total_credite`, `etat_transmission` enregistrés pour les tris et les filtres ; "
     "`nature_document` ; émetteur figé en colonnes typées ; pas de devise (l'euro partout) ; « magasin » renommé « établissement » ; montants d'une ligne vides dans un brouillon.\n"
     "- Conservation : dix ans sans purge ;")
d1.r("| total_ht, total_tva, total_ttc_marge, total_ttc | bigint | 0 | `factures_montants_positifs`, `factures_total_ttc_calcule` | somme des lignes enregistrées | calculé |",
     "| total_ht, total_tva, total_ttc_marge, total_ttc | bigint | 0 | `factures_montants_positifs`, `factures_total_ttc_calcule` | somme des lignes, écrite à l'émission (0 dans un brouillon) | calculé |")
d1.r("| retenue_payee | bigint | 0 | `factures_retenue_payee_bornee` (0 ≤ payée ≤ `retenue_garantie`) |",
     "| retenue_payee | bigint | 0 | `factures_retenue_bornee` (payée et créditée positives, payée + créditée ≤ `retenue_garantie`, essayé) |")
d1.r("écrite par `ReporterReglement` | action seule |\n",
     "écrite par `ReporterReglement` | action seule |\n"
     "| retenue_creditee | bigint | 0 | `factures_retenue_bornee` | part de la retenue éteinte par un avoir, hors `total_credite` (section 9, point 12, option a, essayée : avoir total de la situation, restant dû 0, retenue éteinte qui ne s'encaisse plus) ; écrite par `ReporterReglement` | action seule |\n")
d1.r("`restant_du`, `retenue_payee`, `cloture_caisse_id`,", "`restant_du`, `retenue_payee`, `retenue_creditee`, `cloture_caisse_id`,")
d1.r("  - `factures_garde_emission` (BEFORE INSERT OR UPDATE OF numero) : refuse un auteur",
     "  - `factures_garde_emission` (BEFORE INSERT OR UPDATE OF numero) : refuse un document dont une ligne n'est pas calculée (`montant_ttc` vide : « une ligne non calculée ne s'émet pas », essayé), un auteur")
d1.r("  - tris des colonnes `factures_tri_ttc_idx`",
     "  - tris d'un vendeur sans `facture.view_toutes` (`tables-de-la-base.md:101`) : `factures_vendeur_tri_numero_idx`, `factures_vendeur_tri_client_idx (client_nom_recherche)`, "
     "`factures_vendeur_tri_statut_idx`, `factures_vendeur_tri_ttc_idx (total_ttc)`, `factures_vendeur_tri_restant_du_idx`, `factures_vendeur_tri_echeance_idx (date_echeance)`, "
     "`factures_vendeur_tri_transmission_idx (etat_transmission)`, chacun `(etablissement_id, cree_par, X, id)`, parcourus dans les deux sens ; plans relevés sur 400 brouillons d'un vendeur : chaque tri et la page suivante par curseur lus sur leur index, sans tri ;\n"
     "  - tris des colonnes `factures_tri_ttc_idx`")
d1.r("- Modèle : `Facture`, `BelongsToEtablissement`. `$fillable` :", "- Modèle : `Facture`, `BelongsToEtablissement`, `$fillable` :")
d1.r("- Clés : PK `id` ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `(etablissement_id, numero)`,",
     "- Colonnes proposées pour les factures de situation (section 9, point 6) : `chantier_id`, `numero_situation`.\n- Clés : PK `id` ; uniques `(etablissement_id, id)`, `(etablissement_id, uuid)`, `(etablissement_id, numero)`,")
d1.r("(`factures.donnees-3.md`, point ouvert 14)", "(section 9, point 18)")
ecrire('factures.donnees.md', d1.t)

# ---------------------------------------------------------------- données (2)
lg = Texte(lignes)
lg.r("- Rôle : les lignes d'un document, chacune calculée une seule fois à l'enregistrement (`prix-et-tva.md`, `tva-sur-la-marge.md`) ; figées à l'émission du document.",
     "- Rôle : les lignes d'un document, chacune calculée une seule fois, à l'émission de son document (`documents-de-vente.md:121`, `prix-et-tva.md`, `tva-sur-la-marge.md`), et figée alors ; dans un brouillon, elle ne garde que la saisie.")
lg.r("| montant_ttc, montant_tva, montant_ht | bigint | non nul | `lignes_facture_ttc_de_la_ligne` (= ht + tva + hors marge) | montants enregistrés | calculé |",
     "| montant_ttc, montant_tva, montant_ht | bigint | vides dans un brouillon | `lignes_facture_ttc_de_la_ligne` (= ht + tva + hors marge), `lignes_facture_montants_ensemble` (ces trois montants et `chiffre_affaires_ht` tous vides ou tous remplis, essayé) | montants écrits par `CalculerVente` à l'émission | calculé |")
lg.r("| chiffre_affaires_ht | bigint | non nul |", "| chiffre_affaires_ht | bigint | vide dans un brouillon |")
lg.r("| prix_achat_objet, base_marge, part_hors_marge | bigint | nul, nul, 0 | `lignes_facture_marge_d_un_objet` | ligne sur la marge | calculé |",
     "| prix_achat_objet, base_marge, part_hors_marge | bigint | nul, nul, 0 | `lignes_facture_marge_d_un_objet` (base vide permise dans un brouillon) | ligne sur la marge | calculé |")
lg.r("- Déclencheur : `lignes_facture_document_emis` (BEFORE INSERT OR UPDATE OR DELETE) : aucune ligne ajoutée, changée ni supprimée sur un document émis (essayé).",
     "- Déclencheur : `lignes_facture_document_emis` (BEFORE INSERT OR UPDATE OR DELETE) : aucune ligne ajoutée, changée ni supprimée sur un document émis (essayé) ; `factures_garde_emission` refuse l'émission d'un document dont une ligne n'est pas calculée (essayé).\n"
     "- Colonne proposée pour les factures de situation (section 9, point 6) : `avancement_cumule`.")
lg.r("- Modèle : `LigneFacture`, `BelongsToEtablissement`. `$fillable` :", "- Modèle : `LigneFacture`, `BelongsToEtablissement`, `$fillable` :")
lg.r("- Tests : débours sans pièce ;",
     "- Tests : ligne d'un brouillon sans montants acceptée, avec une partie de ses montants refusée, émission d'une ligne non calculée refusée, calcul dans la transaction de l'émission accepté (essayés) ; débours sans pièce ;")

d2 = Texte(lire('factures.donnees-2.md'))
fin2 = d2.couper('### Compte des factures : table de societe/fonctions-et-options\n')
d2.r("## Tables de la partie (suite)\n\n", "## Tables de la partie (suite)\n\n" + lg.t.rstrip('\n') + "\n\n")
d2.r("(`factures.donnees-3.md`, point 15)", "(section 9, point 14, option a)")
d2.r("- Pièce : la colonne « Pièce » de N7.4 (fichier déposé) n'a pas de colonne ici : le lien vers `fichiers_recus` (commun/emails-audit-et-fichiers) : section 9, point 5.",
     "- Pièce : la colonne « Pièce » de N7.4 (fichier déposé, `territoires-et-ventes-hors-de-france.md:96`) va dans la table proposée `pieces_preuve_operation` (section 9, point 3), contrôlée comme tout fichier reçu et comptée par `compte_dans_la_place`.")
d2.r("; sa table n'est dans aucune partie : section 9, point 3 (proposition :", "; sa table est proposée : section 9, point 2 (")
d2.r(" Modèle : `AnnulationPreuveOperation`, `$fillable = ['motif']`.",
     "\n- Modèle : `AnnulationPreuveOperation`, `BelongsToEtablissement`, `$fillable = ['motif']`.")
d2.r("- Modèle : `BordereauDetaxe`, `$fillable = ['numero']`.",
     "- Modèle : `BordereauDetaxe`, `BelongsToEtablissement`, `$fillable = ['numero']`.\n- Pièce : table proposée `pieces_bordereau_detaxe` (section 9, point 3).")
d2.r("### tickets_bordereau_detaxe (proposée)\n\n- Absente de parties.json (`factures.donnees-3.md`, point 2). Niveau : établissement ; partie : etablissement/factures ; rang : après 47.",
     "### tickets_bordereau_detaxe\n\n- Niveau : établissement. Partie : etablissement/factures (découpage, d'après `territoires-et-ventes-hors-de-france.md:103`). Nouvelle. Rang : après 47.")
d2.r(" Modèle `TicketBordereauDetaxe`, `$fillable = []`.",
     "\n- Modèle : `TicketBordereauDetaxe`, `BelongsToEtablissement`, `$fillable = []`.\n-")
d2.r(" Modèle `AnnulationBordereauDetaxe`, `$fillable = ['date_annulation', 'numero_nouveau_bordereau']`.",
     "\n- Modèle : `AnnulationBordereauDetaxe`, `BelongsToEtablissement`, `$fillable = ['date_annulation', 'numero_nouveau_bordereau']`.")
d2.r(" Modèle `VisaDetaxe`, `$fillable = ['date_visa']`. La régularisation de la TVA d'un ticket sans visa dans le délai et le remboursement de la détaxe passent par l'action de l'avoir (etablissement/avoirs) ; la trace du remboursement : section 9, point 5.",
     "\n- Modèle : `VisaDetaxe`, `BelongsToEtablissement`, `$fillable = ['date_visa']`.\n"
     "- Au visa noté, la régularisation de la TVA (`territoires-et-ventes-hors-de-france.md:106`) s'écrit dans la même transaction, dans la table proposée `regularisations_detaxe` (section 9, point 4) ; "
     "sans visa dans le délai, la vente reste à la TVA française et rien ne s'écrit. Le remboursement au voyageur est une opération de caisse à part (`paiements-et-avoirs.md:66`), par `RembourserLaDetaxe` "
     "d'etablissement/paiements (table proposée `remboursements_detaxe`, section 9, point 5).")
d2.r("- Écrites seulement par `RegistreDesTotaux` de cette partie,",
     "- Écrites seulement par `AjouterAuxTotauxDesVentes` de cette partie (écriture du contrat `TableDeTotaux` de L91, inscrite au `RegistreDesTotaux` d'etablissement/tableau-de-bord ; lecture d'une période par `LireLesTotauxDesVentes`),")
d2.r("La trace d'une reprise (pour le message) : `factures.donnees-3.md`, point 7.",
     "La trace d'une reprise (pour le message) : table proposée `reprises_totaux` d'etablissement/tableau-de-bord (section 9, point 9).")
d2.r("- Modèle `TotalVentesJour`, `BelongsToEtablissement`, `$fillable = []`.",
     "- Modèle : `TotalVentesJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).")
d2.r(": `factures.donnees-3.md`, point 9.", ": section 9, point 15.")
d2.r("- RLS, droits, modèle (`TotalVentesTauxJour`, `$fillable = []`) : comme ci-dessus. Lectures permises",
     "- RLS : `totaux_ventes_taux_jour_lecture`, `totaux_ventes_taux_jour_ajout`, `totaux_ventes_taux_jour_modification` `TO piliqi_app` ; droits `SELECT, INSERT, UPDATE` à `piliqi_app`, `SELECT` à `piliqi_controle`, aucun `DELETE`.\n"
     "- Modèle : `TotalVentesTauxJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).\n- Lectures permises")
d2.r("aucun `DELETE`. Modèle `TotalProduitsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `RegistreDesTotaux`). `app:verifier-isolation`",
     "aucun `DELETE`.\n- Modèle : `TotalProduitsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).\n- `app:verifier-isolation`")
d2.r("aucun `DELETE`. Modèle `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []`. `app:verifier-isolation`",
     "aucun `DELETE`.\n- Modèle : `TotalClientsJour`, `BelongsToEtablissement`, `$fillable = []` (écrit par `AjouterAuxTotauxDesVentes`).\n- `app:verifier-isolation`")
ecrire('factures.donnees-2.md', d2.t)

# ---------------------------------------------------------------- données (3)
f2 = Texte(fin2)
f2.r("- Section 9, point 1, option (a) : cette partie ne crée ni ne lit la table.",
     "- `totaux_factures_jour` est à societe/fonctions-et-options (découpage) : cette partie ne crée ni ne lit la table.")
f2.r("`CompterFacture` (nom proposé)", "`CompterFacture` (registre des noms partagés)")
f2.r("Essayées, plans relevés par `auto_explain` sur 100 000 documents émis.\n",
     "Essayées, plans relevés par `auto_explain` sur 100 000 documents émis.\n\n"
     "- Verrou du lien : toute page ou tout geste d'un compte du cabinet qui appelle une de ces fonctions appelle d'abord, dans la même transaction, "
     "`verrouiller_lien_du_cabinet(p_lien uuid, p_compte bigint, p_case text, p_etablissement uuid, p_geste text)` de societe/cabinet-comptable "
     "(`isolation-et-lectures.md:51`, `tables-de-la-base.md:167`), qui verrouille la ligne du lien en partage (`FOR SHARE`) et refuse un lien fini ou une case retirée ; "
     "une fin de lien attend la fin de la lecture (essayé par une seconde connexion). Les fonctions de cette partie gardent leur propre contrôle du lien, sans verrou.\n")
f2.r("(`USING (true)` : option (a) du point 13 de `factures.donnees-3.md`)", "(`USING (true)` : section 9, point 13, option a)")
f2.r("posées par leurs parties (`factures.donnees-3.md`, point 17).", "posées par leurs parties (section 9, point 17).")
f2.r("qui appelle ces fonctions (`factures.donnees-3.md`, point 17).", "qui appelle ces fonctions (section 9, point 17).")
f2.r("; `fonctions_societe` est une donnée de la société (`isolation-et-lectures.md:42`) lue dans la société de l'établissement actif, mais aucune ligne des lectures permises ne nomme cette lecture depuis un panneau d'établissement, et `vitesse-et-tables-de-totaux.md:89` dit qu'aucun écran d'un établissement ne lit l'abonnement : section 9, point 12.",
     "; cette lecture de `fonctions_societe` (donnée de la société, `isolation-et-lectures.md:42`) depuis un établissement est celle que `abonnements-formules.md:31` et `:55` donnent à la garde commune "
     "(`GardeDesFonctions`), qui n'y montre que « Ajoutez-la dans l'espace de la société, page « Abonnement ». », sans bouton ni montant ; aucun écran d'un établissement ne lit l'abonnement ni la place (`vitesse-et-tables-de-totaux.md:89`).")

d3 = Texte(lire('factures.donnees-3.md'))
points3 = d3.couper('## Points ouverts de cette section\n')
open(f'{W}/points-donnees-3-avant.txt', 'w', encoding='utf-8').write(points3)
d3.r("# Données de la partie etablissement/factures (fin)\n\nSuite de `factures.donnees.md` et `factures.donnees-2.md`.",
     "# Données de la partie etablissement/factures (suite et fin)\n\nSuite de `factures.donnees.md` et `factures.donnees-2.md` : compte des factures, fonctions de lecture hors portée, "
     "tables d'autres parties et champs des écrans ; aucune fiche de table ici. Les points ouverts sont à la section 9 de `factures.md`.\n\n"
     "## Compte des factures et lectures hors portée\n\n" + f2.t.rstrip('\n'))
d3.r("| oui ou non d'une fonction ce jour-là, par la garde commune | point 12 du fichier principal |",
     "| oui ou non d'une fonction ce jour-là, par la garde commune `GardeDesFonctions` | lecture que donnent `abonnements-formules.md:31` et `:55` |")
d3.r("| lien actif, case, établissements ouverts, dossier, rôles (fonctions de `factures.donnees-2.md`) | dans les seules fonctions de la base (point 17) |",
     "| lien actif, case, établissements ouverts, dossier, rôles (fonctions ci-dessus) | ligne du lien verrouillée en partage par `verrouiller_lien_du_cabinet`, puis lecture dans les seules fonctions de la base (section 9, point 17) |")
d3.r("| chantiers, situations, séjours, hébergements, attestations d'assurance | absentes de parties.json |",
     "| chantiers, séjours, hébergements, attestations d'assurance | etablissement/chantiers, etablissement/sejours-en-cours, etablissement/taxe-de-sejour, etablissement/attestations-d-assurance (tables proposées) |")
d3.r("| point 5 : tables à nommer et à ranger |", "| section 9, points 6 à 8 (`factures.tables-proposees.json`) |")
d3.r("| modèles répétés et leurs préparations | absentes de parties.json |", "| modèles répétés et leurs préparations | cette partie (tables proposées) |")
d3.r("| point ouvert 2 du fichier principal |", "| section 9, point 1 |")
d3.r("| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoirAction`, `ImputerAvoirSurSesFacturesAction`, `RegulariserUneExonerationNonProuveeAction`, `AnnulerEtRefaire` | « Avoir », « Annuler et refaire », « Régulariser la vente », « Rembourser la détaxe » |",
     "| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoirAction`, `ImputerAvoirSurSesFacturesAction` | « Avoir » ; « Annuler et refaire » et « Régulariser la vente », par `AnnulerEtRefaire` et `RegulariserUneExonerationNonProuveeAction` de cette partie, qui émettent l'avoir par `EmettreAvoirAction` et la facture par `EmettreFactureAction` |\n"
     "| remboursements_detaxe (proposée) | etablissement/paiements | `RembourserLaDetaxe` | « Rembourser la détaxe » (`paiements-et-avoirs.md:66` ; section 9, point 5) |")
d3.r("| totaux_factures_jour | societe/fonctions-et-options (point 1 du fichier principal, option a) | `CompterFacture` (proposé) |",
     "| totaux_factures_jour | societe/fonctions-et-options (découpage) | `CompterFacture` |")
d3.r("| `RegistreAEncaisser` (proposé) |", "| `RegistreAEncaisser` |")
d3.r("| `CompterPiece` (proposé) |", "| `CompterPiece` (signature du registre à corriger : section 9, point 20) |")
d3.r("| écritures de la comptabilité | societe/ecritures | `GenererEcriture` | émission (avec la fonction « Comptabilité ») |",
     "| ecritures, lignes_ecriture | cabinet/ecritures (découpage) | `GenererEcriture` | émission (avec la fonction « Comptabilité », `comptabilite.md:26`) |")
d3.r("En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `statut` et `etat_transmission`, et les tables de totaux de cette partie, ne s'écrivent que par `ReporterReglement`, `NoterTransmission` et `RegistreDesTotaux` de cette partie,",
     "En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `retenue_creditee`, `statut` et `etat_transmission`, et les tables de totaux de cette partie, ne s'écrivent que par `ReporterReglement`, `NoterTransmission` et `AjouterAuxTotauxDesVentes` de cette partie,")
d3.r("ses autres tris n'ont pas d'index qui commence par le vendeur (point 16) |",
     "les sept autres tris sur `factures_vendeur_tri_*` (essayés, sans tri) |")
d3.r("| « Modèles répétés » | point 2 du fichier principal |", "| « Modèles répétés » | tables proposées (section 9, point 1) |")
d3.r("lien vers la situation (point 5, chantiers) |", "lien vers la situation (`chantier_id`, `numero_situation` proposées : section 9, point 6) |")
d3.r("| tables de chantier (point 5) ; `retenue_garantie`, `retenue_payee`, retenue à encaisser calculée (`retenue_garantie − retenue_payee`, hors « Restant dû ») |",
     "| `chantiers`, `numero_situation`, `avancement_cumule` (proposées : section 9, point 6) ; `retenue_garantie`, `retenue_payee`, `retenue_creditee`, retenue à encaisser calculée (`retenue_garantie − retenue_payee − retenue_creditee`, hors « Restant dû ») |")
d3.r("Pièce : point 4 ;", "Pièce : `pieces_preuve_operation` (proposée : section 9, point 3) ;")
d3.r("| actions de etablissement/avoirs ; « Vente déjà régularisée » : état de preuve « Régularisée » (point 3) |",
     "| « Rembourser la détaxe » : `RembourserLaDetaxe` d'etablissement/paiements (section 9, point 5) ; « Régulariser la vente » et « Annuler et refaire » : `RegulariserUneExonerationNonProuveeAction` et `AnnulerEtRefaire` de cette partie, qui émettent l'avoir par `EmettreAvoirAction` ; « Vente déjà régularisée » : état « Régularisée » de `etats_preuve_facture` (section 9, point 2) |")
d3.r("| tables de chantier (point 5) ; `retenue_garantie` calculée ;", "| `chantiers` (proposée : section 9, point 6) ; `retenue_garantie` calculée ;")
d3.r("| séjour (point 5) ;", "| `sejours`, `hebergements` (proposées : section 9, point 7) ;")
d3.r("| Totaux affichés pendant la saisie | calculés par `CalculerVente`, enregistrés à « Créer » |",
     "| Totaux affichés pendant la saisie | aperçu de l'écran, jamais enregistré ; le brouillon ne garde que la saisie, ses montants et ses totaux s'écrivent une fois, à l'émission, par `CalculerVente` (`documents-de-vente.md:121`) |")
d3.r("- Tables absentes de parties.json (point ouvert 2 du fichier principal).", "- Tables proposées (section 9, point 1 ; `factures.tables-proposees.json`).")
ecrire('factures.donnees-3.md', d3.t)

# ---------------------------------------------------------------- données (4) : tests
m = Texte(open(f'{W}/avant/factures.md', encoding='utf-8').read())
tests = m.t[m.t.index('- Émission : facture à un particulier'):m.t.index('- Navigateur (`tests/Browser`)')]
t4 = Texte(tests)
t4.r("réparation à 999,99 € TTC au taux réduit, à 1 000,01 € sans certification au taux normal (1 000,00 € : section 9),",
     "réparation à 999,99 € TTC au taux réduit, à 1 000,00 € sans certification au taux normal (`hebergement-chantiers-location.md:88`),")
t4.r("- Brouillon : ni dans « Ventes », ni dans un total, ni dans le compte des factures ;",
     "- Brouillon : lignes enregistrées sans montants, totaux du document à 0, l'aperçu des totaux jamais enregistré ; à l'émission, montants écrits une fois, ligne par ligne, puis figés ; ni dans « Ventes », ni dans un total, ni dans le compte des factures ;")
t4.r("- Tables de totaux : chaque émission met à jour les quatre tables,",
     "- Retenue de garantie : payée en entier sans trop-perçu ; avoir total qui l'éteint par `retenue_creditee`, restant dû 0 ; payée puis créditée au-delà de la retenue refusée (section 9, point 12, option a).\n"
     "- Tables de totaux : chaque émission met à jour les quatre tables par `AjouterAuxTotauxDesVentes`, lues par `LireLesTotauxDesVentes`,")
t4.r("cabinet lié (fonctions de `factures.donnees-2.md`) : lien terminé, autre cabinet ou rôle sans cette lecture, aucune ligne, jamais un brouillon.",
     "cabinet lié (fonctions de `factures.donnees-3.md`, après `verrouiller_lien_du_cabinet`) : lien fini ou case retirée refusés avant toute lecture, autre cabinet ou rôle sans cette lecture, aucune ligne, jamais un brouillon.")
t4.r("preuve notée pendant la régularisation.",
     "preuve notée pendant la régularisation ; fin du lien d'un cabinet pendant sa lecture (elle attend le verrou partagé, puis la lecture suivante est refusée).")
detail6 = open(f'{W}/section6-detail.txt', encoding='utf-8').read()
ecrire('factures.donnees-4.md',
       "# Données de la partie etablissement/factures (tests)\n\n"
       "Annexe de `factures.md`, sections 6 et 7 : les tests de la partie, cas par cas, et le détail du code repris. Les tests propres à chaque table sont dans sa fiche "
       "(`factures.donnees.md`, `factures.donnees-2.md`), ceux du navigateur dans `factures.ecrans-2.md`.\n\n"
       "## Tests des actions, de la base et de la concurrence\n\n"
       "Fichiers sous `tests/Feature/Facturation`, `tests/Feature/Base`, `tests/Feature/Filament`, `tests/Unit` et le groupe `concurrence`.\n\n"
       + t4.t.rstrip('\n') + "\n\n" + ESSAI + "\n## Code existant repris (détail de la section 6)\n\n" + detail6)
