# Questions qui attendent l'éditeur

Aucune réponse n'est obligatoire : ce qui s'applique est dans les règles (`.claude/rules/`), citées ici par leur numéro. Une réponse s'écrit dans la règle, puis partout où elle compte, et sa ligne s'efface d'ici.

## 1. Page « Vos avis sur PILIQI »

https://claude.ai/artifact/3RyWVBgHGrwfFJKzStQzTX : quinze questions en mots simples, avec un exemple chiffré, deux ou trois choix numérotés et une remarque ; le choix 1 est toujours le conseil de Claude. Réponses dans ses collections `choix` (champ `n`) et `remarques` (champ `t`), ou dans la conversation (« B1 : 2 », « 1 partout »).

| N° | Ce qu'elle demande | Ce qui s'applique en attendant | Règle |
| --- | --- | --- | --- |
| A1 | Qui répond aux questions des clients : Claude avec un bouton vers une personne, Claude seul, une personne seule | Une personne (3) | — |
| A2 | L'assistance est-elle comprise dans l'abonnement | Rien n'est dit sur le site | — |
| A3 | Une page « Anciennes factures » pour les PDF d'avant PILIQI (sur la page, 1 = la page, 2 = rien ; dans le fil 44666837 du site public, 1 = rien, 2 = la page) | Elles n'entrent pas dans PILIQI | — |
| B1 | Un chèque d'acompte refusé après la facture finale | La facture ne change pas, la part redevient due sur le reçu d'acompte (1) | PAI53 |
| B2 | Un abonnement payé deux fois | L'excédent paie la facture suivante, ou se rembourse s'il n'en vient plus (1) | ABO61 |
| B3 | Un centime d'écart sur des honoraires fixés hors taxe | Accepté : un seul calcul pour toutes les ventes (1) | PRO41 |
| C1 | Une dernière facture du cabinet après la fin du lien | Aucune facture après la fin du lien (2) | PRO42 |
| C2 | Facturer un client lié avant la signature de la lettre de mission | Permis à la main ; « Honoraires à facturer » et la provision attendent la signature (1) | CBS20 |
| C3 | Le foyer fiscal d'un dirigeant dans le dossier d'un client lié | Gardé, jamais lu par la société (1) | EQC59, CEQ70 |
| C4 | La clôture par le propriétaire avant la fin de la révision du cabinet | Permise (1) | MET54 |
| D1 | Un responsable coche les autorisations de ses vendeurs et observateurs | Oui, jamais au-delà des siennes (1) | CEQ54, CEQ74 |
| D2 | L'annulation, par deux opérateurs, d'une cession enregistrée par erreur (Q25.10) | La cession est définitive (2) ; écran marqué « Question ouverte » | ADM14, ADM30 |
| E1 | La plateforme agréée des factures d'abonnement de l'éditeur (Q24.5) | Le code de l'abonnement attend l'accord écrit | ABO19, OUT28 |
| E2 | Un outil extérieur qui surveille seulement que PILIQI répond (Q25.7) | Aucun outil extérieur (2) | OUT29, ADM14 |
| F1 | Six petites fenêtres : ajouter, changer de rôle ou retirer un membre d'un foyer fiscal (N18.7), réintégrer ou réactiver un compte (E21.2), retirer une clé de sécurité (N26.21) | Elles n'entrent pas dans la maquette avant l'accord | MIS46, CEQ75, CEQ86, ADM25 |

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
