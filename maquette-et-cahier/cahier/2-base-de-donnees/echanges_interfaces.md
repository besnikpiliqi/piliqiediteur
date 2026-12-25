# echanges_interfaces

- Niveau : Société et établissement
- Partie : societe/verification
- Reprend : nouvelle
- Rôle : un échange avec un service extérieur, appel de PILIQI ou notification reçue, avec sa réponse.
- Règles : emails-audit-fichiers.md:45,46,47,115, inscription-et-verification.md:61,62, integrations-et-paiement-en-ligne.md:26,30,52, abonnements.md:65, vitesse-et-tables-de-totaux.md:88, outillage.md:28, conservation-et-effacements.md:45,47,48
- Droits : ajouter, modifier (statut, reference_externe, reponse, expire_le), supprimer
- Formulaire : aucune
- Conservation : un an, dix ans pour une notification qui a fait ou changé un paiement, puis supprimé

| Colonne | Type | Nul | Défaut | Sens |
|---|---|---|---|---|
| interface | liste(sirene, rne, la_poste, annuaire_ordre, plateforme_agreee, edi, paiement_en_ligne, encaissement_editeur, plateforme_editeur) | non | — | service : INSEE, INPI, La Poste, annuaire de l'Ordre, SUPER PDP, partenaire EDI, Stripe des paiements en ligne, Stripe des abonnements, plateforme agréée des factures de PILIQI |
| sens | liste(envoi, reception) | non | — | appel de PILIQI, ou notification reçue |
| type | texte(1,100) | non | — | appel fait, ou type de la notification |
| compte_paiement_en_ligne_id | → comptes_paiement_en_ligne | oui | — | compte Stripe de la notification ; vide pour un autre service et pour le compte de la plateforme |
| cle_de_rejeu | texte(1,100) | non | — | identifiant de l'événement reçu, ou empreinte de l'appel et du geste ou du jour qui le fait : un échange rejoué garde sa ligne |
| survenu_le | instant | non | — | instant de l'échange |
| statut | liste(a_traiter, reussi, refuse, en_erreur, gardee) | non | a_traiter | à traiter ou à rejouer, réussi, refusé par le service, en erreur, ou gardée sans rien enregistrer dans un établissement fermé |
| reference_externe | texte(1,100) | oui | — | numéro donné par le service |
| contenu_envoye | texte(1,200000) | oui | — | ce que PILIQI a envoyé, sans clé, jeton ni secret |
| reponse | texte(1,1000000) | oui | — | réponse reçue ; pour Stripe, ses seuls type, références, montant, état et dates, jamais le corps |
| expire_le | instant | non | — | fin de sa conservation |

- Unique : `echanges_interfaces_une_fois` : (societe_id, interface, compte_paiement_en_ligne_id, cle_de_rejeu) nuls égaux
- Contrôle : `echanges_interfaces_compte_de_stripe` : `compte_paiement_en_ligne_id IS NULL OR interface = 'paiement_en_ligne'` — seul un paiement en ligne a un compte
- Contrôle : `echanges_interfaces_contenu_de_son_sens` : `(sens = 'envoi') = (contenu_envoye IS NOT NULL) AND (sens = 'envoi' OR reponse IS NOT NULL) AND (statut <> 'gardee' OR sens = 'reception')` — un envoi a son contenu, une réception son message
- Contrôle : `echanges_interfaces_terme_apres` : `expire_le > survenu_le` — la conservation suit l'échange
- Index : (societe_id, interface, survenu_le DESC, id DESC) — journal des échanges d'un service, le dernier d'abord
- Index : (societe_id, survenu_le) où `statut IN ('a_traiter', 'en_erreur')` — tâche qui traite une notification reçue et rejoue un échange en erreur
- Index : (societe_id, survenu_le DESC, id DESC) où `statut = 'gardee'` — « À faire » du propriétaire : notification d'un établissement fermé
- Index : (societe_id, expire_le) — tâche qui supprime par paquets les échanges arrivés à leur terme
- Figé : toujours : interface, sens, type, compte_paiement_en_ligne_id, cle_de_rejeu, survenu_le, contenu_envoye — un échange ne se réécrit pas
- Déclencheur : `echanges_interfaces_20_terme` : refuse la suppression avant son terme, et tout terme avancé
