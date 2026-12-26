import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()
R = []
def r(a, b): R.append((a, b))

r("Jamais directement : chaque écriture passe par l'action de la partie propriétaire, dans la transaction du geste.",
  "Jamais directement : chaque écriture passe par l'action de la partie propriétaire, dans la transaction du geste. Les noms suivis de « Action » existent dans le code actuel ; les autres sont proposés, à fixer par la partie propriétaire (règles communes de `factures.donnees.md`).")
r("| paiements, paiement_allocations | etablissement/paiements | `Encaisser`, `ContrePasser` | « Encaisser », « Contre-passer » |",
  "| paiements, paiement_allocations | etablissement/paiements | `EnregistrerPaiementAction`, `EncaisserEnPlusieursModesAction`, `ContrePasserPaiementAction` | « Encaisser », « Contre-passer » |")
r("| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoir`, `AnnulerEtRefaire`, `RegulariserLaVente` | « Avoir », « Annuler et refaire », « Régulariser la vente », « Rembourser la détaxe » |",
  "| avoirs, lignes_avoir | etablissement/avoirs | `EmettreAvoirAction`, `ImputerAvoirSurSesFacturesAction`, `RegulariserUneExonerationNonProuveeAction`, `AnnulerEtRefaire` | « Avoir », « Annuler et refaire », « Régulariser la vente », « Rembourser la détaxe » |")
r("| envois_documents | etablissement/relances | `EnvoyerParEmail`, `Relancer` | « Envoyer par e-mail », « Relancer » |",
  "| envois_documents | etablissement/relances | `EnvoyerDocumentAction`, `Relancer` | « Envoyer par e-mail », « Relancer » |")
r("| transmissions_pdp | societe/facture-electronique | `Transmettre`, `Redeposer`, `Retransmettre` | émission, « Redéposer », « Retransmettre » |",
  "| transmissions_pdp | societe/facture-electronique | `Transmettre`, `Redeposer`, `RelancerLaTransmissionAction` | émission, « Redéposer », « Retransmettre » |")
r("En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `statut` et `etat_transmission`,",
  "En sens inverse, `factures.total_paye`, `total_credite`, `restant_du`, `retenue_payee`, `statut` et `etat_transmission`,")

r("| Filtre Statut, Période, Vendeur, Nature (N26.20) | `factures_statut_idx`, `factures_liste_idx`, `factures_vendeur_idx`, `factures_nature_idx` ; liste des vendeurs : `affectations` de l'établissement |",
  "| Filtre Statut, Période, Vendeur, Nature (N26.20) | `factures_statut_idx` (Statut « En retard » : `factures_a_encaisser_idx`, échéance avant le jour de l'établissement), `factures_liste_idx`, `factures_vendeur_idx`, `factures_nature_idx` ; liste des vendeurs : `affectations` de l'établissement |")

r("| Numéro, Client, Émise le / Date, Échéance, Créée par / Vendeur | `numero`, `client_nom` (+ pays, n° de TVA : `client_pays`, `client_numero_tva`), `date_emission` au fuseau du territoire, `date_echeance` (« — » nulle), `cree_par_nom` |",
  "| Numéro, Client, Émise le / Date, Échéance, Créée par / Vendeur | `numero`, `client_nom` (« Vente sans fiche nominative » si `sans_fiche_nominative` ; + pays, n° de TVA : `client_pays`, `client_numero_tva`), `date_emission` au fuseau du territoire, `date_echeance` (« — » si nulle : ticket, ou particulier réglé à l'émission ; toujours une date pour une facture à un professionnel, `documents-de-vente.md:105`), `cree_par_nom` |")

r("« Payée hors retenue » calculé : `statut = 'payee'` et `retenue_garantie > 0` encore due (`totaux_a_encaisser`) |",
  "« Payée hors retenue » calculé : `statut = 'payee'` et `retenue_payee < retenue_garantie` |")

r("| Situation (Ligne, Avancement cumulé, TTC de la situation) (E8.4) ; retenue | tables de chantier (point ouvert) ; `retenue_garantie` |",
  "| Situation (Ligne, Avancement cumulé, TTC de la situation) (E8.4) ; retenue | tables de chantier (point ouvert) ; `retenue_garantie`, `retenue_payee`, retenue à encaisser calculée (`retenue_garantie − retenue_payee`, hors « Restant dû ») |")

r("| « Vente sans fiche nominative » (E21.4) | aucune règle trouvée : la contrainte `factures_client_d_une_facture` exige un client pour une facture ; point ouvert |",
  "| « Vente sans fiche nominative » (E21.4) | `sans_fiche_nominative` (`donnees-personnelles.md:46`) : facture à un particulier sans `client_id` ni copie du client, dont chaque ligne porte le motif des soins à finalité thérapeutique ; la garde d'émission refuse aussi une vente de soins à un particulier qui porte sa fiche (essayés) |")

r("10. E21.4 « Vente sans fiche nominative » : aucune règle trouvée.",
  "10. Écrans F7.7, N7.4 et N7.7 : la fiche d'une facture payée à un professionnel (Sunrise Trading Ltd, Handyteile Berlin GmbH) montre « Échéance — », quand `documents-de-vente.md:105` veut une échéance sur toute facture à un professionnel et que `factures_echeance_d_un_professionnel` l'exige : la fiche codée montrera la date enregistrée ; l'image est à corriger. Valeur `soins_therapeutiques` du motif (E21.4) et colonne de la case « Je vends moi-même ici » d'`affectations` : à nommer par leurs parties.")

for a, b in R:
    n = t.count(a)
    if n != 1:
        print('ECHEC', n, a[:90]); sys.exit(1)
    t = t.replace(a, b)
open(dst, 'w', encoding='utf-8').write(t)
print(len(t))
