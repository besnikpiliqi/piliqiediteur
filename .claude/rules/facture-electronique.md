---
paths:
  - "app/**/Integrations/**"
  - "tests/Feature/Integrations/**"
  - "**/*{Pdp,EReporting,Ereporting,Transmission,FacturX,Facturx,Plateforme,Chorus}*"
  - "**/*{Pdp,EReporting,Ereporting,Transmission,FacturX,Facturx,Plateforme,Chorus}*/**"
---
# Facture électronique (SUPER PDP)

Décisions de l'éditeur : elles s'appliquent à tout le code ; une nouvelle décision de ce thème s'ajoute ici, courte et claire, sans la discussion qui l'a amenée.

## Décisions de l'éditeur

- Facture électronique (SUPER PDP) : une société émet et reçoit par SUPER PDP ; chaque société a une seule connexion, faite par son propriétaire, à l'entreprise SUPER PDP de son SIREN, et chaque établissement son adresse de réception (SIREN_SIRET).
  - Le cabinet peut recevoir, pour ses dossiers non liés, les factures d'une ou de plusieurs autres plateformes agréées (UBL, CII, Factur-X).
  - Attribution d'une facture reçue :
    - elle est attribuée automatiquement à l'établissement que désignent avec certitude son SIRET destinataire, son adresse électronique de facturation ou le code de routage de l'établissement ; l'adresse physique et les références de l'établissement ne servent qu'à proposer une correspondance ;
    - seule une facture dont le destinataire exact est incertain ou dont les informations se contredisent entre dans la liste « À attribuer » de la société, dont le propriétaire et les administrateurs autorisés sont alertés ;
    - chaque établissement ne voit que les factures qui lui sont attribuées, une facture n'est jamais importée dans deux établissements, et chaque attribution ou correction est journalisée ;
    - refuser ou contester une facture reçue : au propriétaire et aux administrateurs autorisés.
  - Import d'une facture reçue :
    - seule une facture reçue de marchandises, dans une société qui a des articles, s'importe en brouillon de facture d'achat : l'entrée en stock reste une validation manuelle, un produit inconnu est créé, les cas non gérés (quantités décimales, unités de poids ou de volume, remises de pied de facture) passent en saisie manuelle ; un fournisseur est reconnu par son SIRET parmi les fournisseurs de la société ;
    - ce brouillon prend ses totaux (HT, TVA et TTC de chaque taux) de la facture, sans les proposer ni les laisser changer, même quand ses lignes se saisissent à la main ;
    - une facture reçue de frais (loyer, énergie, honoraires…), et toute facture reçue par une société de services, ne crée jamais de produit ni d'entrée en stock : elle reste une facture reçue, à consulter, refuser ou contester, puis à comptabiliser à l'étape 5.
  - Encaissement des services :
    - le statut « encaissée » d'une facture de services part à chaque paiement, avec le montant et la date, sauf option pour les débits ;
    - les paiements de particuliers pour des services, sans option pour les débits, se déclarent dans l'e-reporting des paiements, agrégés par jour d'encaissement : le montant encaissé TTC, ventilé par taux de TVA (une réparation de 60,00 € TTC à 20 % se déclare 60,00 € au taux de 20 %) ;
    - d'une vente qui mêle biens et services, seule la part des services se déclare ;
    - un paiement partiel se répartit entre les taux de service au prorata des TTC du document d'origine, restant après un avoir, en parts calculées en cumul dans l'ordre des taux, arrondies chacune au centime le plus proche (un demi-centime au centime supérieur), leur somme égalant le paiement ; l'encaissement qui solde le document prend, pour chaque taux, ce qui reste de son TTC de services, comme sa TVA (voir « Charges et TVA ») ;
    - un crédit d'avoir utilisé compte comme un paiement ;
    - le crédit d'un avoir qui s'impute sur ce qui reste dû du document qu'il corrige en réduit le TTC restant le jour de son émission, et ce que le document a encaissé s'y répartit de nouveau (une réparation de 60,00 € et un article de 40,00 € dont 30,00 € sont reçus : l'article rendu déclare 12,00 € de plus pour la réparation, la réparation annulée en déduit 18,00 €) ;
    - quand le crédit d'un avoir qui annule une prestation déjà payée reste au client puis règle une autre vente, la part de service annulée se déduit, au taux de la ligne corrigée, des encaissements du jour de cette utilisation ;
    - une vente émise sous l'option pour les débits, que son émetteur figé garde, ne déclare aucun paiement de services, quoi que la société choisisse ensuite ;
    - une prestation de services réglée par un crédit d'avoir compte comme encaissée à la date où ce crédit est utilisé, sauf l'imputation d'un avoir de régularisation ;
    - pour les ventes de PILIQI, la répartition entre les taux de chaque encaissement de services, calculée ainsi pour tout client, professionnel compris, et gardée à chaque encaissement et à chaque avoir qui la change, est la seule base de la TVA sur les encaissements : la TVA à payer et la CA3 du cabinet la reprennent, et le lettrage du cabinet ne sert qu'aux ventes faites hors de PILIQI.
  - Acomptes : une facture d'acompte se transmet comme toute facture ; l'acompte d'un bien vendu à un particulier entre dans les données de transaction du jour de son encaissement, et sa vente finale n'y déclare que ce qui reste après ses acomptes ; celui d'un service entre dans les données de paiement.
  - Les factures aux clients publics et aux professionnels non assujettis restent hors plateforme, avec un message. Une vente à un professionnel non assujetti entre dans l'e-reporting du jour, comme une vente à un particulier ; le message d'une facture à un client public dit de la déposer sur Chorus Pro.
  - Le crédit d'avoir compte dans le montant déjà payé (« dont X € imputés de l'avoir N »).
  - Une vente à 0 % se transmet avec la catégorie de son motif :
    - l'export hors UE et la livraison vers un DOM en G (VATEX-EU-G) ;
    - la livraison intracommunautaire en K (VATEX-EU-IC) ;
    - la prestation à un professionnel hors UE en O (VATEX-EU-O, avec le n° de TVA de la société, que l'e-reporting international exige, règle G2.33, et « TVA non applicable, art. L. 211-92 du CIBS ») ;
    - la vente en franchise en base en E (VATEX-FR-FRANCHISE et « TVA non applicable, article L. 233-3 du CIBS ») ;
    - une nature dont le motif n'a pas encore de code dans PILIQI n'est pas transmise avant l'étape 2, qui le code.
  - Une ligne sur la marge se transmet sans TVA, avec la mention « Régime particulier – Biens d'occasion » ; dans l'e-reporting des ventes aux particuliers, sa marge va dans la catégorie « TVA sur la marge », par jour et par taux, avec son HT et sa TVA. Les codes de cette catégorie et de la facture se relisent dans les spécifications externes avant d'être codés.
  - Le code de date d'exigibilité de la TVA n'est envoyé que pour une société qui a opté pour les débits : sur ses factures électroniques qui contiennent un service (BT-8 = 3, sans note BT-22) et sur ses lignes TPS1 de l'e-reporting des ventes aux particuliers. Il est toujours envoyé dans l'e-reporting B2B international (3, 35 ou 432, ou 5, 29 et 72 en liste CII) et omis partout ailleurs.
  - Les ventes aux particuliers sont déclarées par clôture journalière ayant des opérations, suivies jusqu'à l'accusé de réception, journées manquées rattrapées. Les factures émises avant la connexion se transmettent par un bouton, sans rattrapage des clôtures antérieures.
  - Une facture rejetée est redéposée sous le même numéro en ne corrigeant que les données de transmission ajoutées hors du document signé ; une erreur dans le document lui-même se corrige par un avoir et une nouvelle facture.
  - Une transmission interrompue par une panne se reprend d'elle-même, sous la même référence de dépôt, sans jamais déposer deux fois la même facture. Elle ne s'affiche « rejetée » que sur un rejet de la plateforme ; après la dernière tentative automatique elle est marquée « non transmise : incident technique », PILIQI la relançant chaque heure ; le propriétaire et les administrateurs autorisés (case « suivre la plateforme agréée ») en sont prévenus et peuvent la relancer.
