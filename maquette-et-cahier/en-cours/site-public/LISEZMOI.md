# Site public de PILIQI : pages dessinées (lots SP1, SP2 et état du service)

Douze pages HTML complètes, styles dans la page, aucune police, image ni script d'un autre site, aucun traceur ; clair et sombre (réglage du système), 1280 et 390 px, accessibilité AA (contrastes vérifiés par l'outil de capture). Chaque page garde, en bas, sa bande « Annotation de maquette · ne se code pas » : une ligne par idée (« Idée N · Contenu · fichier de règles »), les lignes « Dessin » (choix de dessin, liaisons) et « Écran » (capture du logiciel montrée). Les phrases « Contenu » sont reprises mot pour mot du fichier `cahier/9-site-public/idees-des-pages.md` (vérifié par script : 0 phrase absente).

## Les pages

| Lot | Page | Fichier | Idées appliquées |
|---|---|---|---|
| SP1 | Accueil | `SP1-accueil.html` | 1, 2, 3, 4, 7, 8 à 12, 13, 32, 40, 41, 46, 57, 61, 99 à 100, 110, 111, 112, 124, 156, 157 |
| SP1 | Ce que fait PILIQI | `SP2-ce-que-fait-piliqi.html` | 14 à 44, 46, 57, 156, 157 |
| SP1 | Facture électronique | `SP3-facture-electronique.html` | 45 à 55 |
| SP1 | Caisse sécurisée | `SP4-caisse-securisee.html` | 56 à 62 |
| SP1 | Pour votre activité (une seule page, huit sections de métier) | `SP5-pour-votre-activite.html` | 63 à 89, 10, 44 (reprise partielle) |
| SP1 | Cabinets d'expertise comptable | `SP6-cabinets.html` | 32, 90 à 97 |
| SP2 | Sécurité et données | `SP7-securite-et-donnees.html` | 98 à 111 |
| SP2 | Abonnements (avec calculateur d'affichage) | `SP8-abonnements.html` | 110, 111, 112 à 119, A24.1 à A24.12 |
| SP2 | Commencer | `SP9-commencer.html` | 120 à 131 |
| SP2 | Aide et contact | `SP10-aide-et-contact.html` | 124, 126, 132 à 135, 23, 46, 61, 111, 112 |
| SP2 | Démonstration | `SP11-demonstration.html` | 136 à 140 |
| Suite | État du service (état du jour, disponibilité sur 90 jours, incidents, délais de reprise) | `SP12-etat-du-service.html` | 101, 102 (option a) ; règle `outillage.md`, dernière ligne |

Chaque page a ses quatre captures `.webp` à côté d'elle (`<page>-clair-1280`, `-clair-390`, `-sombre-1280`, `-sombre-390`), sauf les pages trop hautes, qui sont faites en morceaux (voir plus bas).

## Page de l'état du service (SP12)

Elle applique la dernière ligne de `outillage.md` : une page publique de l'état du service, servie par PILIQI sans aucun site tiers, et les délais de reprise (une heure de données perdues au plus, reprise en quatre heures au plus). Contenu : l'état du jour (« Tous les services fonctionnent. »), la disponibilité des 90 derniers jours pour quatre services (connexion et espace ; caisse ; facture électronique par la plateforme agréée ; e-mails), l'historique des incidents, les délais de reprise. Dates d'exemple : aujourd'hui = 03/12/2027 (`donnees-fixes-des-images.md`) ; les 90 jours vont du 05/09/2027 au 03/12/2027 ; un seul incident d'exemple, fictif, « E-mails : envois retardés », le 19/10/2027, résolu le jour même, décrit en une phrase. Aucun pourcentage de disponibilité, aucune durée et aucun nombre de clients touchés n'est dessiné : aucune de ces mesures n'existe dans les données fixes (le code les calculera). Un lien « État du service » est dans le pied commun des douze pages ; « Sécurité et données » y mène depuis la carte « Après une panne ». Pas d'écran du logiciel sur cette page.

## Idées 156 et 157 (ajout du 14/12/2026)

- 156 : phrase mot pour mot, sous l'accroche de l'accueil (idée 7), avant les deux boutons ; elle ouvre aussi « Ce que fait PILIQI ».
- 157 : « Ce que fait PILIQI » montre l'écran « Veille et mises à jour » (`../images-module-03/N3.9-veille-et-mises-a-jour`, quatre variantes) ; le pied commun de chaque page dit « Fondé sur les lois en vigueur, suivies à leur date. » ; chaque bande porte sa ligne « Idée 156 » ou « Idée 157 ».
- Pas appliqué : la « version des règles fiscales au bas du menu » est une partie de l'écran N3.9 (elle est visible sur la capture), pas un menu du site.

## Écrans du logiciel montrés

Aucune capture n'est refaite. Les captures numérotées de la maquette unique (`maquette/modeles/ecrans/` : 001, 004, 012, 013, 018, 026, 067, 105, 110, 170…) portent encore l'ancien mot de vocabulaire (« magasin ») et d'anciens bandeaux « Écran proposé » : elles ne sont pas utilisées. Chaque écran est montré par la capture existante de son image de module (`.webp`, clair, sombre, 390 px), la bande d'annotation du haut étant masquée à l'affichage (rognage par la page) ; un clic ouvre la capture entière. Correspondances : tableau de bord = module 7 E7.9 ; facture = module 6 E6.9 ; caisse = E6.1 ; achats = module 5 E5.13 (écran « Achats et dépenses » de la société, non le 018) ; prix de vente = E5.9 ; TVA = module 10 E10.3 ; téléchargement des documents = module 9 E9.13 ; équipe, établissements = remises p1-p2 B et A ; e-reporting = module 9 E9.1 ; caisse sécurisée = module 6 E6.8 ; attestation = N6.7 ; veille = module 3 N3.9 ; accueil du cabinet = module 13 R13.1 ; synthèse d'un dossier = module 16 R16.1 ; restauration, hébergement, location = module 8 E8.1 ; chantier = E8.3 ; livre de police = module 12 E12.1 ; livre des recettes = N11.13 ; Saint-Martin = E3.3 ; agricole = E10.3 ; inscription = module 2 A2, L1, V2 ; abonnement = module 24 N24.1 ; double authentification = module 2 P7 ; journal d'audit = module 1 b E1.1.

Pages sans capture du logiciel : État du service, Aide et contact (aucune idée n'en demande), Démonstration (le bouton ouvre la maquette `../../maquette/piliqi-demo-publique.html`, aucune capture à ce format).

## Pages trop hautes (captures en morceaux)

L'outil refuse une capture de plus de 8 190 px de haut ; ces pages ne se coupent pas et n'ont aucune hauteur limite : leurs captures sont faites en morceaux de moins de 4 000 px CSS de haut (Playwright, même largeur, même facteur d'échelle 2, même thème que l'outil), en `.webp` sans perte nommés `<page>-<variante>-1.webp`, `-2.webp`… Les morceaux mis bout à bout font la page entière (vérifié contre une capture entière, écart de teinte de 2 niveaux au plus).

- `SP1-accueil` : clair-390 et sombre-390, 11 773 px, 3 morceaux (1280 : une seule image) ;
- `SP2-ce-que-fait-piliqi` : clair-1280 et sombre-1280, 9 759 px, 3 morceaux ; clair-390 et sombre-390, 16 168 px, 5 morceaux ;
- `SP5-pour-votre-activite` : clair-1280 et sombre-1280, 8 220 px, 3 morceaux (l'ancienne image entière est retirée) ; clair-390 et sombre-390, 15 511 px, 4 morceaux.

## Doutes à trancher

1. Prix : « 49 € HT par établissement ouvert et par mois, tout compris. » est l'option a de Q24.1, qui « ne vaut que pour les images » ; à confirmer par l'éditeur avant le code. Les TTC sont calculés (58,80 € ; 53,17 € à 8,5 % : 416,5 arrondi à 417 centimes ; 49,00 € sans TVA) ; l'exemple de trois établissements fait 147,00 € HT, 176,40 € TTC.
2. Idées 101a et 102a : les deux délais de reprise et la page de l'état du service sont maintenant dans la dernière ligne de `outillage.md`, mais c'est une décision de Claude (option recommandée, 13/12/2026), pas de l'éditeur : à confirmer. L'engagement « dans les conditions générales » est dit sur SP7 et SP12 ; les conditions générales (N11) ne sont pas de ce travail. Une page d'état servie par PILIQI même peut tomber avec lui : à trancher avant le code. L'incident d'exemple et les cases des 90 jours sont fictifs ; la page garde le « Texte à jour au 14/12/2026 » du pied commun à côté de « État au 03/12/2027 ».
3. Aide et contact : l'adresse e-mail, l'adresse postale et le délai de réponse de l'éditeur ne sont écrits nulle part ; ils restent entre crochets jaunes, rien d'inventé. Seul « dans le mois » est écrit, pour les droits sur les données.
4. Lien officiel des plateformes agréées (idée 45) : `https://www.impots.gouv.fr/je-consulte-la-liste-des-plateformes-agreees`, trouvé le 14/12/2026 ; à revérifier avant la mise en ligne. C'est un lien, pas une ressource chargée.
5. « Texte à jour au 14/12/2026 » est la date du dessin : à refaire à la mise en ligne.
6. Bouton principal « Essayer la démonstration » (idées 2a et 139) au lieu de l'exemple « Voir la démonstration » des consignes ; « Inscrire ma société » à côté, moins visible.
7. Quelques captures de modules gardent des marques en pointillés « Ajout » : elles sont dans les images acceptées et ne se retouchent pas. La capture de l'attestation (N6.7) ne porte pas « Démonstration — sans valeur » à elle seule.
8. Import CSV des clients et des services (page Commencer) : ligne tirée de `catalogue.md` (« Import », décision de Claude du 13/12/2026), non encore une décision de l'éditeur ; à confirmer. La phrase « Vos factures déjà émises restent dans votre ancien logiciel : conservez-les. » vient de l'option a de l'idée 131.
9. « La caisse demande une connexion » vient de la règle « Pas de vente hors ligne » (`caisse-et-clotures.md`), plus récente que les idées ; « commande à table » est retiré de la ligne grise de l'idée 75 (règle « Tables d'un établissement Restauration »). « Un PDF simple n'est pas une facture électronique » n'est dans aucune règle : non écrit.
10. « Pour votre activité » est une seule page à huit sections (au lieu d'une page par métier) pour garder un menu de cinq entrées ; l'idée 65a (démonstration ouverte sur un établissement du métier) est dessinée comme un lien vers la démonstration, sans réglage de l'établissement : à coder.
11. Idées non appliquées : les options b et c des questions (toutes les questions suivent l'option a) ; 39 et 62 (option a : rien n'est écrit sur le changement rapide de vendeur ni sur les dispensés de la caisse sécurisée) ; 54 (le label « Solution compatible – Facturation électronique » n'est pas affiché tant qu'il n'est pas obtenu) ; 55 en partie (dates d'émission seulement) ; 140 (pas de vidéo). Une « question fréquente » n'est écrite que là où une règle répond.

## Refaire les pages

Générateur (hors du dossier du cahier) : `/tmp/claude-0/s/776445562285/scratchpad/dessin-1d/SP1/gen/` (`p1.py` pour SP1 à SP6, `p2.py` pour SP7 à SP11, `p3.py` pour SP12, `verif.py` pour la vérification des phrases, des images et des liens) ; à lancer avec `python3 -I`.
