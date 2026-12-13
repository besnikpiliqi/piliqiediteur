# Partie 2 · Vérification de la société et journal d'audit

La vérification par courrier, les écarts avec le répertoire Sirene et le journal d'audit, chaîné par société et par établissement. Le journal inscrit aussi les écritures comptables, le livre de police et les consultations des données des salariés et des foyers fiscaux (S111) ; les échanges des interfaces vont dans un journal à part.

| Table | Niveau | État | Rôle |
| --- | --- | --- | --- |
| [`journal_audit`](journal_audit.md) | Société | à changer | EntreeAudit · BelongsToSociete |
| [`tetes_journal_audit`](tetes_journal_audit.md) | Société | existe | TeteJournalAudit, sans scope (verrou de chaîne, société explicite) |
| [`traces_audit`](traces_audit.md) | Société | à changer | TraceAudit · BelongsToSociete |
| [`verifications_societe`](verifications_societe.md) | Société | existe | VerificationSociete · BelongsToSociete |
| [`codes_confirmation`](codes_confirmation.md) | Société | à changer | l'unicité d'un code actif se limite à la société : (societe_id, motif) au lieu de (siren, motif), hors de la liste fermée (protocole, point 2) |
| [`pieces_verification`](pieces_verification.md) | Société | existe | PieceVerification · BelongsToSociete |
| [`ecarts_sirene`](ecarts_sirene.md) | Société | existe | EcartSirene · BelongsToSociete |
| [`changements_fin_exercice`](changements_fin_exercice.md) | Société | existe | ChangementFinExercice · BelongsToSociete |
| [`echanges_interfaces`](echanges_interfaces.md) | Société | nouvelle | Le journal à part des échanges avec chaque service extérieur, rejoué sans doublon. |
| [`fichiers_en_controle`](fichiers_en_controle.md) | Établissement | nouvelle | L'envoi d'un fichier de la pièce ou d'un document joint d'un achat ou d'un avoir fournisseur, de son dépôt à la fin de ses contrôles, dans une zone que personne ne lit ; refusé, le fichier s'efface aussitôt (étude de la partie 20). |
| [`fichiers_en_controle_societe`](fichiers_en_controle_societe.md) | Société | nouvelle | L'envoi d'un fichier de la pièce d'une charge ou d'un document de la fiche d'un fournisseur, de son dépôt à la fin de ses contrôles, dans une zone que personne ne lit ; refusé, le fichier s'efface aussitôt (étude de la partie 20). |
| [`demandes_personnes`](demandes_personnes.md) | Société | nouvelle | La demande d'une personne qui exerce ses droits, de la société, avec son échéance et sa réponse. |
| [`exports_personnes`](exports_personnes.md) | Société | nouvelle | L'export d'une personne, ou des pièces de paie d'un salarié, effacé au septième jour. |
| [`violations_signalees`](violations_signalees.md) | Société | nouvelle | L'avis d'une violation donné à la société, par étapes datées. |
| [`adresses_webhooks`](adresses_webhooks.md) | Société | nouvelle | L'adresse d'un outil qui reçoit, signés, les événements cochés ; ne se crée qu'avec l'accord de l'éditeur sur l'API. |
| [`envois_webhooks`](envois_webhooks.md) | Société | nouvelle | L'envoi d'un événement à une adresse, effacé trente jours après l'événement. |
| [`appels_api`](appels_api.md) | Société | nouvelle | Le journal des appels d'un jeton, effacé un an après chaque appel. |
