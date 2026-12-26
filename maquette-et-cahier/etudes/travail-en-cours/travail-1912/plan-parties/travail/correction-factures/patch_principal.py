"""Corrections de la relecture dans factures.md (F01, F02, F03, F07, F08, F11, F12, F16).
Lancé par : python3 -I patch_principal.py <fichier>
"""
import sys

chemin = sys.argv[1]
t = open(chemin, encoding='utf-8').read()


def remplacer(avant, apres):
    global t
    n = t.count(avant)
    assert n == 1, f'{n} occurrence(s) de : {avant[:90]!r}'
    t = t.replace(avant, apres)


# F12 : la tuile lit l'index partiel, qui existe maintenant
remplacer("« À émettre » sur l'index partiel des brouillons ;",
          "« À émettre » sur l'index partiel des brouillons (`factures_brouillons_idx`) ;")

# Place : les prix ne se recopient pas (même raison que F15)
remplacer("- L'établissement ne lit jamais ce compte et ne montre ni nombre, ni prix, ni alerte : les 20 factures comprises (`abonnements-formules.md`:19), les factures en plus par dizaines et chaque facture au-delà (:33), le devis au-delà de 500 par mois (:34) et les alertes à 80 %, au nombre et au-delà (:41) ne se lisent que dans l'espace de la société (`tableau-de-bord.md`:59).",
          "- L'établissement ne lit jamais ce compte et ne montre ni nombre, ni prix, ni alerte (`abonnements-formules.md`:19, :33, :34, :41) : ils ne se lisent que dans l'espace de la société (`tableau-de-bord.md`:59).")

# Place : la tenue des totaux est dans l'annexe (donnees-2), plus détaillée
remplacer("""### Tenue et contrôle des tables de totaux

- Écrites seulement dans la transaction du geste (émission ici ; avoir par etablissement/avoirs, qui appelle `RegistreDesTotaux` de cette partie), jamais recalculées ; une annulation de la transaction n'en laisse rien.
- `app:verifier-totaux` (L91), chaque nuit, hors de 2 h à 3 h heure de Paris, un établissement à la fois : compare chaque jour à ses documents, refait sous verrou un total en écart sans recalculer la TVA, le vérifie de nouveau ; la page qui le montre dit pendant 30 jours le message de `vitesse-et-tables-de-totaux.md`:19 ; un échec va aux journaux du système de l'éditeur.
""",
          """### Tenue et contrôle des tables de totaux

- Écrites seulement dans la transaction du geste (avoir : `RegistreDesTotaux`, appelé par etablissement/avoirs), jamais recalculées ; contrôle de chaque nuit (`app:verifier-totaux`, L91) : `factures.donnees-2.md`.
""")

# F01 (partie) : les trois annexes nommées
remplacer("Voir l'annexe `factures.donnees.md`. Tables de la partie : `factures`, `lignes_facture`, `sequences_documents`, `preuves_operation`, `annulations_preuve_operation`, `bordereaux_detaxe`, `visas_detaxe`, `annulations_bordereau_detaxe`, `totaux_ventes_jour`, `totaux_ventes_taux_jour`, `totaux_produits_jour`, `totaux_clients_jour`. Tables encore sans nom : section 9, points 1 à 3.",
          "Voir les annexes `factures.donnees.md`, `factures.donnees-2.md` et `factures.donnees-3.md` (tables de la partie, d'autres parties, champs des écrans). Tables encore sans nom : section 9, points 1 à 3.")

# F16
remplacer("| Créer, émettre, « Émettre la sélection », modèles répétés | avec",
          "| Créer, émettre, « Émettre la sélection », modèles répétés et leur modification, suppression d'un brouillon | avec")
remplacer("| Rembourser la détaxe, encaisser | avec la case vente | si `paiement.creer` | oui | oui (précoché) | si coché |",
          "| Rembourser la détaxe, encaisser | avec la case vente | si `paiement.creer` | oui | les siennes (précoché) | si coché |")

# F07 (« À émettre » gardé : documents-de-vente.md:121)
remplacer("Dans l'établissement de son cabinet, chaque compte d'un cabinet a les droits de son rôle, le propriétaire avec « Je facture moi-même ici » (`cabinets.md`:24), sans caisse, ticket, ni rien qui porte sur des biens (détaxe, bon de livraison).",
          "Dans l'établissement de son cabinet, facturent le propriétaire avec « Je facture moi-même ici » et le membre à qui il coche « Facturer » (`cabinets.md`:25) ; ni ticket, modèle répété, transformation, vendeur, détaxe, bon de livraison ni réservation non honorée (`cabinets.md`:100) : leurs routes rendent 404. « À émettre » y réunit les brouillons saisis à la main (`documents-de-vente.md`:121).")

# F02, F03, F05, F06, F07 : tests du cabinet, de la recherche et de la facture remplacée
remplacer("- Concurrence (groupe `concurrence`) :",
          "- Cabinet : propriétaire sans « Je facture moi-même ici » refusé ; membre sans puis avec « Facturer » ; chaque route de `cabinets.md`:100 en 404 ; provision sur la lettre de mission signée du dossier acceptée, sur celle d'une autre société refusée ; cabinet lié (fonctions de `factures.donnees-2.md`) : lien terminé, autre cabinet ou rôle sans cette lecture, aucune ligne, jamais un brouillon. Recherche : 2 caractères, début du nom ; 3, « contient », `%` et `_` échappés. Facture remplacée : une fois, dans son établissement.\n"
          "- Concurrence (groupe `concurrence`) :")

# F11
remplacer("et les notes de E8.3 et E4.10 font de « Créer » l'émission. Recommandation (a) : dessiner ces boutons",
          "et les notes de E8.3 et E4.10 font de « Créer » l'émission. De même pour « Modifier » un modèle (N6.14), « dernier du mois » et la période à échoir ou échue (`documents-de-vente.md`:117, :118). Recommandation (a) : dessiner ces boutons")

# Place
remplacer("9. Formules : cahier/5 L83 porte encore « quatre formules » ; il n'est pas suivi, la carte s'applique (`abonnements-formules.md`:19, :31, :33–:41, :55). Aucune page de la partie ne nomme une formule d'abonnement (la « formule à prix unique » de E8.3 est une offre d'hébergement).",
          "9. Formules : aucune page de la partie n'en nomme (la « formule à prix unique » de E8.3 est une offre d'hébergement) ; cahier/5 L83 (« quatre formules ») n'est pas suivi.")

# F03
remplacer("la facture remplacée après « Annuler et refaire » (pour le compte des factures ;",
          "la facture remplacée (E4, Y2) (pour le compte des factures ;")

# Place
remplacer("12. Fonctions prises et jour compté lus depuis un établissement : `isolation-et-lectures.md`:42 range les fonctions dans les données de la société, mais ni lui ni `abonnements.md`:87–98 ne citent cette lecture pour la garde de « Paiement par lien » (K1) ni pour le jour suspendu ou non compté du compte des factures. Recommandation (a) : l'ajouter aux lectures permises, faite seulement par la garde commune de societe/fonctions-et-options, qui ne rend que oui ou non. Le compte des factures d'un cabinet attend aussi sa page dédiée (`abonnements-formules.md`:27).",
          "12. Fonctions prises et jour compté lus depuis un établissement : ni `isolation-et-lectures.md`:42 ni `abonnements.md`:87–98 ne citent cette lecture. Recommandation (a) : l'ajouter aux lectures permises, par la seule garde commune, qui rend oui ou non ; cabinet : sa page dédiée (`abonnements-formules.md`:27).")

# F08
assert t.endswith("taux à trancher par l'éditeur.\n"), repr(t[-80:])
t = t + "14. Points ouverts de `factures.donnees-3.md` (fin du fichier) : 2, 4, 5, 7 à 17.\n"

open(chemin, 'w', encoding='utf-8').write(t)
print(len(t))
