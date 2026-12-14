# Partie 13 · cabinets, équipe du cabinet et lien avec le client

Images (pas de code) des écrans de la partie 13 de la maquette de PILIQI. Ouvrir `index.html` : 66 écrans, chacun en clair et en sombre, à 1 280 px et à 390 px (264 images WebP sans perte, facteur 2), plus 67 images « Tel qu'il est » (134 images, clair seulement). Chaque écran existe aussi en page HTML autonome (`<nom>.html`), sans script ni appel extérieur. Le tout est dans ce dossier ; rien n'a été modifié ailleurs, rien n'est commité.

Les règles de la partie 13 installées le 13/12/2026 (commit 2e1afefb : `cabinets.md`, `equipe-du-cabinet.md`, `isolation-cabinets.md`, `connexion-et-securite.md` l. 34, `inscription-et-verification.md` l. 58, `declaration-de-tva.md` l. 28 et 29) priment sur l'étude ; les pages les suivent, et chaque ligne « Ajout » de la bande dit sa règle (fichier et ligne).

## Les quatre groupes

| Groupe | Pages | Images |
|---|---|---|
| Écrans du cabinet modernisés (R13.1 à R13.6), style du module 2d | 26 | 104 |
| Ajouts aux écrans existants (E13.1 = 099, E13.2 = 103), écran gardé, ajouts en liseré « Ajout » | 9 | 36 |
| Corrections proposées (F13.16, F13.17, F13.19), écran gardé, cadre « Correction proposée » | 4 | 16 |
| Écrans nouveaux (N13.1 à N13.4 et Q13.4), marque « Nouvel écran » | 27 | 108 |

Chaque page porte une bande d'annotation : la marque, puis une ligne par changement (« Changé · », « Ajout · », « Retiré · » avec la raison : défaut F13.n, règle, question), « F13.n · », « D1 · » à « D4 · », « Q13.n, recommandation appliquée (a) · ».

## Notes qui valent pour toutes les pages (dites ici une seule fois)

- D1 à D4 : décisions du cahier 4 (D1 qualité non vérifiée par PILIQI ; D2 la télétransmission passe par un partenaire EDI externe ; D3 ce que chacun garde à la fin d'un lien ; D4 PILIQI sous-traitant). La bande ne les redit que là où elles changent l'écran ; renvoi au cahier 4.
- Les écrans du cabinet sont modernisés dans le style de `images-module-2d/` avec toutes leurs fonctionnalités ; les écrans 099 et 103 de l'espace de la société ne sont pas modernisés (décision de l'éditeur).
- Non dessiné sur toutes les pages : le bandeau « Écran proposé par le cahier des charges » et la note « Qui regarde » de la démonstration (ils ne se codent pas) ; les bulles « i » sont fermées ; aucune bulle d'aide ouverte.
- Données fictives, ancrées au vendredi 03/12/2027, version des règles 2027.4. Cabinet Exemple (SIREN 009 900 119). Tous les SIREN passent la clé de Luhn.
- « Tel qu'il est » : l'écran existant rendu par la maquette actuelle (gelée), tel quel, clair seulement, 1 280 px et 390 px, sans bande ; nommé `depart-<page>-clair-<1280|390>.webp`, la seconde image d'une page qui touche deux écrans se termine par `-b`. Les deux largeurs sont rendues depuis la maquette actuelle gelée (écran vivant), et non recadrées d'une image acceptée. Ces images gardent les défauts de contraste de la maquette actuelle.
- Contrôles faits sur chaque page, aux 4 variantes : aucun appel extérieur, aucun script, aucun « magasin », Inter chargée, pas de défilement latéral à 390 px, pas de page de plus de 8 190 px à 390 px, texte non coupé, contrastes mesurés. Seules alertes restantes : les écrans 099/103 existants gardés tels quels (bouton « Enregistrer », bouton « Déclarer un autre expert-comptable », pastille « proposé » : contraste 3,6 à 3,8 au lieu de 4,5, défaut de la maquette actuelle, non touché).

## Écrans existants : ce qui change

- 209 + 110, accueil (R13.1, R13.2) : un seul accueil, chaque bloc selon les rôles (Q13.2 a). Changé : noms du menu (« Tableau de bord » devient « Accueil », « Clients » devient « Dossiers », « Collaborateurs » devient « Membres et équipes »), libellés des tuiles, « Nouveau client » devient « Nouveau dossier », « Vos clients » devient « Vos dossiers », « Statut : Validée » écrit en dur devient l'état de la société lu par le lien, « Tout voir » devient « Voir les 30 actions », « Crédit de TVA de départ à vérifier » sans montant ni auteur (F13.2 à F13.5). Ajout : « Vos étapes », « À faire » (dossier sans signataire, demande de lien, invitation qui expire, non activée, qualité en attente, avis de fin de lien à l'initiative du client avec la date de fin de la relation à noter, comptabilité tenue dans PILIQI), « Mes signatures », rôle sur chaque ligne, états cabinet pas actif, suspendu, sans dossier, membre sans rôle. Retiré : carte « Ma démonstration » (F13.1 : demonstration.md), échéance « Reversement aux déposants » (F13.6 : isolation-et-lectures.md), heures par dossier hors signataire, chef de mission et propriétaire (F13.13), étapes et vérification pour les membres.
- 213, dossiers (R13.3) : Changé : « Clients » devient « Dossiers », filtres par état du dossier, colonnes (état et rôle, pièces du mois, TVA, équipe), 50 lignes par page. Ajout : états Non lié, Invitation envoyée, Lié, Lien terminé, « Close », « Non activée », filtre « Établissement de facturation » (Q13.3 a), fiche du dossier (établissement de facturation, date de fin de la relation, équipe proposée), « Nouveau dossier », « Inviter sur PILIQI » (établissements Sirene et activités), « Mettre fin au lien » (ce que chacun garde, code de double authentification). Retiré : « Inviter par SIREN » dans la liste (F13.12), « Nouveau client » et « Invitations et demandes » pour un membre (F13.11), le lien « Graphiques » et le tableau de bord d'un client (F13.21).
- 210 + 219, membres et équipes (R13.4) : Changé : « Collaborateurs » devient « Membres », droits remplacés par rôles. Ajout : qualité de chaque membre, double authentification (« À mettre en service », « En service »), responsable du dispositif, avis des quinze fois, équipes des dossiers. Retiré : colonne et geste « Clients confiés » (F13.8), matrice « Droits par personne » et matrice modifiable de 219 (F13.9 : rôles par dossier, equipe-du-cabinet.md), l'état « Mot de passe : l'identifiant » (F13.7).
- 212, identité (R13.5) et 215, journal d'audit (R13.6) : Changé : libellés d'événements (« Collaborateur du cabinet créé » devient « Membre du cabinet créé », « Clients confiés… » devient « Rôle donné » et « Rôle retiré », F13.8 et F13.15). Ajout : code d'activité 69.20Y ou 69.20Z, état et voie de la vérification à l'Ordre, établissements en lecture, événements des règles (qualité, rôle donné ou retiré, responsable, fin de lien, « Rappel du secret professionnel lu »), téléchargement CSV réservé au propriétaire. Rien d'autre de retiré.
- 147, 148, 149, 152 (N13.4) : l'écran « Comptabilité » du client lié, modernisé dans l'espace du cabinet, gestes selon les rôles du dossier. Retiré : le bandeau « Écran proposé par le cahier des charges ».
- 099 (E13.1) : gardé. Ajout : comptabilité et FEC, télétransmission par un partenaire EDI après l'accord du client, ce que le cabinet ne fait jamais (identifiants impots.gouv.fr), code de double authentification, variante « expert-comptable déclaré ». Retiré : rien.
- 103 (E13.2) : gardé. Ajout : état de la vérification à l'Ordre, ce que demande la tenue de la comptabilité et ce qui manque, expert-comptable déclaré et ses personnes (« Qualité non vérifiée par PILIQI. », états du compte, gestes), fenêtres « Ajouter une personne », « Fin du lien », « Désigner un autre cabinet », « Déclarer un autre expert-comptable » (ce que chacun garde). Retiré : rien.
- Corrections proposées sur 099 et 103 : F13.16 (équipe du dossier lue par le lien, dossier sans signataire), F13.17 (« Ont accès à votre société » ne dit que l'équipe du dossier), F13.19 (code de double authentification avant « Enregistrer » et « Mettre fin au lien »).

## Ce qui n'est pas dessiné, et pourquoi

- Vigilance anti-blanchiment, lettre de mission, page de la CA3, PDF des comptes annuels : parties 16 et 17 (consigne du coordinateur). La carte « Mes signatures » de l'accueil ne montre que des compteurs.
- N13.4 : seules l'entrée du dossier, les écrans Écritures, Banque, Comptes, Contrôles et la remise du FEC sont dessinés ; les autres pages de la comptabilité (Saisir une écriture, Grand livre, Balance…) sont celles de la partie 11, décrites seulement.
- La liste de 31 lignes de l'avis des quinze fois (une seule ligne montrée), « Cette page n'est pas ouverte à votre compte » (ecrans.md l. 59), les contradictions C13.1 à C13.7 qui ne changent aucun écran.
- La page de la CA3 et l'accord du client pour la télétransmission : partie 16.

## Textes écrits par moi, à relire

- Rappel du secret professionnel (Q13.4 a) : texte de l'écran (ce que le membre voit, ne transmet jamais, chaque lecture tracée) : à relire par l'éditeur et par un juriste.
- « Partenaire EDI Exemple » : nom d'exemple ; le partenaire est choisi par l'éditeur.
- Textes de l'expert-comptable déclaré (099 et 103), confirmations « désigner un autre cabinet » et « déclarer un autre expert-comptable » ; « Ce dossier n'a pas encore d'équipe » et l'équipe proposée ; « Fin de la relation avec le client » ; « Votre rôle dans ce dossier ne permet pas de produire le FEC. » (le geste FEC est un exemple).
- Noms, SIREN et dates d'exemple : Garage Dubois, Café Rivoli, Boulangerie des Quais, Atelier du Port, Atelier Berthier, Garage Lemoine, Cabinet Voisin ; n° d'inscription inventés 14-0051930 et 14-0063112 (celui de Claire D., 14-0042871, est celui de la maquette) ; date de vérification à l'Ordre (15/12/2026) et de déclaration de Cabinet Voisin (02/12/2027).

## Par où regarder d'abord

1. `R13.1-accueil-proprietaire` (accueil unique) puis `R13.2-accueil-assistante-paie`.
2. `R13.3-dossiers-proprietaire` et `R13.4-membres`, avec leur « Tel qu'il est ».
3. `E13.1-liaison-et-partage-cabinet-lie` et `E13.2-cabinet-comptable-cabinet-lie-verifie` : écrans gardés, ajouts en liseré.
4. `N13.2-equipe-du-dossier`, `N13.3-retirer-un-membre`, `N13.4-comptabilite-tenue-dans-piliqi`.

## Balayage des données du 14/12/2026

- Données fixes · SIREN 402 … 33 (numéro réel, masqué) → 004 021 184 (1 page).
- Données fixes · SIREN 498 … 53 (numéro réel, masqué) → 004 981 270 (18 pages, dont 12 « tel qu’il est »).
- Données fixes · SIREN 527 340 913 → 005 273 404 (1 page).
- Données fixes · SIRET 498 … 19 (numéro réel, masqué) → 004 981 270 00012, clé de Luhn recalculée (1 page).
- Données fixes · SIRET 498 … 27 (numéro réel, masqué) → 004 981 270 00020, clé de Luhn recalculée (1 page).
- Données fixes · code d’activité 10.71C → 10.71H (1 page).
- Données fixes · code d’activité 69.20Z → 69.20Y (2 pages).
- Gardé volontairement · le code 69.20Z (NAF rév. 2) reste dans 2 pages, parce qu’elle montre exprès un code NAF rév. 2 (le répertoire en donne encore un, ou la règle cite « 69.20Y ou 69.20Z ») : R13.1-accueil-proprietaire, R13.1-accueil-sans-dossier.
- Bande · une ligne « Données fixes » ajoutée dans la liste des changements de 1 page dont les numéros ou les codes diffèrent maintenant de ceux de leur page « tel qu’il est » : R13.1-accueil-sans-dossier.
- Images · 19 pages recapturées sur 19 modifiées (52 images, mêmes variantes qu’avant : clair et sombre à 1 280 et à 390 px, clair seul pour les pages « tel qu’il est », WebP sans perte, mêmes noms) : R13.1-accueil-proprietaire, R13.1-accueil-sans-dossier, R13.3-dossiers-proprietaire, R13.3-inviter-limite-du-jour, R13.3-inviter-sur-piliqi, R13.3-nouveau-dossier, R13.6-journal-d-audit, depart-R13.3-dossier-lien-termine, depart-R13.3-dossiers-membre, depart-R13.3-dossiers-proprietaire, depart-R13.3-dossiers-vide, depart-R13.3-inviter-limite-du-jour, depart-R13.3-inviter-sur-piliqi, depart-R13.3-inviter-sur-piliqi-b, depart-R13.3-mettre-fin-au-lien, depart-R13.3-mettre-fin-au-lien-b, depart-R13.3-nouveau-dossier, depart-R13.6-journal-d-audit, depart-R13.6-journal-d-audit-periode-vide.

- Complément du 14/12/2026 : le SIREN d’Atelier du Port (R13.3-dossiers-proprietaire), 402 118 530 à clé fausse, devient 004 021 184, le numéro déjà donné à cette société ; ligne « Données fixes » ajoutée, page recapturée.
