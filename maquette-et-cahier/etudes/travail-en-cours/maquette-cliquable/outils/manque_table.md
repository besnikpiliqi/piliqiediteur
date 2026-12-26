| `E23.1-fiche-facture-fenetre-lien-cree` | « Retirer le lien » | Fiche de la facture avec le lien retiré (section « Paiement en ligne » sans lien, état « Retiré ») |
| `E23.1-fiche-facture-fenetre-nouveau-lien` | « Retirer le lien » | Fiche de la facture avec le lien retiré (section « Paiement en ligne » sans lien, état « Retiré ») |
| `E23.1-fiche-facture-lien-devis-signe-hors-etablissement` | « Fermer » ×2 | Fiche de la facture FAC-MTR-2027-000415 sans fenêtre (devis signé hors de l’établissement) |
| `E23.1-fiche-facture-paiement-en-attente` | « Retirer le lien » | Fiche de la facture avec le lien retiré (section « Paiement en ligne » sans lien, état « Retiré ») |
| `E23.3-facture-relancer-lien` | « Annuler » | Fiche de la facture FAC-MTR-2027-000391 (en retard) sans fenêtre |
| `E23.3-facture-relancer-lien` | « Fermer » | Fiche de la facture FAC-MTR-2027-000391 (en retard) sans fenêtre |
| `E23.3-facture-relancer-lien` | « Relancer » | Fiche de la facture FAC-MTR-2027-000391 après la relance (confirmation, ligne « Envois ») |
| `E23.7-affecter-versement-du-prestataire-attente` | « Affecter » | Banque de la société après l’affectation du versement de Stripe (ligne affectée, « Contre-passer l’affectation ») |
| `E23.7-affecter-versement-du-prestataire-charge` | « Affecter » | Banque de la société après l’affectation du versement de Stripe (ligne affectée, « Contre-passer l’affectation ») |
| `E23.9-a-faire-etablissement-proprietaire` | « Voir » | Fiche de la facture FAC-MTR-2027-000388 avec trop-perçu (à rembourser chez Stripe ou garder en crédit) |
| `E23.9-a-faire-etablissement-responsable` | « Voir » | Fiche de la facture FAC-MTR-2027-000388 avec trop-perçu (à rembourser chez Stripe ou garder en crédit) |
| `N23.10-banque-versement-du-compte-de-la-societe` | « Affecter » ×3 | Affecter une opération : versement du compte Stripe de la société (fenêtre, comme E23.7 mais pour le compte de la société) |
| `N23.11-compte-stripe-refuse` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.11-compte-stripe-refuse` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.11-connexion-n-a-pas-abouti` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.11-connexion-n-a-pas-abouti` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.12-compte-d-un-etablissement` | « Couper le compte » | Fenêtre « Couper le compte » du compte propre d’un établissement (celle de N23.8 est celle de la société) |
| `N23.12-compte-d-un-etablissement` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.12-compte-d-un-etablissement` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.13-contre-passer-un-paiement-en-ligne-fenetre` | « Contre-passer » | Fiche de la facture FAC-MTR-2027-000394 après la contre-passation faite à la main (compte débranché) |
| `N23.3-page-publique-a-payer` | « En savoir plus sur ces traceurs » | Notice « En savoir plus sur ces traceurs » de Stripe (texte ou page) |
| `N23.5-integrations-proprietaire` | « Ouvrir » | Compte Stripe de Mobile Express · Créteil · Soleil (compte propre, état « Coupé »), comme N23.12 |
| `N23.5-integrations-proprietaire` | « Ouvrir » | Compte Stripe de Mobile Express · Vincennes (compte propre, état « En erreur »), comme N23.12 |
| `N23.8-compte-de-la-societe-branche` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-compte-de-la-societe-branche` | « Ouvrir » | Compte Stripe de Mobile Express · Créteil · Soleil (compte propre, état « Coupé »), comme N23.12 |
| `N23.8-compte-de-la-societe-branche` | « Ouvrir » | Compte Stripe de Mobile Express · Vincennes (compte propre), comme N23.12 |
| `N23.8-compte-de-la-societe-branche` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-compte-de-la-societe-non-branche` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-compte-de-la-societe-non-branche` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-compte-de-la-societe-poste-reconnu` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-compte-de-la-societe-poste-reconnu` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-brancher-le-compte-de-la-societe` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-brancher-le-compte-de-la-societe` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-couper-le-compte-de-la-societe` | « Couper » | Compte Stripe de la société : état « Coupé » (page N23.8 après « Couper ») |
| `N23.8-fenetre-couper-le-compte-de-la-societe` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-couper-le-compte-de-la-societe` | « Ouvrir » | Compte Stripe de Mobile Express · Créteil · Soleil (compte propre, état « Coupé »), comme N23.12 |
| `N23.8-fenetre-couper-le-compte-de-la-societe` | « Ouvrir » | Compte Stripe de Mobile Express · Vincennes (compte propre), comme N23.12 |
| `N23.8-fenetre-couper-le-compte-de-la-societe` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-double-authentification` | « Notifications » | Onglet « Notifications » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |
| `N23.8-fenetre-double-authentification` | « Versements » | Onglet « Versements » du compte Stripe de la société : l’écran d’un établissement (N23.2 / N23.1-versements) est retiré, aucun écran pour la société |