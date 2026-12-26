## Modifications apportées sur les XSD entre les versions publiées dans les spécifications externes v3.2 du PPF (30/04/2026) et les versions publiées en v3.3 des spécifications externes (30/10/2026)

### XSD E-invoicing

* Aucun changement

### XSD E-Reporting

transaction.xsd :

* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Seller/PostalAddress (TG-13)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Buyer (TG-14)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Buyer/CompanyId (TT-36)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Buyer/PostalAddress (TG-15)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/AllowanceCharge/Amount (TT-45 et TT-48)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/AllowanceCharge/TaxCategoryCode (TT-46 et TT-49)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/MonetaryTotal/TaxExclusiveAmount (TT-51)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/TaxSubTotal/TaxCategory/Code (TT-56)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/BilledQuantity (TT-62)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/BilledQuantity/@UnitCode (TT-63)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/Price (TG-28)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/Price/PriceAmount (TT-69)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/Price/AllowanceChargeBaseAmount (TT-71)
* Modification de la cardinalité 0..1 --> 1..1 de Report/TransactionsReport/Invoice/Line/Product (TG-30)

### XSD Annuaire

* Aucun changement

########################################################################################################################################################################################################
## Modifications apportées sur les XSD entre les versions publiées dans les spécifications externes v3.1 du PPF (30/10/2025) et les versions publiées en v3.2 des spécifications externes (30/04/2026)

### XSD E-invoicing

F1BASE_CrossIndustryInvoice_ReusableAggregateBusinessInformationEntity_100pD22B : 

* Mise en commentaire des éléments /rsm:CrossIndustryInvoice/rsm:SupplyChainTradeTransaction/ram:IncludedSupplyChainTradeLineItem (BG-25)

### XSD E-Reporting

ereporting.xsd :

* Suppression de l'attribut xmlns:ereporting

### XSD Annuaire

* Aucun changement


########################################################################################################################################################################################################
## Modifications apportées sur les XSD entre les versions publiées dans les spécifications externes v3.0 du PPF (18/12/2024) et les versions publiées en v3.1 des spécifications externes (30/10/2025)

### XSD E-invoicing

F1BASE_UBL-CommonAggregateComponents-2.1.xsd :

* mise en commentaire de l'élément /cac:BillingReference/cac:InvoiceDocumentReference/cbc:IssueDate (BT-26) qui appartient au profil FULL (trajectoire cible)
* activation des éléments /cac:Delivery/cac:DeliveryLocation/cac:Address (BG-15) et /cac:Delivery/cac:DeliveryLocation/cac:Address/cac:Country/cbc:IdentificationCode (BT-80)

F1BASE_CrossIndustryInvoice_ReusableAggregateBusinessInformationEntity_100pD22B.xsd :

* activation des éléments /rsm:CrossIndustryInvoice/rsm:SupplyChainTradeTransaction/ram:ApplicableHeaderTradeDelivery/ram:ShipToTradeParty/ram:PostalTradeAddress (BG-15) et /rsm:CrossIndustryInvoice/rsm:SupplyChainTradeTransaction/ram:ApplicableHeaderTradeDelivery/ram:ShipToTradeParty/ram:PostalTradeAddress/ram:CountryID (BT-80)


### XSD E-Reporting

transaction.xsd :

* Modification de la cardinalité de TransactionsCount (TT-85) 1..1 --> 0..1

report.xsd :

* Suppression des éléments /ReportDocument/References (TG-2), /ReportDocument/References/ReportId (TT-5) et /ReportDocument/References/ReportId/@schemeId (TT-6)


### XSD Annuaire

Annuaire_Commun.xsd :

* Modification de la cardinalité DateFinEffective (DT-7-3-3) 1..1 --> 0..1
* Modification du type de la donnée attendue dans tous les blocs IdInstance string --> integer
* Ajout de la balise Diffusible dans les blocs UniteLegale (DT-3-6) et Etablissement (DT-4-14)
* Modification de la cardinalité DateFinImmatriculation (DT-6-10) 1..1 --> 0..1
########################################################################################################################################################################################################
