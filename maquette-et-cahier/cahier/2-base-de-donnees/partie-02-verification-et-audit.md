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
| [`adresses_webhooks`](adresses_webhooks.md) | Société | nouvelle | Une adresse HTTPS d'un outil choisi par la société qui reçoit, signés, les événements cochés de sa portée (la société, ou un établissement). |
| [`envois_webhooks`](envois_webhooks.md) | Société | nouvelle | L'envoi d'un événement à une adresse abonnée : une fois par événement et par abonnement, retenté après un échec, effacé à la fin de sa conservation. |
| [`connexions_integrations`](connexions_integrations.md) | Société | nouvelle | Un outil extérieur (outil comptable, outil du client) branché sur une portée de la société : il lit par un jeton de l'API v1 et reçoit les événements par un abonnement aux webhooks. |
| [`operateurs_editeur`](operateurs_editeur.md) | Site (globale) | nouvelle | Les opérateurs de l'éditeur : des comptes distincts de ceux des sociétés, chacun avec son secret personnel et sa double authentification ; ils seuls ouvrent l'espace de l'éditeur. |
| [`journal_editeur`](journal_editeur.md) | Site (globale) | nouvelle | Le journal des actes des opérateurs de l'éditeur (connexion, procédure, accès aux données d'un établissement, suspension) ; chaque acte sur une société s'inscrit aussi au journal d'audit de cette société, origine « éditeur ». |
| [`ouvertures_editeur`](ouvertures_editeur.md) | Établissement | nouvelle | Un accès d'un opérateur de l'éditeur aux données d'un établissement : demandé par le propriétaire, ou pour un incident ou une réquisition, motivé, borné dans le temps, visible du propriétaire ; aucune lecture de l'éditeur sans un accès ouvert. |
| [`recuperations_propriete`](recuperations_propriete.md) | Société | nouvelle | La procédure de l'éditeur qui rend le compte du propriétaire à son titulaire ou transfère la propriété de force : justificatif, code reçu par courrier recommandé à l'adresse officielle du siège, délai d'opposition de 7 jours, deux opérateurs. |
| [`journaux_systeme`](journaux_systeme.md) | Site (globale) | nouvelle | Les comptes rendus du système que lit l'éditeur : vérification de l'isolation et de l'intégrité de chaque nuit, caisse:verifier, planificateur, files d'attente ; sans donnée personnelle, effacés au bout d'un an. |
