# Partie 9 · Facture électronique

Chaque société a une seule connexion à SUPER PDP, faite par son propriétaire, et chaque établissement son adresse de réception (SIREN_SIRET). Une société émet et reçoit par SUPER PDP ; le cabinet peut recevoir, pour ses dossiers non liés, les factures d'autres plateformes agréées (S90), dans pieces_dossier. Un brouillon d'achat importé d'une facture électronique prend ses totaux de la facture (S91). L'e-reporting des ventes aux particuliers part par clôture journalière, suivi dans transmissions_pdp.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`connexions_pdp`](connexions_pdp.md) | Société | à changer | une connexion par société, faite par son propriétaire, au lieu d'un mandat par établissement (règle de la facture électronique) ; les adresses de réception passent dans adresses_reception_pdp |
| [`adresses_reception_pdp`](adresses_reception_pdp.md) | Établissement | nouvelle | L'adresse de réception d'un établissement chez SUPER PDP, rattachée à la connexion de la société. |
| [`transmissions_pdp`](transmissions_pdp.md) | Établissement | à changer | l'unicité de l'identifiant donné par la plateforme se limite à l'établissement (protocole, point 2) ; unique (etablissement_id, id) pour ses événements |
| [`evenements_transmission_pdp`](evenements_transmission_pdp.md) | Dérivée | existe | EvenementTransmissionPdp, sans scope (lu par sa transmission) |
