---
paths:
  - "app/Domain/Paie/**"
  - "app/Filament/Cabinet/**/Dossier/PaieEtDsn*"
  - "app/Filament/Societe/**/Remunerations*"
  - "tests/Feature/Paie/**"
  - "tests/**/Remunerations*"
---

# Paie d’un dossier

Paie d'un dossier : pièces de paie de chaque mois et de chaque établissement employeur, qui dépose, écriture de paie au brouillard, variables par un échange « Paie », lecture côté société, conservation, jamais le numéro de sécurité sociale. Lu par l'onglet « Paie et DSN » du dossier et par « Rémunérations » de la société.

## Règles

### Autres missions du cabinet

- [MIS19] Paie (décision de Claude, option recommandée) : PILIQI ne calcule aucun bulletin et n'en remet aucun à un salarié ; la paie se fait dans le logiciel du cabinet, de l'expert-comptable ou du prestataire de la société, et sa remise aux salariés, papier ou électronique, reste à l'employeur (C. trav., L. 3243-2).
  - [MIS20] Pour chaque mois et chaque établissement employeur, un établissement de la société, la société garde sous « Paie » ses pièces de paie (bulletins en PDF, journal de paie, fichier de la DSN et son compte rendu), les montants de chaque salarié repris du journal de paie (nom, poste, brut, cotisations salariales, prélèvement à la source, net) et les totaux du dépôt (effectif, brut, cotisations salariales et patronales, prélèvement à la source, net), établis au dépôt depuis ces montants, gardés avec lui et jamais recalculés.
  - [MIS21] Déposent : le propriétaire, l'expert-comptable déclaré sous le partage « paie » et, sous ce partage, le gestionnaire de paie ou le signataire du cabinet lié ; l'un et l'autre comptable seulement pour un établissement que le lien ou la déclaration ouvre. Un dépôt du même mois et du même établissement remplace le précédent après la confirmation « Ce dépôt remplace celui du JJ/MM par [nom]. », le précédent restant lisible, marqué « Remplacé le JJ/MM/AAAA par [nom] » ; un dépôt du comptable se refuse après la fin du lien ou de la déclaration.
  - [MIS22] L'écriture de paie se saisit au brouillard depuis le journal de paie, sa pièce, jamais passée seule (voir « Comptabilité de la société », « Écritures »).
  - [MIS23] Les variables du mois se demandent et se reçoivent par un échange « Paie » (voir « Échanges entre le comptable et la société ») : par salarié, prime, heures supplémentaires, absences, entrée et sortie ; une absence n'y porte que sa nature utile à la paie (congés payés, maladie, accident du travail, autre) et ses dates, jamais un motif médical ni un certificat, sans champ libre de motif (« N'indiquez jamais le motif médical d'une absence ni ne joignez de certificat. ») (RGPD, art. 5, § 1, c, et 9).
  - [MIS24] Côté société, la paie se lit comme le dit « Comptes et équipe » ; l'expert-comptable déclaré la lit sous le partage « paie », pour les établissements de sa déclaration ; chaque ouverture d'un bulletin ou des montants d'un salarié s'inscrit au journal d'audit de la société (voir « E-mails, journal d'audit, téléchargements, fichiers reçus »).
  - [MIS25] Les pièces de paie se gardent dix ans, le double des bulletins jamais moins de cinq ans (voir « Conservation et effacements »).
  - [MIS26] PILIQI ne lit, n'extrait, n'affiche ni ne cherche jamais le numéro de sécurité sociale d'un salarié dans les pièces déposées ; l'export des pièces de paie d'un salarié nommé, pour répondre à sa demande, réunit ses bulletins, ses lignes du journal de paie et la liste des mois, jamais le fichier de la DSN, qui nomme les autres salariés, et se prépare comme le dit « Données personnelles » (décision de Claude).
