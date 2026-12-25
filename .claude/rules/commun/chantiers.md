---
paths:
  - "**/*{Chantier,Situation,Certification,AttestationAssurance,Avenant}*"
  - "**/*{Chantier,Situation,Certification,AttestationAssurance,Avenant}*/**"
---

# Chantiers

Chantiers : avoir sur une situation, mention de certification du taux réduit ou intermédiaire, attestation d’assurance décennale jointe aux documents ; suit les chantiers, les retenues, les devis, les factures, les avoirs, les attestations d’assurance et l’identité de la société.

## Règles

### Hébergement, chantiers et location

- Chantiers (établissement « Chantiers ») (HCL65) :
  - [HCL68] Un avoir sur une situation imprime, pour chaque ligne qu'il corrige, l'avancement cumulé auquel il la ramène.
  - [HCL74] Un avoir sur une situation dit, pour chaque ligne qu'il corrige, l'avancement cumulé auquel il la ramène ; le TTC de l'avoir d'une ligne est le TTC déjà facturé de cette ligne moins arrondi(TTC de sa ligne du devis × l'avancement ramené), au centime le plus proche (un demi-centime exact au centime supérieur) ; l'avancement d'une ligne est celui de son dernier document, situation ou avoir, et une situation ne descend jamais sous lui (ligne de 20 000,00 € TTC à 10 %, situation n° 1 facturée à 80 %, 16 000,00 €, au lieu de 60 % : l'avoir de 4 000,00 € la ramène à 60 % ; la situation n° 2 à 70 % facture 14 000,00 € − 12 000,00 € = 2 000,00 €).
  - [HCL80] Mention de certification (décision de Claude) :
    - [HCL81] Ses textes, mot pour mot, sont les modèles du BOI-LETTRE-000280, tenus au référentiel du site avec leur référence et leur date (voir « Outillage », « Référentiels du site ») : celui du devis sur un devis, celui de la facture sur une facture sans devis certifié, pour le taux de 10 % ou de 5,5 % de ses lignes, dans leur version en vigueur à la date du devis, ou de cette facture.
    - [HCL82] Un document qui porte les deux taux imprime les deux mentions, ses lignes rangées par taux, la part de chaque taux distincte (BOI-TVA-LIQ-30-20-90-40, § 120).
    - [HCL83] Sur un devis, la mention porte le nom tapé par le client à l'acceptation en ligne, ou une ligne à remplir pour un devis signé sur papier ; la facture née de ce devis imprime « Certification du client portée sur le devis n° … accepté le … ».
    - [HCL84] Un acompte d'un devis qui porte la certification prend le taux réduit (§ 70).
    - [HCL85] Une facture émise au taux normal faute de certification se corrige, quand le client certifie ensuite de bonne foi, par un avoir et une nouvelle facture au taux réduit qui porte la certification (§ 230).
    - [HCL86] Une facture de sous-traitance autoliquidée ne porte ni taux ni mention ; l'aide dit que le taux de 10 % ne vaut pas pour un sous-traitant (§ 20).
    - [HCL87] Sans certification, le taux réduit reste permis dans trois cas, chacun avec sa mention, tenue au référentiel du site (décision de Claude, option recommandée) :
      - [HCL88] une facture de réparation ou d'entretien de moins de 1 000,00 € TTC, dont chaque service porte la case « Réparation ou entretien » : elle imprime le nom et l'adresse du client et de l'immeuble, la nature des travaux et « Immeuble achevé depuis plus de deux ans » (§ 90) ; à 1 000,00 € TTC ou plus sans certification, le taux normal revient ;
      - [HCL89] des travaux d'urgence, case « Travaux d'urgence » de la facture : elle imprime la mention du prestataire (§ 170), au taux de 10 % seulement ;
      - [HCL90] un client qui a remis son attestation annuelle d'opérateur, gardée sur sa fiche avec son année et son fichier : un document de l'année qu'elle couvre se passe de la mention (§ 105).
  - [HCL91] Attestation d'assurance décennale (décision de Claude) :
    - [HCL92] La société dépose ses attestations d'assurance (assureur, numéro du contrat, période de validité, activités couvertes, couverture géographique, PDF) ; chaque établissement « Chantiers » désigne celles qui le couvrent, et son panneau ne montre que l'attestation qui le couvre (voir « Isolation des sociétés et des établissements, lectures permises hors portée »).
    - [HCL93] Un devis ou une facture qui porte une ligne « Travaux soumis à l'assurance décennale » (voir « Clients, produits, fournisseurs ») joint l'attestation (code des assurances, L. 243-2) : son PDF s'achève par elle, l'e-mail qui l'envoie la joint, et sa facture électronique la porte en pièce jointe, format relu au lot qui la code.
      - [HCL94] Si SUPER PDP refuse la pièce jointe, l'assureur, le numéro du contrat et la période de validité de l'attestation s'écrivent dans la note de la facture électronique, ce qui se vérifie sur son bac à sable et dans la norme XP Z12-014 avant le lot qui la code (décision de Claude).
    - [HCL95] L'attestation jointe est celle en vigueur à l'émission pour un devis, à l'ouverture du chantier pour une situation (la garantie couvre les chantiers ouverts pendant sa validité, A. 243-3), à la date de la prestation pour une autre facture ; sans elle, l'émission et l'envoi sont refusés : « Déposez l'attestation d'assurance décennale en vigueur au JJ/MM/AAAA : la loi impose de la joindre à ce document (code des assurances, L. 243-2). »

### Lois à relire avant leur lot · L32 · Chantiers

- [LOI106] **S031** · Code des assurances, L. 243-2 et A. 243-3 : attestation d'assurance décennale jointe au devis et à la facture, garantie des chantiers ouverts pendant sa validité. Règles : « Hébergement, chantiers et location », « Un devis ou une facture qui porte » et « L'attestation jointe est celle en vigueur ».
