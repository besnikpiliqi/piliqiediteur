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
