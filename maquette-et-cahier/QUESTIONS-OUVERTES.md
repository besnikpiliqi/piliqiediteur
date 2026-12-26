# Questions qui attendent l'éditeur

Aucune réponse n'est obligatoire : ce qui s'applique est dans les règles (`.claude/rules/`), citées ici par leur numéro. Une réponse s'écrit dans la règle, puis partout où elle compte, et sa ligne s'efface d'ici.

## 1. Page « Vos avis sur PILIQI »

https://claude.ai/artifact/3RyWVBgHGrwfFJKzStQzTX : neuf questions en mots simples, avec un exemple, deux ou trois choix numérotés et une remarque ; le choix 1 est toujours le conseil de Claude. Réponses dans ses collections `choix` (champ `n`) et `remarques` (champ `t`), ou dans la conversation (« G1 : 2 », « 1 partout »).

| N° | Ce qu'elle demande | Ce qui s'applique en attendant | Règle |
| --- | --- | --- | --- |
| A1 | Qui répond aux questions des clients : Claude avec un bouton vers une personne, Claude seul, une personne seule | Une personne (3) | — |
| A2 | L'assistance est-elle comprise dans l'abonnement | Rien n'est dit sur le site | — |
| G1 | Une aide complète dans l'espace comptable | La page publique « Aide et contact » (2) | ECR75 |
| G2 | Une autorisation « Tenir la comptabilité » pour un compte de la société | Le propriétaire et l'expert-comptable seuls (2) | CPT19 |
| G3 | Le détail des comptes et les soldes intermédiaires de gestion en PDF, sans comptable | Le bilan, le compte de résultat et l'annexe (2) | CCB14 |
| G4 | La liasse envoyée aux impôts par PILIQI | Préparée par PILIQI, déposée par la société ou son comptable (1) | CCB22, DTV30, PRO39 |
| G5 | Les pourboires à la caisse | Pas de pourboire (1) | CAC30 |
| G6 | Une note d'honoraires au nom d'un patient | Jamais l'identité d'un patient (1) | DPE46 |
| G7 | Retirer `en-cours/site-public/SP12-etat-du-service.html` et ses images, `cahier/9-site-public/idees-des-pages.md` et `.json` | Ils restent (2) | — |

Page « Quinze écrans à accepter », https://claude.ai/artifact/3yMmDQ3w4GGbdPdwap8mTq : dix fenêtres de la comptabilité et des honoraires, cinq écrans des membres du comptable déclaré (EQC79 à EQC84). Leurs pages attendent hors de la maquette, dans la copie de travail `integration-29/essai/`.

## 2. Petits points, hors de la page

| N° | Ce qu'elle demande | Ce qui s'applique en attendant |
| --- | --- | --- |
| C19.12 | À la cession, remettre au propriétaire l'état du stock du jour et les chiffres d'affaires mensuels depuis la dernière clôture | Seule la valeur du stock sorti est remise (SOC107) ; l'écran C19.12 montre les deux documents |
| Q26.6 | Les deux menus de l'espace de la société | Ils restent |
| Q26.9 | Le libellé d'un code d'activité qui porte un mot que le vocabulaire écarte | Le libellé officiel, entre guillemets |
| Q26.10 | Un nombre sur la cloche | Aucun menu n'affiche de nombre (TDB32) ; le code n'en met pas sur la cloche sans réponse |
| QW15-19 | L'eau : un bien ou un service | Un bien (décision de l'éditeur) |

Les autres questions des études (QW28, QW29, QW30-6 à QW30-8, QW30-12, E3, E4, W29g-C16 à C19, QCAB) suivent l'option écrite dans les règles ; elles n'ont pas été montrées à l'éditeur sur cette page.

## 3. Services extérieurs qui restent hors de PILIQI

Signature électronique eIDAS (Q23.7), agrégateur bancaire (Q23.6), réception d'e-mails (Q23.9), authentification unique (Q23.10), plateformes agréées autres que SUPER PDP (Q23.11) : simulés seulement dans la maquette, sans aucun code tant que l'éditeur ne les accepte pas (OUT28). Le dépôt d'une DSN se note dans PILIQI et se fait sur net-entreprises.fr (Q18.2).

## 4. Points réservés à un professionnel

`cahier/4-a-faire-verifier-par-un-professionnel.md` : chaque point y porte sa règle, sa question et son motif.
