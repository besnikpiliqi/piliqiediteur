# Envoi de la TVA, de la liasse et de leur paiement aux impôts depuis PILIQI

État : recherche faite le 26/12/2026, rien à coder. PILIQI prépare, la société ou son comptable dépose. Le travail commence quand l'éditeur a choisi un service et le demande.

## Comment cela marche

- Aucun logiciel n'envoie directement à la DGFiP : seul un partenaire EDI habilité envoie les fichiers (TVA, liasse, paiement).
- Le logiciel remet les chiffres au partenaire (API REST ou fichier XML). Le partenaire les met au format de l'administration, les envoie sous son propre agrément, puis rend l'accusé ou le rejet.
- Le paiement de la TVA part avec la déclaration, jamais seul : prélèvement SEPA interentreprises sur un compte que la société a enregistré.
- Devenir soi-même partenaire EDI est possible : convention avec la DGFiP, accréditation technique, attestation de conformité du logiciel, mises à jour de chaque année. Écarté : long et coûteux pour un petit éditeur ; un partenaire suffit.

## Les deux services lus (prix publics du 26/12/2026)

| Service | Ce qu'il envoie | Branchement | Prix affiché |
| --- | --- | --- | --- |
| ASPOne | Liasse, TVA, acomptes et solde de l'impôt sur les sociétés, autres taxes | API REST ou fichier XML | 249 € HT par an pour la première société, puis 6 € HT par an chacune (formule Premium) ; 100 sociétés : 843 € HT par an |
| Teledec | Liasse, TVA | API REST, dont « marque blanche » | 59 € HT par an la TVA, 99 € ou 149 € HT la liasse pour une société seule ; prix d'un éditeur sur demande |

## Ce qu'il faut faire

1. L'éditeur écrit aux deux services (message plus bas).
2. Comparer les réponses et choisir un seul service.
3. L'éditeur signe le contrat au nom de l'entreprise PILIQI, avec l'accord de sous-traitance des données.
4. Écrire les règles, dessiner les écrans, les faire accepter.
5. Coder l'envoi, essayer chaque formulaire sur l'environnement d'essai du service, puis ouvrir.
6. Chaque société, une fois : espace professionnel sur impots.gouv.fr et compte bancaire de paiement enregistré, accessible au prélèvement SEPA interentreprises ; accord donné dans PILIQI pour l'envoi.

## Ce qu'il faut vérifier avec le service choisi

- Le mandat bancaire que la société signe pour sa banque : les guides lus sur impots.gouv.fr datent de 2015 à 2022, et le site était en maintenance le 26/12/2026.
- Qui peut envoyer pour la société : elle-même, son cabinet, son expert-comptable déclaré.
- La demande de remboursement d'un crédit de TVA (formulaire n° 3519, envoyé avec la déclaration, règle PRR34), les acomptes et le solde de l'impôt sur les sociétés, les départements d'outre-mer.
- L'environnement d'essai, l'accusé rendu et son délai, l'hébergement des données, la mise à jour des formulaires chaque année.

## Message à envoyer

> Bonjour,
>
> Je crée un logiciel de gestion et de comptabilité en ligne pour des entreprises françaises. Je voudrais que mes clients envoient depuis le logiciel leur déclaration de TVA, leur liasse fiscale, et le paiement de la TVA et de l'impôt sur les sociétés.
>
> Pouvez-vous me dire :
> 1. si votre service se branche à mon logiciel par une API, avec un environnement d'essai ;
> 2. quelles déclarations et quels paiements il envoie, et s'il envoie aussi la demande de remboursement d'un crédit de TVA (formulaire n° 3519) ;
> 3. votre prix pour un éditeur, avec 100, 1 000 et 5 000 entreprises ;
> 4. ce que chaque entreprise doit signer ou faire une première fois ;
> 5. comment l'accusé ou le rejet des impôts revient dans mon logiciel ;
> 6. où sont hébergées les données.
>
> Merci d'avance.

## Règles à revoir ce jour-là

CCB22, DTV29, DTV30, INS62, PRO39. Le site annonce la télétransmission de la TVA par un cabinet lié (SP2, SP6, SP13) : elle demande le même service.

Sources : impots.gouv.fr (« Qui sont les partenaires EDI », « Comment devenir partenaire EDI », « L'attestation de conformité des logiciels EDI », guide EDI-TVA 2022), pages publiques d'ASPOne et de Teledec.
