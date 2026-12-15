# Étude des formules d'abonnement de PILIQI

Étude de Claude du 14/12/2026. Elle suit la décision de l'éditeur du 14/12/2026 (`abonnements.md` l. 25) : plusieurs formules, de la formule de base, bon marché et limitée (exemple de l'éditeur : 15 € par mois et 50 factures), à la formule complète, qui a toutes les fonctions de PILIQI. Les prix et les limites restent soumis à l'accord écrit de l'éditeur (Q24.1). Sans réponse, les images suivent l'option a des questions ; le code de l'abonnement attend l'accord.

Rien de ce fichier ne change une règle ni une page. Les lignes de règle à écrire si l'éditeur retient les options a sont dans `regles-proposees.md` ; les questions dans `questions.txt` ; les idées du site dans `idees-site.md` ; les pages à redessiner dans `pages-a-redessiner.json`.

## Méthode

- Pages publiques des prix lues le 14/12/2026, une fois chacune. Quand une page manquait (404) ou refusait la lecture (403), seuls les résultats d'une recherche générale ont servi : la fiche le dit (« lu par recherche »). Aucune lecture n'a été refaite après un échec.
- Fiches des études du 09 et du 10/12/2026 (`cahier/9-site-public/etude-des-sites-gestion.md`, `etude-des-sites-caisse-et-metiers.md`) reprises quand elles suffisaient, avec leur date.
- Aucune donnée sur PILIQI, son éditeur ou ce projet n'a été envoyée à un site. Aucun compte, aucun formulaire, aucune demande de devis.
- Ce qu'un site dit de lui-même (« Populaire », nombre de cabinets) est noté tel qu'il le dit.
- Onze fonctions nouvelles, proposées par l'étude des logiciels comparables (`comparaison/logiciels/propositions.md`, QL1 à QL10 et QL16), sont rangées à part, hors des 185 de l'inventaire (§ 10). Chacune ne prend sa place que si l'éditeur retient son option a.
- Lois : Légifrance refuse la lecture automatique (403). Les articles du CGI et du LPF marqués « lu » dans le tableau des lois (fin du § 5) ont été lus dans l'édition consolidée du 21/11/2026 (CGI) et du 27/11/2026 (LPF), tirée de Légifrance par droit.org, déjà téléchargée pour le projet ; l'article 289 aussi dans le BOFiP (BOI-TVA-DECLA-30-20-10, bofip.impots.gouv.fr/node/2137, § 20, 30, 40 et 120), et l'article 1737 a pour adresse Légifrance LEGIARTI000006313721. Les autres textes (code de commerce, code civil, code pénal, CGCT, CIBS, annexe II du CGI, RGPD) sont cités d'après la ligne de règle qui les cite, sans relecture : le tableau le dit pour chacun.
- Scripts, tous lancés avec `python3 -I` : `outils/tableau_logiciels.py` (tableaux depuis `outils/logiciels.json`), `outils/classer_fonctions.py` (les 185 fonctions), `outils/classer_propositions.py` (les onze fonctions proposées par l'étude des logiciels), `outils/exemples.py` (montants en centimes entiers), `outils/verifier_noms.py` (noms des formules), `outils/relever_49.py` (pages qui montrent 49 €).

## 1. Logiciels lus

Fiches : 39 ; par famille : caisse 12, facturation et gestion 13, métier (bâtiment) 1, comptabilité et banque 7, offres des cabinets 5, plateforme agréée 1. Lues sur la page elle-même : 31 ; par recherche : 8.

Tableau 1 — formules, prix et unité payée

| Logiciel | Famille | Formules et prix | Unité payée | Mise en avant | Source (lu le, comment) |
|---|---|---|---|---|---|
| SumUp (caisse, paiements, factures) | caisse | Caisse : de base 0 €, Caisse Plus 49 € HT/mois ; Factures : Gratuit 0 €, Plus 10 € HT/mois (8 €/mois à l'année) ; Paiements Plus 19 €/mois ou 189 €/an, Paiements Max 49 €/mois | non dit pour la caisse ; par compte pour les factures | Paiements Plus (« Recommandé ») | https://www.sumup.com/fr-fr/tarifs/ ; https://www.sumup.com/fr-fr/factures/prix/ (14/12/2026, lu (page)) |
| Zettle (PayPal POS) | caisse | Aucun abonnement ; 1,75 % par paiement par carte | le paiement encaissé | aucune | https://www.zettle.com/fr/tarifs (14/12/2026, lu (page)) |
| Square | caisse | Point de vente gratuit ; restaurants 59 € HT/mois | le point de vente (appareils illimités) | non dite | https://squareup.com/fr/fr/pricing (14/12/2026, lu (page)) |
| Lightspeed Restaurant | caisse | Basic 89 €/mois (1 licence), Core 159 € (2 licences), Pro 249 € (3 licences) | la licence de caisse ; caisse en plus 49 €/mois | non dite | https://www.lightspeedhq.com/fr/caisse/restaurant/pricing/ (14/12/2026, lu (page)) |
| Tactill | caisse | Découverte 29 €, Professionnel 49 €, Entreprise 69 € HT/mois avec un an d'engagement (+10 €/mois sans engagement) | la caisse | non dite | https://www.tactill.com (tarifs : 404) ; résultats de recherche (dixmilleheures, tool-advisor, independant.io) (14/12/2026, lu par recherche) |
| Hiboutik | caisse | Base gratuite ; options Premium et Multi-boutiques | la boutique, pour chaque option | non dite | https://www.hiboutik.com (tarifs : 404) ; résultats de recherche (14/12/2026, lu par recherche) |
| Zelty | caisse | aucun prix public ; démonstration ou devis | le site (estimation d'un blog : environ 89 €/mois par site) | non dite | https://www.zelty.fr (tarifs : 404) ; résultats de recherche (14/12/2026, lu par recherche) |
| L'Addition | caisse | aucun prix ; devis composé en ligne (caisse iPad, imprimante, terminal, prise de commande) | non dite | non dite | https://www.laddition.com/prix (14/12/2026, lu (page)) |
| Cashpad | caisse | Indépendants, Multi établissements, Grands comptes ; aucun prix | l'établissement (par le nom des formules) | Multi établissements (« Populaire ») | https://www.cashpad.io/tarifs (14/12/2026, lu (page)) |
| Tiller (by SumUp) | caisse | prix non affichés sur l'accueil ; offre intégrée à SumUp (Caisse Plus 39 €/mois selon une page) | non dite | non dite | https://www.tillersystems.com (accueil) ; résultats de recherche (09/12/2026 et 14/12/2026, lu par recherche) |
| Innovorder | caisse | Starter 79 €/mois, Growth 299 €/mois, au-delà sur mesure | le point de vente (Starter : 1 point de vente et 1 caisse ; Growth : 2 à 10 points de vente) | non dite | https://www.innovorder.com/prix (09/12/2026, lu (page), étude des sites de caisse) |
| Kash.click | caisse | gratuit, puis 22 $ et 43,38 $ par mois | non dite | non dite | https://kash.click (09/12/2026, lu (page), étude des sites de caisse) |
| Axonaut | facturation et gestion | TPE (moins de 10 salariés) 97 €/mois par utilisateur ; « Dès 58.2€/mois » avec un engagement ; PME sur devis | l'utilisateur | TPE | https://axonaut.com/prix (14/12/2026, lu (page)) |
| Sellsy | facturation et gestion | Vente et facturation : Standard 47 € (39 € à l'année), Evolution 71 € (59 €), Elite 119 € (99 €) ; Facturation seule : 35 € (29 €), 59 € (49 €), 95 € (79 €) HT/mois | l'utilisateur, 2 au moins | Evolution (« Le + populaire ») | https://go.sellsy.com/tarifs (14/12/2026, lu (page, 100 000 premiers caractères)) |
| Evoliz | facturation et gestion | Essentielle 29 € HT/mois (290 €/an), Avancée 49 € HT/mois (490 €/an) | la société, 1 accès compris, 9 € HT par utilisateur en plus | Avancée (« La plus populaire ») | https://www.evoliz.com/tarifs (14/12/2026, lu (page)) |
| Henrri | facturation et gestion | Pro 0 €, Expert 7 € (5 € à l'année), Smart 19 € (17 €), VIP 49 € (39 €) HT/mois | la société | aucune | https://www.henrri.com/tarifs (14/12/2026, lu (page)) |
| Abby | facturation et gestion | Basique 0 €, Start 9 €, Plus 15 €, Premium 33 € HT/mois | la société | Plus (« Le + populaire ») | https://abby.fr/tarifs/ (14/12/2026, lu (page)) |
| Odoo | facturation et gestion | Une app gratuite 0 ; Standard 35,20 CAD ; Personnalisé 57,90 CAD par utilisateur et par mois (un message LinkedIn, non vérifié, cite 20 € pour Standard en euros) | l'utilisateur | non dite | https://www.odoo.com/fr_FR/pricing (14/12/2026, lu (page), prix servis en dollars canadiens selon le lieu de lecture) |
| EBP | facturation et gestion | Gestion commerciale PRO 59 €/mois par utilisateur en ligne ; Comptabilité Hubbix 35,20 € HT/mois, PRO 82 € ; facturation « à partir de » 15 € HT/mois | l'utilisateur | non dite | https://www.ebp.com (aucun prix) ; résultats de recherche (Capterra, independant.io, Blog du Modérateur) (10/12/2026 et 14/12/2026, lu par recherche) |
| Sage | facturation et gestion | Sage 50 : comptabilité dès 21 € HT/mois (ou 19 €), devis et facturation dès 20 €, tout en un dès 38 € ; Essentials 35 ou 38 €, Standard 65 ou 88 €, Premium 96 ou 155 € HT/mois selon les pages | la société, le nombre d'utilisateurs et l'assistance | tout en un (« la plus populaire ») | https://www.sage.com/fr-fr/produits/sage-50cloud/ (lecture refusée, 403) ; résultats de recherche (10/12/2026 et 14/12/2026, lu par recherche) |
| Facilia (Fiducial) | facturation et gestion | Achats 4,90 €, Ventes 9,90 €, Essentiel 5,50 €, Intégral 12,90 € HT/mois | la société ; la facture électronique | non dite | https://www.fiducial.fr/facilia/tarifs (14/12/2026, lu (page)) |
| Freebe | facturation et gestion | une seule formule, 12,50 € TTC par mois à l'année, tout inclus | l'indépendant | formule unique | https://www.freebe.me (10/12/2026, lu (page), étude des sites de gestion) |
| Facture.net | facturation et gestion | gratuit et illimité ; une offre payante nommée sans prix | la société | gratuit | https://www.facture.net (10/12/2026, lu (page), étude des sites de gestion) |
| Zoho Books | facturation et gestion | 12 €, 24 €, 36 € par mois | l'organisation, avec 3, 5 ou 10 utilisateurs compris | non dite | https://www.zoho.com/fr/books (10/12/2026, lu (page), étude des sites de gestion) |
| FreshBooks | facturation et gestion | quatre formules | l'entreprise | non dite | https://www.freshbooks.com (10/12/2026, lu (page), référence étrangère) |
| Obat | métier (bâtiment) | de 25 € à 85 €/mois (micro), de 39 € à 109 €/mois (artisan, TPE) HT | la société selon son statut ; collaborateur 20 €/mois | non dite | https://www.obat.fr/tarifs/ (09/12/2026, lu (page), étude des sites de caisse et de métier) |
| Pennylane | comptabilité et banque | Starter 7 € (avec le compte pro), Basique 14 €, Essentiel 24 €, Premium 79 € HT/mois | la société, 1 utilisateur compris | Essentiel (« Populaire ») | https://www.pennylane.com/fr/tarifs (14/12/2026, lu (page)) |
| Tiime | comptabilité et banque | gratuit ; micro : Initial 9,99 €, Smart 17,99 €, Business 24,99 € ; 2 à 5 salariés : Smart 29,99 €, Business 39,99 € ; 6 à 20 : Smart 49,99 €, Business 65,99 € ; plus de 20 sur devis | la société selon son nombre de salariés | Smart (« Le plus populaire ») | https://www.tiime.fr/tarifs (14/12/2026, lu (page, 100 000 premiers caractères)) |
| Indy | comptabilité et banque | Essentiel 0 € ; Plus 9 € à l'année ou 12 € au mois ; Autonomie : EI 22/28 €, micro 15/19 €, SCI-LMNP 24/32 €, SAS-SARL 49/59 € ; Sérénité dès 63 à 99 € ; Exclusivité dès 149 € HT/mois | la société selon sa forme | Autonomie SCI-LMNP (« Le plus populaire ») | https://www.indy.fr/tarifs/ (14/12/2026, lu (page, 100 000 premiers caractères)) |
| Dougs | comptabilité et banque | Pack Liberté dès 79 €, Pack Sérénité dès 99 €, Pack Exclusivité dès 129 € HT/mois ; Pack Essentiel 49 € (libéraux, FAQ) | la société | Sérénité (« POPULAIRE ») | https://www.dougs.fr/tarifs/ (14/12/2026, lu (page)) |
| Qonto | comptabilité et banque | Basic 9 €, Smart 19 €, Premium 39 € ; équipes : Essential 49 €, Business 109 €, Enterprise 199 € HT/mois (prix de l'abonnement annuel) | la société | Smart et Business (« Populaire ») | https://qonto.com/fr/pricing (14/12/2026, lu (page, fin tronquée)) |
| Shine | comptabilité et banque | Free 0 €, Start 9 €, Plus 20 €, Business 45 € HT/mois (108, 240, 540 € à l'année) | la société | Plus | https://www.shine.fr/tarifs/ (14/12/2026, lu (page)) |
| Kolecto | comptabilité et banque | créateur 0 € les 12 premiers mois ; indépendant 12 € ; TPE 39 € ; PME 99 € HT/mois | la société selon son nombre de salariés | non dite | https://www.kolecto.fr (10/12/2026, lu (page), étude des sites de gestion) |
| Pennylane, portail des cabinets | offres des cabinets | production comptable 8 € HT/mois par dossier ; 2 € pour une SCI ou une LMNP | le dossier | non dite | https://www.pennylane.com/fr/portail-expert-comptable (14/12/2026, lu (page)) |
| Tiime Expert | offres des cabinets | 6,99 € par dossier (article de septembre 2024, non confirmé en 2026), avec une version de base offerte aux entrepreneurs | le dossier | non dite | https://blog.tiime.fr/ec/tiime-change-de-modèle-et-devient-gratuit ; résultats de recherche (14/12/2026, lu par recherche) |
| Dext (cabinets) | offres des cabinets | offre par paliers de dossiers (10 dossiers affichés), montant non affiché | le dossier, utilisateurs non comptés | non dite | https://dext.com/fr/cabinet/tarifs/expertise-comptable (14/12/2026, lu (page)) |
| MyUnisoft | offres des cabinets | aucun prix public ; estimation d'un comparateur : 15 à 25 € par dossier et par mois | le dossier | non dite | résultats de recherche (les-experts-comptables.fr, comparateur-efacturation.fr) (14/12/2026, lu par recherche) |
| Inqom, ACD | offres des cabinets | aucun prix public | non dite (Inqom : un module vendu à part 4 €/mois par dossier, selon un article) | non dite | https://www.inqom.com ; https://www.acd-groupe.fr (10/12/2026, lu (page), étude des sites de gestion) |
| SUPER PDP | plateforme agréée | compte gratuit ; API 0,0025 € par facture selon le volume | la facture | non dite | https://www.superpdp.tech (10/12/2026, lu (page), étude des sites de gestion) |

Tableau 2 — limites, fonctions, engagement, remise, essai, options, limite atteinte

| Logiciel | Limites | Fonctions par formule | Engagement | Remise à l'année | Essai | Options payantes | À la limite | Remarque |
|---|---|---|---|---|---|---|---|---|
| SumUp (caisse, paiements, factures) | Factures gratuites : 4 par mois civil ; Plus : illimité | Caisse Plus : plan de salle, marges, codes-barres | Factures : aucun, résiliation au tableau de bord ; Paiements : contradictoire (aucun / 12 mois, Max 24 mois selon une FAQ) | Factures : 20 % ; Paiements : 17 % | Factures Plus : 30 jours ; Paiements Plus : 7 jours | commission sur les paiements par carte | Factures : « nous vous recommandons de passer à l'abonnement Plus » ; rien d'autre n'est dit | La page Tiller (lue par recherche) dit 39 €/mois pour Caisse Plus, la page des tarifs 49 €. |
| Zettle (PayPal POS) | aucune | application de caisse gratuite | « aucun contrat » | sans objet | sans objet | lecteur 29 € HT (79 € le suivant), terminal 199 €, caisse 229 € | sans objet | Un changement de prix s'annonce 30 jours avant. |
| Square | aucune dite | écran de cuisine 15 € HT/mois hors formule restaurants | « annuler à tout moment » | non dite | 30 jours (factures) | 1,65 % par paiement ; matériel | sans objet |  |
| Lightspeed Restaurant | nombre de licences par formule | de plus en plus d'outils (fidélité, analyses, intégrations) d'une formule à l'autre | non dit | non dite | non dit | nombreuses options payantes | une caisse de plus se paie 49 €/mois | HT ou TTC non dit. |
| Tactill | Découverte : 1 caisse, 300 produits ; Professionnel : produits illimités | Professionnel : export comptable, stock ; Entreprise : API | 12 mois, ou 10 € de plus par mois sans engagement | par l'engagement | 15 jours | matériel (boîtier 1 189 €) | non dit (passer à la formule du dessus pour plus de 300 produits) | Une source plus ancienne donne 39/59/79 €. |
| Hiboutik | non dites | Premium : statistiques, comptabilité, API | non dit | « 2 mois offerts » à l'année | base gratuite | 9,90 € ou 12,90 €/mois par boutique selon la source | non dit | Deux sources, deux prix. |
| Zelty | non dites | non dites | « sans engagement » | non dite | démonstration | non dites | non dit | Prix estimé par un tiers, non par l'éditeur. |
| L'Addition | non dites | services listés sans dire lesquels sont compris | non dit | non dite | non dit | matériel | non dit |  |
| Cashpad | non dites | non dites | non dit | non dite | démonstration | non dites | non dit | La page garde un modèle de grille en dollars (15/48/82 $) avec « Some plan feature text ». |
| Tiller (by SumUp) | non dites | caisse de restaurant | non dit | non dite | non dit | non dites | non dit |  |
| Innovorder | nombre de points de vente | non détaillées | non dit | non dite | non dit | matériel | passage à la grille du dessus au-delà du nombre de points de vente | HT ou TTC non dit. |
| Kash.click | gratuit : 3 000 € de chiffre d'affaires et 500 commandes par mois, publicité sur les tickets | non détaillées | non dit | non dite | formule gratuite | non dites | non dit | Prix en dollars sur un site français. |
| Axonaut | factures illimitées ; aucun minimum d'utilisateurs | toutes les fonctions dans chaque formule | sans engagement possible ; 1, 2 ou 3 ans | 20 % (1 an), 30 % (2 ans), 40 % (3 ans) | 15 jours | signature, paiement en ligne, courriers (prix non dits) | sans objet | HT ou TTC non dit ; accès de l'expert-comptable gratuit. |
| Sellsy | factures par mois : 100, 300, illimité ; utilisateurs 2, 5, illimité ; signatures 50, 200, 500 par an ; stockage 1 Go, 10 Go, illimité ; produits 300, 800, illimité | de plus en plus d'outils commerciaux d'une formule à l'autre | 12 mois | « Économisez 2 mois » | démonstration | recharges de signatures, e-mails, SMS, courriers (1 crédit = 1 €) | non dit ; un avis tiers dit que le prix au-delà de 100 factures n'est pas public | Prix barrés ; promotion « Réforme » jusqu'au 31/12/2026 ; quotas d'e-mails contradictoires sur la même page. |
| Evoliz | factures illimitées ; signatures 4 ou 40 par mois ; lecture de pièces 500 ou 2 500 ; comptes bancaires 1 ou 10 ; stockage 10 ou 25 Go | Avancée : plus de comptes bancaires, de signatures et d'automatismes | non dit | « 2 mois offerts » | 15 jours | crédits au-delà des quotas | au-delà d'un quota, chaque signature ou virement se paie en crédits | Accès de l'expert-comptable compris ; offre des cabinets sur contact seulement. |
| Henrri | factures, devis, clients illimités partout ; Pro : 1 utilisateur ; Expert et Smart : 5 comptes ; VIP : 10 | de plus en plus d'automatismes d'une formule à l'autre | sans engagement | de 10 % à 28 % selon la formule | formule gratuite | paiement en ligne 1,2 % + 0,15 € | sans objet | Nombre d'utilisateurs dit de deux façons sur la même page. |
| Abby | factures et devis illimités ; quotas de signatures (Plus : 2 par mois), de banque et de tableaux ; plusieurs utilisateurs seulement en Premium | de plus en plus d'automatismes et de rapprochement bancaire | « Sans engagement. Annulez à tout moment. » | « jusqu'à -20% » | 14 jours | frais de paiement par carte selon la formule | non dit |  |
| Odoo | Une app gratuite : une seule application ; stockage 100 Go | Standard : toutes les applications ; Personnalisé : Studio, plusieurs sociétés, API | remise sur 12 mois pour les premiers utilisateurs | oui (prix barrés) | formule gratuite | hébergement, assistance | ajouter une deuxième application fait passer à Standard ; Studio ou plusieurs sociétés font passer d'eux-mêmes à Personnalisé | Prix fixés par pays ; prix français non lus. |
| EBP | non dites | gammes ACTIV, PRO, ELITE | mensuel ou annuel | non dite | démonstration sur rendez-vous | assistance | non dit | Aucun prix sur le site ; prix de tiers, qui se contredisent. |
| Sage | utilisateurs : 3, 5 ou 20 selon le pack | packs de plus en plus larges | un an, renouvelé d'office ; résiliation à tout moment selon une page | non dite | 1 mois (Sage 50) | assistance ; « Sage Accès PA » dès 0 € | non dit | Pages d'un même éditeur aux prix différents. |
| Facilia (Fiducial) | Essentiel : 5 factures d'achat et 5 de vente compris ; utilisateurs illimités | Intégral : achats, ventes et pilotage | « Sans engagement et résiliable à tout moment » | aucune | un mois offert | 0,15 € HT par facture électronique ; paiement ou encaissement en ligne 0,50 € HT | Essentiel : « 1€ HT / facture électronique supplémentaire » ; aucun blocage dit | Le seul tarif lu qui fait payer chaque facture au-delà d'un quota. |
| Freebe | aucune dite | tout inclus | « résiliable en un clic » | prix à l'année | 30 jours sans carte | aucune commission | sans objet | Prix dit TTC. |
| Facture.net | aucune dite | réception, émission, e-reporting par SUPER PDP | non dit | non dite | formule gratuite | non dites | sans objet |  |
| Zoho Books | nombre d'utilisateurs | de plus en plus d'outils | non dit | non dite | 14 jours | non dites | non dit | Pages françaises servies en anglais. |
| FreshBooks | clients facturés : 5, 50, illimité | de plus en plus d'outils | non dit | oui | 30 jours ; remboursement garanti 30 jours | personne de l'équipe 11 $/mois | non dit | Limite en clients facturés, non en factures. |
| Obat | selon la formule | devis, factures, bibliothèque de prix | « Arrêtez quand vous le souhaitez » | oui, prix à l'année | 14 jours | chiffrées | non dit |  |
| Pennylane | « Chaque plan inclut jusqu'à 1200 factures/an » | de la facturation seule à la comptabilité et au pilotage | sans engagement, résiliable sans frais | non dite | 15 jours | utilisateurs, modules | non dit | La limite est par an, non par mois. |
| Tiime | factures illimitées ; chèques : 2 compris puis 2 € chacun | de plus en plus d'outils de banque et de pilotage | « sans engagement » | aucune (12 fois le prix du mois) | 60 jours | chèques, cartes | le prix suit le nombre de salariés | Dit compter « 3 000 cabinets partenaires ». |
| Indy | non dites | Sérénité et Exclusivité : expert-comptable compris | sans engagement | environ 25 % | formule gratuite | non dites | sans objet |  |
| Dougs | « quel que soit le nombre d'opérations » ; factures et devis illimités | bilan par un expert-comptable ; Sérénité : déclarations et formalités ; Exclusivité : comptable dédié | « Sans engagement - Sans CB » ; on ne paie que le mois commencé | aucune dite ; bandeau « 3 mois OFFERTS » | 30 jours | formalités 300 € HT, e-commerce 10 €, caisse 30 €, RH dès 19 €, paie dès 15 € HT/mois | sans objet | Plateforme agréée comprise dans les trois formules. |
| Qonto | virements compris 30, 100, 200, 250, 500, 10 000 par mois ; cartes ; chèques | devis et factures illimités et facture électronique dans toutes les formules | mensuel sans engagement ; annuel payé d'avance | aucune visible | 1 mois | facturation automatisée 12 €, suivi des projets 20 €, dépenses d'équipe 39 € HT/mois ; administrateur 10 €/mois | chaque opération au-delà se paie (virement 0,10 € à 0,20 €, chèque 2 €) ; aucun passage forcé dit |  |
| Shine | virements compris 3, 30, 150, 300 par mois ; retraits, chèques, cartes ; factures et devis illimités | réception des factures électroniques dans toutes les formules | aucun ; changement d'offre à tout moment | « jusqu'à 20 % » (prix barrés qui disent davantage) | non dit | accès collaborateur 5 € HT/mois, carte, retrait, chèque | chaque opération au-delà se paie (virement 0,20 € à 0,50 €) ; aucun passage forcé dit | Frais hors zone euro différents dans le tableau et la FAQ. |
| Kolecto | nombre de salariés | même logiciel, modules en plus | non dit | prix réduits pour les clients de deux banques | oui | modules | le prix suit le nombre de salariés |  |
| Pennylane, portail des cabinets | aucune dite | toute la production : banque, révision, justificatifs, TVA, liasses, plateforme agréée | non dit | remise de 0 % à 20 % selon le volume récurrent du cabinet (5 % dès 1 000 €, 20 % au-delà de 20 000 €) | non dit | plans de pilotage facturés au cabinet ou au dirigeant | sans objet | Le cabinet paie les plans collaboratifs. |
| Tiime Expert | non dites | bilan, liasse, TVA réservés aux cabinets | non dit | non dite | accès gratuit quand le client a le plan gratuit | non dites | sans objet | Prix daté de 2024. |
| Dext (cabinets) | par dossier : 500 Mo, 5 crédits d'IA, 5 pages de relevés, 1 « boost » | import de pièces illimité | mensuel, préavis d'un mois ; annuel sans baisse du nombre de dossiers en cours d'année | « jusqu'à 9% » | « Essayer gratuitement » | stockage et crédits 2 € par dossier ; page de relevé 0,30 € ; ventilation 0,50 € | chaque unité au-delà du quota se paie | Dégressif selon le nombre de dossiers. |
| MyUnisoft | non dites | production comptable | non dit | non dite | démonstration | non dites | non dit | Un site tiers dit que ces montants ne viennent pas de l'éditeur. |
| Inqom, ACD | non dites | production comptable | non dit | non dite | contact | non dites | non dit |  |
| SUPER PDP | compte gratuit jusqu'à 1 000 factures par mois | émission, réception, e-reporting | non dit | sans objet | compte gratuit | API | non dit | Plateforme agréée de PILIQI. |

## 2. Ce qui revient chez tous

- **L'unité payée dépend du métier.**
  - Caisse : par point de vente, par caisse ou par licence. Square fait payer 59 € HT par point de vente (restaurants). Lightspeed fait payer par licence de caisse, puis 49 € par caisse en plus. Tactill fait payer par caisse. La grille d'Innovorder suit le nombre de points de vente. Cashpad nomme ses formules d'après le nombre d'établissements.
  - Facturation : par utilisateur (Axonaut, Sellsy, Odoo, EBP) ou par société (Evoliz, Henrri, Abby, Pennylane).
  - Comptabilité et banque : par société, selon le nombre de salariés (Tiime, Kolecto) ou la forme juridique (Indy).
  - Cabinets : par dossier (Pennylane, Tiime Expert, Dext).
  - Payer par établissement, comme le veut la règle de PILIQI (`abonnements.md` l. 24), rapproche donc PILIQI des logiciels de caisse. Cela corrige l'étude du 09/12/2026, qui disait qu'aucun logiciel lu ne comptait par établissement.
- **Trois ou quatre formules**, dont une mise en avant, presque toujours celle du milieu (« Populaire », « Le + populaire », « La plus populaire »).
- **Les factures sont presque toujours illimitées.** Seuls quelques logiciels limitent le nombre :
  - Sellsy : 100 ou 300 par mois ;
  - Pennylane : 1 200 par an ;
  - SumUp Factures gratuit : 4 par mois ;
  - Facilia Essentiel : 5 factures d'achat et 5 de vente ;
  - Kash.click gratuit : 500 commandes par mois.
- **Les autres limites portent sur ce qui se consomme** : signatures, virements, chèques, crédits, pages de relevés (Evoliz, Qonto, Shine, Sellsy, Dext). Chaque unité au-delà se paie à part. Chez les logiciels de caisse, la limite porte sur le nombre de caisses ou de produits (Tactill : 300 produits).
- **Sans engagement le plus souvent.** Sellsy, Sage et le prix affiché de Tactill demandent un an.
- **Remise à l'année** : souvent « 2 mois offerts » (Sellsy, Evoliz, Hiboutik), soit environ 17 %, ou de 20 à 25 % (Abby, SumUp, Indy). Tiime et Qonto n'en font aucune.
- **Essai** : de 14 à 60 jours, ou une formule gratuite.
- **Ce qui se passe à la limite est presque jamais dit.** Sellsy, Pennylane et SumUp fixent une limite sans dire la suite. Les seuls qui la disent :
  - font payer chaque unité au-delà : Facilia (« 1€ HT / facture électronique supplémentaire »), Qonto et Shine (chaque virement, chaque chèque), Dext, Lightspeed (chaque caisse) ;
  - ou font passer d'office à la formule du dessus : Odoo, quand on ajoute une deuxième application, Studio ou une deuxième société.
  - Aucun site lu ne dit bloquer.

## 3. Ce qui plaît, ce qui fâche

Ce qui plaît :

- un prix affiché, HT, avec ce qu'il comprend juste dessous (Evoliz, Henrri, Abby, Pennylane, Dougs) ;
- « Sans engagement », la résiliation en ligne, et « on ne paie que le mois commencé » (Dougs) ;
- des limites écrites en chiffres (Sellsy, Pennylane) ;
- le prix de chaque unité en plus, écrit à côté (Facilia, Qonto, Shine, Dext) ;
- l'accès du comptable compris (Axonaut, Evoliz) ;
- un prix qui ne grandit pas avec l'équipe (Facilia : « Le nombre d'utilisateurs dans Facilia est illimité » ; Dext : « quel que soit le nombre d'utilisateurs »).

Ce qui fâche :

- aucun prix (EBP, Zelty, L'Addition, Cashpad, Inqom, ACD, MyUnisoft ; Dext n'affiche pas le montant) ;
- « dès », « à partir de » et prix barrés (Dougs, Sage, Sellsy, Axonaut « Dès 58.2€/mois ») ;
- un prix qui change d'une page à l'autre (SumUp 39 ou 49 €, Sage, Tactill, Hiboutik, EBP) ;
- un engagement contradictoire (SumUp), un minimum de deux utilisateurs (Sellsy), un an d'engagement pour avoir le prix affiché (Tactill) ;
- une limite sans la suite (Sellsy, Pennylane, SumUp) ;
- un prix dans une autre monnaie (Odoo, en dollars canadiens ; Kash.click, en dollars) ;
- payer chaque personne de l'équipe (Axonaut : 97 € par utilisateur et par mois) ;
- une page de prix restée à l'état de modèle (Cashpad : « Some plan feature text »).

## 4. Formules proposées

### Ce que PILIQI peut limiter

Chaque limite lue chez un autre logiciel passe deux contrôles. Elle ne doit bloquer rien de la liste « Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais » (`abonnements.md` l. 67). Elle ne doit rien retirer de « Ce qu'a tout établissement, sans case » (`societe-et-etablissements.md` l. 117). Résultat :

| Limite lue ailleurs | Possible dans PILIQI ? | Pourquoi |
|---|---|---|
| Nombre de comptes ou d'utilisateurs (Sellsy, Henrri, Zoho) | Non | Ajouter une personne à l'équipe est « la gestion de l'équipe », que rien ne bloque (l. 67) ; l. 117 donne l'équipe à tout établissement. |
| Nombre de caisses (Tactill, Lightspeed) | Non | Les caisses personnelles sont « sans case » (l. 117) ; une caisse refusée empêcherait une vente. |
| Nombre de produits (Tactill : 300) | Non | Un produit suivi en stock naît de la validation d'une facture d'achat (`achats-et-stock.md` l. 22) : la limite bloquerait le traitement d'une facture reçue (l. 67). |
| Stockage (Sellsy, Evoliz, Dext) | Non | Les pièces se gardent dix ans (l. 117 ; `caisse-et-clotures.md` l. 110 ; C. com., L. 123-22). |
| Nombre de clients (FreshBooks) | Non | La facture d'un nouveau client professionnel ne se refuse pas (CGI, art. 289, I, 1, a). |
| Nombre de devis | Non | Les devis sont « sans case » (l. 117). |
| Nombre d'établissements | Sans objet | C'est l'unité payée. |
| Nombre de factures émises par mois | Oui | C'est le seul volume qui se compte sans rien bloquer, à condition qu'au-delà rien ne s'arrête : un supplément, jamais un refus (voir § 6). |

Les formules diffèrent donc par leur limite de factures, plus quatre fonctions de confort, et trois de plus si l'éditeur retient les propositions QL3, QL4 et QL8 de l'étude des logiciels (§ 10). Les 185 fonctions de l'inventaire ont chacune leur classe (tableau en fin d'étude) :

- 38 sont exigées par une loi : dans chaque formule ;
- 122 sont protégées par une règle de PILIQI : dans chaque formule ;
- 20 pourraient se réserver sans changer de règle ; Claude en réserve 4 et laisse les 16 autres partout ;
- 5 ne se réservent qu'en changeant une règle (le devis par lien, les relances, l'import de la banque, la comptabilité générale, la clôture de l'exercice). Claude ne propose pas de les changer : la comptabilité naît de chaque document dans sa transaction (`comptabilite.md` l. 25), le cabinet lié la lit, et la société a besoin de son FEC (LPF, L. 47 A).

### Les trois formules

| Formule | Prix HT par établissement compté et par mois | TTC à 20 % | TTC à 8,5 % | Limite de factures par établissement et par mois | En plus des fonctions communes | Pour qui |
|---|---|---|---|---|---|---|
| Légère | 15,00 € | 18,00 € | 16,28 € | 50 | — | artisans et indépendants qui facturent peu ; boutiques et restaurants, dont les tickets ne comptent pas |
| Étendue | 29,00 € | 34,80 € | 31,47 € | 300 | chiffres clés et graphiques (P11-02) ; page « Trésorerie » (P10-10) ; si l'éditeur les retient : ses semaines à venir (QL3), les quantités proposées depuis le stock bas (QL4) et la remise de fidélité (QL8) | commerces qui facturent des professionnels chaque jour ; sociétés de plusieurs établissements qui suivent leurs chiffres |
| Complète | 49,00 € | 58,80 € | 53,17 € | aucune | tout, et en plus l'API (P22-01) et le paiement en ligne (P23-01), si l'éditeur les accepte | grossistes, chantiers, ateliers qui facturent beaucoup ; sociétés qui relient PILIQI à d'autres outils |

- **Au-delà de la limite** : 0,20 € HT par facture, sans que le mois de l'établissement coûte jamais plus que ses mêmes jours et ses mêmes factures dans une formule plus haute (voir § 6).
- **Fonctions communes aux trois formules** : les 181 autres fonctions de l'inventaire, P01-01 à P26-04, hors P10-10, P11-02, P22-01 et P23-01. Elles comprennent la caisse sécurisée et ses clôtures, les factures, devis, acomptes et avoirs, le stock et les achats, la facture électronique et l'e-reporting, les charges et la TVA, toute la comptabilité et le FEC, les activités (restauration, hébergement, chantiers, location, livre de police), le lien avec le comptable et les échanges, les comptes et les caisses sans limite, l'export complet et le départ. Des onze fonctions proposées par l'étude des logiciels, huit iraient dans chaque formule si l'éditeur les retient : factures récurrentes, variantes, bon de commande, logo, indemnités kilométriques, bon de livraison, « Lien ouvert le … », « Écrire à l'éditeur » ; l'aide publique est pour tous, même sans compte (§ 10).
- **Si l'éditeur refuse l'API et le paiement en ligne**, la Complète a les fonctions de l'Étendue, sans limite de factures. Elle reste utile à qui facture plus de 400 fois par mois (voir les exemples du § 6).
- **Noms** : trois mots simples, qui disent la taille. Le script `outils/verifier_noms.py` les compare, sans accents ni majuscules, aux noms des formules lues : aucun n'est repris (`outils/verification-des-noms.txt`). Le mot « Base » est écarté, parce que SumUp et Hiboutik l'emploient pour leur formule gratuite.
- **Les prix** : la Légère suit l'exemple de l'éditeur (15 €, 50 factures). La Complète garde les 49 € des images déjà dessinées : les 50 pages qui montrent ce prix n'ont qu'à nommer la formule. L'Étendue tombe entre les deux. Ces prix se placent face aux logiciels lus :
  - Légère 15 € : Abby Plus 15 €, Pennylane Basique 14 €, sous Evoliz Essentielle 29 € ;
  - Étendue 29 € : Tactill Découverte 29 €, Evoliz Essentielle 29 € ;
  - Complète 49 € : Evoliz Avancée, Henrri VIP, Tactill Professionnel, SumUp Caisse Plus, tous à 49 € ; sous Lightspeed Basic 89 € et Innovorder Starter 79 € ;
  - aucun de ces logiciels n'a, au même prix, la caisse sécurisée, la facturation, le stock, la comptabilité et la facture électronique ensemble.
- **Aucune formule mise en avant** : le site aide à choisir par le nombre de factures du mois (idée 404), sans badge « populaire ».

### Ce que comptent les « 50 factures »

- Chaque facture de vente émise par l'établissement, de la série « FAC », compte une fois, le jour de son émission, au calendrier de l'établissement. Les factures aux particuliers comptent aussi, et chaque facture de situation compte : chacune facture le travail fait.
- Ne comptent jamais :
  - les tickets ;
  - les avoirs ;
  - les devis, les reçus d'acompte et les reçus de remboursement ;
  - la facture d'acompte, que la loi exige à chaque acompte reçu (CGI, art. 289, I, 1, c), puisque la facture finale de la même vente compte ;
  - la facture qui remplace une facture de la série « FAC » annulée par un avoir (facture rectificative). La transformation d'un ticket en facture n'en fait pas une : le ticket annulé n'est pas de la série « FAC ».
- La règle derrière ces exceptions : corriger une facture ou suivre la loi ne coûte jamais rien. Ce qui naît en plus d'une vente déjà comptée ne compte pas (CGI, art. 289, I, 5 : l'avoir vaut facture).
- La facture faite d'un ticket payé compte une fois. Le ticket ne comptait pas, et l'avoir d'annulation que la transformation émet ne compte pas (`documents-de-vente.md` l. 115). Sans cela, vendre en ticket puis transformer chaque ticket en facture ferait échapper toute la vente à la limite.
- Le compte est par établissement et par mois civil : chaque établissement a ses 50 factures. Un avoir ne fait pas baisser le compte, qui ne change jamais une fois écrit.

### L'unité payée

L'option a garde la règle : un prix par établissement compté (`abonnements.md` l. 24, l. 40), comme les logiciels de caisse. Les autres unités lues ne vont pas à PILIQI :

- par utilisateur : chaque vendeur coûterait, et la limite bloquerait la gestion de l'équipe (l. 67) ;
- par salarié ou par forme juridique : PILIQI ne lit pas la paie, et une société à dix établissements et une à un seul paieraient pareil ;
- par société : possible, en changeant l. 24 et l. 40 (option b de QA5).

## 5. Ce qu'aucune formule ne retire

Ces fonctions sont dans chacune des trois formules. Une limite ne les touche jamais.

| Ce qui reste | Loi | Ligne de règle |
|---|---|---|
| La caisse sécurisée, ses clôtures, le ticket Z, l'attestation | CGI, art. 286, I, 3° bis (CIBS, L. 216-40) ; art. 1770 duodecies : 7 500 € par logiciel ou système de caisse sans attestation | `caisse-et-clotures.md` l. 17 (tout établissement, même quand la loi ne l'exige pas) ; `societe-et-etablissements.md` l. 117 ; `abonnements.md` l. 67 |
| La réception des factures électroniques | CGI, art. 289 bis, I (réception par une plateforme agréée) ; art. 1737, IV bis (mise en demeure de trois mois, puis 500 €, puis 1 000 €) | `facture-electronique.md` l. 15 ; `abonnements.md` l. 67 |
| L'e-reporting | CGI, art. 290 et 290 A ; art. 1788 D : 500 € par transmission manquée, 15 000 € au plus par année civile | `facture-electronique.md` l. 101 ; `abonnements.md` l. 67 |
| L'émission électronique à la date d'obligation | CGI, art. 289 bis, I ; art. 1737, III : 50 € par facture, 15 000 € au plus par année civile | `facture-electronique.md` l. 17 (01/09/2026 pour les grandes entreprises et les ETI, 01/09/2027 pour les PME et les microentreprises) et l. 19 |
| L'émission de toute facture due, dès la réalisation | CGI, art. 289, I, 1, a et c, I, 3 (« La facture est, en principe, émise dès la réalisation de la livraison ou de la prestation de services », ou périodique au plus tard à la fin du mois) et I, 5 ; art. 1737, I, 3 : amende de 50 % du montant de la transaction, 5 % si elle est comptabilisée, le client professionnel solidaire ; BOI-TVA-DECLA-30-20-10, § 20, 30 et 120 | `documents-de-vente.md` ; `societe-et-etablissements.md` l. 117 |
| Les mentions obligatoires | CGI, art. 289, II ; annexe II, art. 242 nonies A ; art. 1737, II : 15 € par omission, au plus le quart du montant | `documents-de-vente.md` (mentions) |
| La conservation dix ans | C. com., L. 123-22 ; LPF, L. 102 B ; CGI, art. 289, I, 4 (« L'assujetti doit conserver un double de toutes les factures émises ») | `caisse-et-clotures.md` l. 110 ; `societe-et-etablissements.md` l. 117 (« archivage dix ans ») |
| Les droits des personnes | RGPD, art. 12, § 3 (réponse dans le mois) et art. 15 (accès) | `donnees-personnelles.md` l. 18, l. 21 et l. 28 ; `abonnements.md` l. 67 |
| Le contrat de sous-traitance | RGPD, art. 28 | `donnees-personnelles.md` l. 37 |
| L'export complet et le départ | — | `abonnements.md` l. 67 et l. 76 ; `donnees-personnelles.md` l. 28 (accès et portabilité) et l. 50 |
| Le FEC | LPF, L. 47 A | `comptabilite.md` l. 13 |
| Le livre de police | C. pén., art. 321-7 | `livre-de-police-et-occasion.md` l. 16 et l. 29 |
| La TVA sur la marge, l'état récapitulatif, les preuves d'exonération | CGI, art. 297 A, 289 B, 262 ter et 262, I | `prix-et-tva.md` l. 140 ; `territoires-et-ventes-hors-de-france.md` l. 51, l. 81 et l. 115 |
| La taxe de séjour | CGCT, L. 2333-29 et suivants | `hebergement-chantiers-location.md` l. 42 |
| Le livre des recettes du micro-entrepreneur | CGI, art. 50-0 et 102 ter ; C. com., L. 123-28 | `emails-audit-fichiers.md` l. 61 |
| Tout ce que la liste « Ni un impayé… » protège : la clôture de caisse et le ticket Z, l'e-reporting, la réception des factures, l'accusé de réception d'une rétractation, la consultation et le téléchargement de tout document, registre et journal, l'export complet, le départ et son attestation, la réponse à une demande d'une personne, les effacements à leur terme, la gestion de l'équipe et le paiement du reste dû | — | `abonnements.md` l. 67 |
| Tout « Ce qu'a tout établissement, sans case » : services, articles fabriqués, devis, acomptes, factures, avoirs, paiements, relances, caisse sécurisée, caisses personnelles, clôtures, débours, lignes exonérées, ventes hors de France, facture électronique et e-reporting, charges, équipe, postes reconnus, téléchargements, archivage dix ans | — | `societe-et-etablissements.md` l. 117 |
| Ce que lisent et font le cabinet lié et l'expert-comptable déclaré pour les obligations du client (pièces, TVA, FEC, échanges) | — | nouvelle ligne proposée (`regles-proposees.md`) |

### Lois citées et comment elles ont été lues

| Texte | Lecture |
|---|---|
| CGI, art. 289 (I, 1, a et c ; I, 3 ; I, 4 ; I, 5 ; II) | lu (CGI consolidé du 21/11/2026) ; et lu (BOFiP) : BOI-TVA-DECLA-30-20-10, § 20, 30, 40 et 120 |
| CGI, art. 289 bis, 290 et 290 A | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 1737 (I, 3 ; II ; III ; IV bis), 1770 duodecies et 1788 D | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 286, I, 3° bis | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 297 A, 289 B, 262 ter et 262 | lu (CGI consolidé du 21/11/2026) |
| CGI, art. 50-0 et 102 ter | lu (CGI consolidé du 21/11/2026) |
| LPF, L. 47 A et L. 102 B | lu (LPF consolidé du 27/11/2026) |
| BOI-TVA-DECLA-30-20-10 | lu (BOFiP, bofip.impots.gouv.fr/node/2137, version du 25/09/2019) |
| CGI, annexe II, art. 242 nonies A | cité d'après `abonnements.md` l. 42 |
| CIBS, L. 216-40 | cité d'après `caisse-et-clotures.md` l. 152 |
| C. com., L. 123-22 | cité d'après `caisse-et-clotures.md` l. 112 et `abonnements.md` l. 49 |
| C. com., L. 123-28 | cité d'après `comptabilite.md` l. 88 |
| C. com., L. 442-1, I, 2° ; C. civ., art. 1171 | cité d'après `abonnements.md` l. 75 |
| C. pén., art. 321-7 | cité d'après `societe-et-etablissements.md` l. 136 |
| CGCT, L. 2333-29 | cité d'après `hebergement-chantiers-location.md` l. 33 |
| RGPD, art. 12, § 3 et art. 15 | cité d'après `donnees-personnelles.md` l. 21 et l. 28 |
| RGPD, art. 28 | cité d'après `donnees-personnelles.md` l. 36, l. 37 et l. 50 |

## 6. Ce qui se passe à la limite

**Rien ne s'arrête.**

- La facture au-delà de la limite s'émet comme les autres, sans question ni attente. Une facture due à un professionnel ne se refuse jamais (CGI, art. 289, I, 1, a). Elle ne se repousse pas au mois suivant non plus : elle s'émet dès la réalisation, ou au plus tard à la fin du mois pour une facture périodique (art. 289, I, 3). Ne pas la délivrer coûte 50 % du montant, 5 % si la transaction est comptabilisée (art. 1737, I, 3). Cette amende ne vise pas les ventes au détail aux particuliers (art. 1737, I, dernier alinéa), mais un particulier qui demande sa facture l'obtient aussi.
- Une vente à la caisse ne se bloque jamais : les tickets ne comptent pas.
- Le vendeur ne voit rien de la limite. Aucun écran d'un établissement ne montre l'abonnement (`abonnements.md` l. 34).

**Option a : un supplément plafonné.**

- Chaque facture au-delà de la limite ajoute 0,20 € HT au mois de son établissement.
- Le mois de cet établissement ne coûte jamais plus que ses mêmes jours comptés et ses mêmes factures dans une seule formule plus haute que la plus basse qu'il a eue ce mois-là.
- Le supplément s'imprime sous la ligne de l'établissement, sur la facture de PILIQI, avec le nombre de factures au-delà et le plafond appliqué. Il prend la TVA du territoire de l'établissement (l. 45).

Exemples, calculés en centimes entiers par `outils/exemples.py` :

```
Prix TTC d'un mois entier, TVA de la ligne arrondie une fois :
  Légère : 15,00 € HT ; 20 % : 18,00 € ; 8,5 % : 16,28 € ; sans TVA : 15,00 € ; limite 50
  Étendue : 29,00 € HT ; 20 % : 34,80 € ; 8,5 % : 31,47 € ; sans TVA : 29,00 € ; limite 300
  Complète : 49,00 € HT ; 20 % : 58,80 € ; 8,5 % : 53,17 € ; sans TVA : 49,00 € ; limite None

Un établissement compté 31 jours sur 31 :
  Légère, 40 factures : ligne 15,00 € + supplément 0,00 € (0 au-delà) = 15,00 €
  Légère, 50 factures : ligne 15,00 € + supplément 0,00 € (0 au-delà) = 15,00 €
  Légère, 51 factures : ligne 15,00 € + supplément 0,20 € (1 au-delà) = 15,20 €
  Légère, 80 factures : ligne 15,00 € + supplément 6,00 € (30 au-delà) = 21,00 €
  Légère, 100 factures : ligne 15,00 € + supplément 10,00 € (50 au-delà) = 25,00 €
  Légère, 120 factures : ligne 15,00 € + supplément 14,00 € (70 au-delà) = 29,00 €
  Légère, 150 factures : ligne 15,00 € + supplément 14,00 € (100 au-delà) = 29,00 €
  Légère, 300 factures : ligne 15,00 € + supplément 14,00 € (250 au-delà) = 29,00 €
  Légère, 301 factures : ligne 15,00 € + supplément 14,20 € (251 au-delà) = 29,20 €
  Légère, 400 factures : ligne 15,00 € + supplément 34,00 € (350 au-delà) = 49,00 €
  Légère, 500 factures : ligne 15,00 € + supplément 34,00 € (450 au-delà) = 49,00 €
  Légère, 1000 factures : ligne 15,00 € + supplément 34,00 € (950 au-delà) = 49,00 €
  Étendue, 40 factures : ligne 29,00 € + supplément 0,00 € (0 au-delà) = 29,00 €
  Étendue, 300 factures : ligne 29,00 € + supplément 0,00 € (0 au-delà) = 29,00 €
  Étendue, 301 factures : ligne 29,00 € + supplément 0,20 € (1 au-delà) = 29,20 €
  Étendue, 400 factures : ligne 29,00 € + supplément 20,00 € (100 au-delà) = 49,00 €
  Étendue, 500 factures : ligne 29,00 € + supplément 20,00 € (200 au-delà) = 49,00 €
  Étendue, 1000 factures : ligne 29,00 € + supplément 20,00 € (700 au-delà) = 49,00 €

Vérification au centime : 118118 cas (mois de 28 à 31 jours, chaque nombre de jours comptés, de 0 à 1 000 factures) ; aucune formule ne coûte jamais plus qu'une formule plus haute.

Un établissement compté 4 jours sur 31 en Légère, 60 factures (le cas qui demande le plafond en centimes arrondis) :
  ligne 1,94 € + supplément 1,80 € = 3,74 € ; Étendue, mêmes jours : 3,74 €

Un établissement compté 12 jours sur 30 (ouvert le 19) en Légère, 90 factures :
  ligne 6,00 € (15,00 × 12 ÷ 30) + supplément 5,60 € (40 × 0,20 € = 8,00 €, plafonné à l'Étendue sur 12 jours, 11,60 €) = 11,60 €

Changement de formule le 20 d'un mois de 31 jours (Légère du 1er au 19, Étendue du 20 au 31) :
  ligne : (15,00 × 19 + 29,00 × 12) ÷ 31 = 633,00 € ÷ 31, arrondi une fois : 20,42 €
  passage à une formule plus petite le 20 (Étendue jusqu'au 20 inclus, Légère dès le 21) :
  ligne : (29,00 × 20 + 15,00 × 11) ÷ 31 = 745,00 € ÷ 31, arrondi une fois : 24,03 €
```

Pourquoi ce choix :

- Le prix suit l'usage, sans saut. La 51e facture coûte 0,20 €, pas 14 €.
- Le plafond garantit qu'on ne paie jamais plus qu'en choisissant soi-même la formule du dessus. Un supplément sans plafond ressemblerait à une pénalité, et une clause qui crée un déséquilibre significatif est fautive (C. com., L. 442-1, I, 2° ; C. civ., art. 1171). Le seul tarif lu qui fait payer chaque facture au-delà d'un quota, Facilia, demande 1 € HT par facture, sans plafond.
- La règle du jour reste vraie : « l'abonnement suit la formule en vigueur chaque jour » (l. 24). Faire passer la seule ligne d'un établissement à la formule du dessus mettrait deux formules dans la même société le même jour, ce que l. 24 ne permet pas. Faire passer toute la société ferait payer aux autres établissements l'activité d'un seul (option c de QA3).
- Le supplément est une ligne de prix de la formule datée. Il se dit avant le choix : page publique, écran du choix, conditions générales. Il « ne naît qu'avec la formule acceptée » (l. 24). Ce n'est pas une hausse de prix (l. 75). Un nouveau montant du supplément, ou une nouvelle limite, est une nouvelle formule datée, annoncée trois mois avant, jamais dans les douze mois qui suivent la validation.

**La société est prévenue avant.**

- Qui est prévenu : le propriétaire et l'administrateur qui a accès à tous les établissements, et eux seuls (l. 33 à 36, l. 68).
- Où : l'« À faire » de l'espace de la société, un bandeau sur la page « Abonnement », un e-mail.
- Quand, pour chaque établissement : à 80 % de la limite (40 sur 50, 240 sur 300), à la limite, puis à la première facture au-delà. Un seul e-mail par seuil et par mois.
- Texte, par exemple : « Boutique du port a émis 40 des 50 factures de la formule Légère ce mois-ci. Au-delà, chaque facture coûte 0,20 € HT, sans que le mois dépasse le prix de la formule Étendue. »
- Le nom de l'établissement ne s'écrit que pour qui voit toute la société (l. 68).
- Aucun écran d'un établissement, aucun vendeur, aucun responsable n'est prévenu. Le comptable ne voit rien non plus (l. 35).

**Rien ne se recalcule.**

- Le compte s'écrit à l'émission, dans la transaction qui prend le numéro, sous le verrou de la série (`documents-de-vente.md` l. 35).
- Il est tenu par établissement et par jour, dans une table de totaux de l'établissement. Il ne change jamais ensuite.
- La facture de PILIQI se fait une seule fois, le 1er du mois suivant, depuis ce compte et les jours comptés, sans lire aucun document (l. 84, à compléter).

## 7. Le cabinet

Ce qu'on lit ailleurs :

- Les logiciels des cabinets font payer par dossier :
  - Pennylane : 8 € HT par dossier et par mois, 2 € pour une SCI ou une LMNP, remise de 0 à 20 % selon le volume du cabinet ;
  - Tiime Expert : 6,99 € par dossier (article de 2024, non confirmé en 2026) ;
  - Dext : prix dégressif par dossier, montant non affiché ;
  - MyUnisoft : 15 à 25 € selon un comparateur, non selon l'éditeur ;
  - Inqom et ACD : aucun prix.
- Chez Pennylane, le cabinet paie les plans « collaboratifs » de ses clients.

Ce que disent les règles de PILIQI :

- un cabinet est une société et paie ses établissements (l. 29) ;
- chaque client paie le sien (l. 29) ;
- sans établissement ouvert mais avec au moins un lien actif, le cabinet paie une ligne « Espace du cabinet » au prix d'un établissement de sa formule (l. 28).

**Option a : aucune formule à part.**

- Le cabinet choisit la Légère, l'Étendue ou la Complète, comme toute société.
- Chaque formule a toutes les fonctions du cabinet : son espace, ses dossiers liés et non liés, la production, les échanges, la paie, les livrables, les honoraires à facturer (P13 à P18, côté comptable). Elles portent des obligations du cabinet : la lettre de mission, la vigilance et sa conservation (`equipe-du-cabinet.md`), la conservation des échanges (`echanges-cabinet-client.md` l. 25).
- Sa limite est celle de tous : les factures de ses établissements. Un cabinet qui facture chaque mois ses honoraires à 50 clients ou plus dépasse la limite de la Légère, et le plafond le ramène au prix de l'Étendue ou de la Complète.
- La ligne « Espace du cabinet » coûte le prix d'un établissement de sa formule, sans supplément (la ligne n'a pas d'établissement, donc aucune facture) :
  - 15 € en Légère ;
  - 29 € en Étendue ;
  - 49 € en Complète.
- Aucun prix par dossier : chaque client paie son propre abonnement.
- **Nouvelle ligne** : la formule d'une société ne change jamais ce que lisent ou font son cabinet lié et son expert-comptable déclaré. Une société en Légère a le même cabinet qu'une société en Complète. Les chiffres clés et les graphiques ne se montrent jamais au comptable (`tableau-de-bord.md` l. 84), et aucune fonction réservée ne sert une obligation du client. Le cabinet lit donc tout ce qu'il faut pour les obligations de son client : pièces, TVA, FEC, échanges.

**Le risque, et l'option b.**

- Les dossiers non liés ne paient rien, mais coûtent à l'éditeur : comptabilité gardée dix ans, factures reçues d'autres plateformes (`facture-electronique.md` l. 28), FEC.
- L'option b de QA6 ajoute une ligne de prix à la formule du cabinet : 2 € HT par dossier non lié et par mois, au-delà de dix. C'est sous Pennylane (8 €) et Tiime (6,99 €). Cette ligne naît avec la formule acceptée (l. 24).

## 8. Le passage d'une formule à l'autre

**Qui.** Le propriétaire seul, la double authentification redemandée, jamais depuis un poste reconnu, comme pour résilier (l. 58). Le geste porte son jeton et s'inscrit au journal d'audit. L'administrateur de tous les établissements lit la formule, sans bouton.

**À la validation.**

- Le propriétaire choisit sa formule pendant les premières étapes. Il peut en changer jusqu'à la validation. Sans choix, c'est la Légère.
- L'écran « Votre abonnement commence » montre la formule, sa limite, le supplément, le prix HT et TTC par établissement, les établissements comptés et la date de la première facture (l. 30).

**Monter.**

- Le changement prend effet aujourd'hui. Ce jour compte déjà à la nouvelle formule.
- Les fonctions s'ouvrent aussitôt.

**Descendre.**

- Le changement prend effet à la fin du jour choisi, aujourd'hui ou plus tard, comme une résiliation (l. 71). Il s'annule jusqu'à cette date.
- Les fonctions restent jusqu'à la fin du jour choisi.
- Ensuite, rien ne s'efface :
  - les graphiques, les chiffres clés et la « Trésorerie » se cachent, et leurs tables de totaux continuent ;
  - les jetons de l'API se suspendent, et chaque appel reçoit un refus clair ;
  - aucun nouveau lien de paiement ne part, mais un lien déjà envoyé reste payable par le client ;
  - si l'éditeur les retient : les semaines à venir se cachent avec la « Trésorerie » ; « Proposer depuis le stock bas » se cache, mais une commande déjà faite reste lisible et se reprend dans une facture d'achat ; la caisse ne propose plus la remise de fidélité, et les remises faites restent sur leurs documents.
- Avant la confirmation, l'écran dit ce que le mois en cours coûtera. Par exemple : « Ce mois-ci, Boutique du port a déjà émis 120 factures : chaque nouvelle facture y coûtera 0,20 € HT, sans que le mois dépasse le prix de l'Étendue. »

**Les quatre règles respectées.**

- « Une nouvelle formule datée » (l. 24) : les formules ne changent jamais. La société change de formule, c'est-à-dire qu'une nouvelle période datée de son abonnement commence (du …, au …). Un nouveau prix, une nouvelle limite ou un nouveau supplément fait une nouvelle formule datée.
- « L'abonnement suit la formule en vigueur chaque jour » (l. 24) : chaque jour a une seule formule pour toute la société. Le jour du changement compte à la plus haute des deux.
- La facture se fait une seule fois, ligne par ligne (l. 40). La ligne de chaque établissement additionne ses jours de chaque formule et s'arrondit une fois. Par exemple :
  - Légère jusqu'au 19, Étendue dès le 20, dans un mois de 31 jours : (15,00 × 19 + 29,00 × 12) ÷ 31 = 20,42 € ;
  - Étendue jusqu'au 20, Légère dès le 21 : (29,00 × 20 + 15,00 × 11) ÷ 31 = 24,03 €.
  - Chaque facture du mois se juge à la limite de la formule du jour de son émission. Le plafond compare avec les formules plus hautes que la plus basse du mois. Monter le dernier jour du mois n'efface donc pas le supplément des jours d'avant.
- Aucune hausse dans les douze mois (l. 75). Pendant les douze mois qui suivent sa validation, la société garde, pour chaque formule, le prix, la limite et le supplément en vigueur à sa validation, même si elle change de formule. Une limite plus basse vaut une hausse : une nouvelle limite, comme un nouveau supplément, est une nouvelle formule datée, annoncée trois mois avant. Monter est son choix, pas une hausse ; la règle des douze mois vise les prix que fixe l'éditeur.

**Réactiver.** Une société résiliée qui se réactive (l. 74) reprend sa dernière formule ; elle peut en choisir une autre sur la même fenêtre.

## 9. Les écrans

Le détail, page par page, est dans `pages-a-redessiner.json`.

**Pages qui montrent le prix de 49 €.** `outils/relever_49.py` lit le texte visible de chaque page de `en-cours/`, hors `depart-*`. Il garde « 49 € » quand un mot de l'abonnement est tout près. Résultat :

- 50 pages au sens strict ;
- 48 où le prix est dans la page, 2 où il n'est que dans l'annotation (E24.3 et sa copie 1d) ;
- 3 pages écartées, parce que leur 49 € est un autre montant (N4.7, R14.1, R23.1) ;
- un relevé large, qui cherche « 49 € » partout, trouve 184 pages, parce qu'il prend aussi 126,49 € ou 1 249,00 € : ce chiffre ne compte pas.

**Pages qui changent sans montrer 49 €.** `outils/relever_pages.py` cherche aussi le prix unique (« Un seul prix », « tout compris »), son TTC (58,80 €, 53,17 €), les exemples chiffrés, « par établissement et par mois » et « le prix de l'abonnement ». Il écarte les relevés de banque (« CB EMBALLAGES EXPRESS », − 58,80 €). Il trouve 12 pages de plus.

**Hypothèse qui garde les montants.** La société des exemples déjà dessinés passe en Complète, à 49 € HT. Ses factures, ses TTC et ses restes dus restent alors justes. Seuls changent le nom de la formule et l'en-tête du prix unique.

**Comptes.**

- 62 pages existantes touchées, en 22 écrans :
  - 56 à redessiner, dont les 50 qui montrent 49 € ;
  - 6 à relire seulement (EM24.2, EM24.3, EM24.4, EM24.6, E25.3 et sa copie), dont les montants restent justes en Complète.
- Le relevé large de 102 pages, une fois retirées les fausses alertes (banque, CA3, DSN, « qui paie » de C8.1, dépôt-vente), revient à ces 62.

**Fonctions proposées par l'étude des logiciels.** Leurs écrans se dessinent avec elles, hors de ce compte. Trois ont un état de plus, en Légère : l'onglet « Semaines à venir » (QL3), le bouton « Proposer depuis le stock bas » (QL4) et la remise de fidélité proposée à la caisse et à la facture (QL8) n'y paraissent pas.

**14 nouvelles pages.**

- les premières étapes avec « Choisir votre formule » ;
- la fenêtre du choix avant la validation ;
- la fenêtre « Changer de formule », pour monter et pour descendre ;
- le refus depuis un poste reconnu ;
- la page « Abonnement » avec une descente à venir ;
- la page « Abonnement » avec la limite proche ;
- la page « Abonnement » au-delà de la limite ;
- les deux lignes de l'« À faire » ;
- la facture de PILIQI avec un supplément ;
- la facture de PILIQI avec deux formules dans le mois ;
- les trois e-mails : limite proche, limite dépassée, formule changée.

Par écran :

| Écran | Ce qui change |
|---|---|
| SP8 « Abonnements » (page publique) | La phrase « 49 € HT par établissement ouvert et par mois, tout compris » devient le tableau des trois formules : prix HT et TTC (20 %, 8,5 %, sans TVA), limite, supplément et plafond, fonctions en plus. Le calculateur demande les établissements et les factures du mois. Il donne le prix de chaque formule, sans appeler le serveur. « Tout est dans le prix » devient « Dans chaque formule » : la liste du § 5. « Comptes et caisses sans limite » reste. L'exemple chiffré passe aux trois formules. |
| SP1 « Accueil » | Le prix de 49 € devient « Trois formules : 15 €, 29 € ou 49 € HT par établissement et par mois », sans « dès ». |
| E24.1 « Votre abonnement commence » (propriétaire, administrateur, copies 1c et 1d) | Le nom de la formule, sa limite, le supplément et son plafond ; le lien « Changer de formule » jusqu'à la validation. |
| E24.8 « Premières étapes » | Une étape « Choisir votre formule ». |
| N24.1 « Abonnement », 15 états et 4 copies (1c, 1d) ; l'état « compte sans accès » ne change pas | L'en-tête « Un seul prix, sans limite… » devient la carte de la formule. Elle montre le nom, le prix, la limite, puis le compte du mois de chaque établissement (« 32 factures sur 50 »). Elle a le bouton « Changer de formule » pour le propriétaire seul. |
| N24.1 limite proche, limite dépassée (nouveaux états) | Le bandeau et le compte de chaque établissement. |
| Fenêtre « Changer de formule » (nouvelle) | Les trois formules, ce que coûtera le mois en cours, la date d'effet, la double authentification. |
| E24.5 « Établissements comptés ce mois » | Le montant prévu dit la formule et le supplément prévu à ce jour. |
| E24.6 « À faire » | Les lignes « limite proche » et « limite dépassée ». |
| N24.2 et N24.6 « Factures de PILIQI », facture et avoir | La ligne nomme la formule ; une ligne « Factures au-delà de la limite » ; une ligne à deux formules quand la société en a changé. |
| N25.16 (éditeur) | L'avoir et la vue du mois avec la formule et le supplément. |
| E24.9 « Conditions générales » | La partie « Abonnement » nomme les trois formules, leurs limites, le supplément, son plafond, et la règle du changement de formule. |
| EM24.1, EM24.11, nouveaux e-mails de la limite | Le prix de la formule ; la limite proche et la limite dépassée. |
| N24.3, N24.4, N24.5 | L'en-tête de la page « Abonnement » derrière la fenêtre, et le prix de la formule à la réactivation. |
| E25.3, R24.1, R24.2 | Le TTC de 58,80 € devient celui de la formule. Les pages du cabinet nomment la formule de son « Espace du cabinet ». |

## Ce qui reste douteux

- **Les montants sont des propositions de Claude.** 15, 29, 49 €, 50 et 300 factures, 0,20 € par facture : seul l'exemple de l'éditeur (15 €, 50 factures) vient de lui. Tout attend son accord écrit (Q24.1).
- **Les tickets ne comptent pas.** Une boutique ou un restaurant qui vend surtout au ticket reste en Légère, à 15 €, même avec une grosse activité. C'est l'exemple de l'éditeur (« 50 factures »), mais c'est un manque à gagner possible. Si l'éditeur les retient, la remise de fidélité (QL8) et les quantités proposées depuis le stock bas (QL4), réservées à l'Étendue, donnent aux boutiques une raison de monter, sans rien bloquer ; réserver aussi les variantes (QL2, option d de QA10) en donnerait une de plus au commerce de mode.
- **Les fonctions de l'étude des logiciels** ne prennent leur place que si l'éditeur retient chacune (QL1 à QL10 et QL16). Leur rang dans les formules est une proposition de Claude, comme les montants.
- **Le plafond est juste, mais long à expliquer.** « Jamais plus que la formule du dessus » se dit en une phrase. Le calcul, lui, compare plusieurs formules à la fin du mois. Les conditions générales et la facture doivent le montrer simplement (une ligne « plafond appliqué »).
- **Certains prix sont lus par recherche** : Tactill, Hiboutik, Zelty, Tiller, EBP, Sage, MyUnisoft, Tiime Expert (prix de 2024). Odoo est lu en dollars canadiens. Deux pages se contredisent : SumUp (39 ou 49 €) et Sage.
- **Les lois** du CGI et du LPF ont été lues dans l'édition consolidée du 21/11/2026 (CGI) et du 27/11/2026 (LPF), Légifrance refusant la lecture automatique ; les autres textes sont cités d'après les règles (tableau de la fin du § 5). La page du BOFiP sur l'article 289 est la version du 25/09/2019, que le texte actuel de l'article confirme.
- **Hors des formules : la suspension pour impayé.** Elle a les effets de toute suspension (`abonnements.md` l. 64) : lecture seule, « plus aucune vente » (`societe-et-etablissements.md` l. 18, décision de l'éditeur du 10/12/2026). Pendant ce temps, une facture due à un professionnel ne s'émet pas dans PILIQI. Cette décision de l'éditeur ne change pas ici ; elle mérite seulement son regard au vu de l'article 289, I, 3 du CGI.

## 10. Les 185 fonctions et leur formule

Produit par `outils/classer_fonctions.py` depuis l'inventaire du 14/12/2026 (`site-public/tout/inventaire.md`). Le script s'arrête si une fonction n'a pas de classe.

Fonctions classées : 185 (règle : 122, loi : 38, réservable : 20, changement de règle : 5).

Fonctions que Claude réserve à une formule : 4 (P10-10 → Étendue et Complète, P11-02 → Étendue et Complète, P22-01 → Complète (si l'éditeur accepte l'API), P23-01 → Complète (si l'éditeur accepte le prestataire)).

| N° | Qui | Fonction | Classe | Loi ou ligne | Formules |
|---|---|---|---|---|---|
| P01-01 | Société | Chaque établissement vend, facture, encaisse, achète et suit son stock selon les activités qu'il coche. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») ; CGI, art. 289, I, 1, a et 3 ; art. 1737, I, 3 | toutes |
| P01-02 | Société | Le propriétaire crée ses administrateurs, leur ouvre tous les établissements ou une sélection et coche leurs autorisations. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la gestion de l'équipe) | toutes |
| P01-03 | Société | Le propriétaire et le responsable créent les vendeurs et les observateurs de l'établissement et cochent leurs autorisations. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la gestion de l'équipe) | toutes |
| P01-04 | Société | Le propriétaire ne vend que dans les établissements où il coche « Je vends moi-même ici ». | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P01-05 | Société | Le propriétaire et les administrateurs suivent, depuis l'espace de la société, les totaux et ce qui reste à faire de chaque établissement. | règle | `abonnements.md` l. 36 (l'« À faire » dit ce que l'abonnement attend) | toutes |
| P01-06 | Société | Le journal d'audit, en ajout seul et chaîné, se consulte par le propriétaire seul. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (consultation de tout journal) | toutes |
| P01-07 | Comptable | Ni le cabinet lié ni l'expert-comptable déclaré n'ouvrent le panneau d'un établissement ; le serveur le refuse. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P01-08 | Comptable | Chaque geste du comptable chez le client se fait à son nom ; dans un établissement, il se nomme « votre comptable » suivi du nom de la personne. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-01 | Société | La société s'inscrit avec son SIREN, son type, l'adresse et le mot de passe de son propriétaire. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-02 | Société | Un courrier recommandé part au représentant légal, au siège ; son code valide la société. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-03 | Société | Avant la validation, la société prépare tout, sans aucune opération réelle. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-04 | Société | Chaque compte a un identifiant de 8 chiffres tiré au hasard. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-05 | Société | La double authentification par application, avec dix codes de secours. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-06 | Comptable | Le cabinet vérifié invite une entreprise : elle naît validée, sans courrier. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P02-07 | Comptable | L'expert-comptable déclaré reçoit un lien de 7 jours pour choisir son mot de passe. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P02-08 | Comptable | La double authentification est obligatoire pour tout compte d'un cabinet, proposée à l'expert-comptable déclaré. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P03-01 | Société | La société choisit son régime de TVA, exigé avant toute opération réelle d'un établissement d'un territoire de la TVA. | loi | CGI, art. 293 B et suivants (régime) ; `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») | toutes |
| P03-02 | Société | Une loi publiée s'applique d'elle-même à sa date. | loi | lois publiées (protocole 9 du projet) | toutes |
| P03-03 | Société | Chaque établissement prend les taux de son territoire. | loi | CGI, art. 278 et suivants, 294 et 296 (taux des territoires) | toutes |
| P03-04 | Comptable | Chaque réglage fiscal que le client enregistre se signale de lui-même dans le fil du dossier et l'« À faire » du comptable. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P03-05 | Comptable | Le cabinet lit l'identité légale, le type et les réglages fiscaux communs de son client. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P04-01 | Société | L'équipe crée un client depuis la vente, sans la quitter. | règle | CGI, art. 289, I, 1, a et 3 ; art. 1737, I, 3 (la facture d'un nouveau client ne se refuse pas) | toutes |
| P04-02 | Société | Clients et services s'importent par un fichier CSV dans un établissement, les fournisseurs dans l'espace de la société. | réservable | `catalogue.md` l. 75 ; l'import aide l'arrivée d'une société : le réserver la freinerait | toutes |
| P04-03 | Société | Les fournisseurs sont ceux de la société et se proposent dans chaque établissement. | règle | `catalogue.md` l. 82 (fournisseurs de la société) | toutes |
| P04-04 | Société | Tout établissement crée ses services et ses articles fabriqués, sans stock. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») | toutes |
| P04-05 | Société | Le n° de TVA d'un client de l'Union se vérifie sur VIES à l'émission d'une facture exonérée. | loi | CGI, art. 262 ter (livraison exonérée dans l'Union) | toutes |
| P04-06 | Comptable | Le comptable ne voit ni les fiches des clients, des fournisseurs, des produits ou des services, ni les devis. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P05-01 | Société | Une facture d'achat saisie à la main porte la pièce du fournisseur, PDF ou photo. | loi | C. com., L. 123-22 ; LPF, L. 102 B ; CGI, art. 289, I, 4 (pièce justificative) | toutes |
| P05-02 | Société | Un produit suivi en stock naît de la validation d'une facture d'achat, d'un inventaire d'ouverture ou du livre de police. | règle | `achats-et-stock.md` l. 22 et rappel du projet (naissance d'un produit suivi en stock) | toutes |
| P05-03 | Société | Le prix de vente se calcule une fois, quand l'achat ou l'inventaire enregistre le produit, et s'arrondit selon le barème. | règle | `prix-et-tva.md` l. 22 (calcul une seule fois) | toutes |
| P05-04 | Société | L'inventaire d'ouverture reprend le stock existant avec son coût. | loi | C. com., L. 123-12 (inventaire) | toutes |
| P05-05 | Société | Le grand livre du stock garde chaque mouvement avec son document. | règle | `achats-et-stock.md` l. 61 (chaque mouvement garde son document) | toutes |
| P05-06 | Société | L'état du stock à une date se donne en PDF et en Excel. | loi | C. com., L. 123-12 (inventaire, stocks de clôture) | toutes |
| P05-07 | Société | La carte « Achats à vérifier » montre les pièces en double d'un même fournisseur. | réservable | `tableau-de-bord.md` l. 42 ; elle évite de payer deux fois une même pièce | toutes |
| P05-08 | Société | « Achats et dépenses » réunit dans l'espace de la société les achats et les charges que la personne voit. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (consultation de tout document) | toutes |
| P05-09 | Comptable | Le comptable lit les factures d'achat et les avoirs fournisseur, avec le fichier reçu du fournisseur. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P05-10 | Comptable | Le comptable lit le stock de chaque établissement ouvert à toute date, sans jamais le compter ni le changer. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P06-01 | Société | Une vente se règle en un ou plusieurs modes. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (paiements) | toutes |
| P06-02 | Société | Une facture émise ne change plus et se corrige par un avoir. | loi | CGI, art. 289, I, 5 (l'avoir vaut facture) ; `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») | toutes |
| P06-03 | Société | Toute vente se calcule une seule fois, ligne par ligne. | règle | `prix-et-tva.md` l. 72 (calcul une seule fois) | toutes |
| P06-04 | Société | Un ticket payé devient une facture d'un seul geste. | loi | CGI, art. 289, I, 1, a et 3 ; art. 1737, I, 3 (le client professionnel a droit à sa facture) | toutes |
| P06-05 | Société | Un acompte reçu se déduit de la facture finale. | loi | CGI, art. 289, I, 1, c (facture d'acompte) | toutes |
| P06-06 | Société | Un retour donne un avoir ; pour le reste, le vendeur coche « Avoir » ou « Remboursement », que PILIQI note sans opération de banque. | loi | CGI, art. 289, I, 5 ; `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») | toutes |
| P06-07 | Société | L'établissement clôture sa journée par un bouton : ticket Z, même à zéro. | loi | CGI, art. 286, I, 3° bis (CIBS, L. 216-40) et 1770 duodecies ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») | toutes |
| P06-08 | Société | Chaque mois et chaque exercice ont leur clôture signée. | loi | CGI, art. 286, I, 3° bis (CIBS, L. 216-40) et 1770 duodecies | toutes |
| P06-09 | Société | Chaque établissement reçoit l'attestation individuelle de l'éditeur. | loi | CGI, art. 286, I, 3° bis (CIBS, L. 216-40) et 1770 duodecies | toutes |
| P06-10 | Société | « Ventes » et « Recettes » de l'espace de la société résument les documents des établissements de la personne. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (consultation de tout document) | toutes |
| P06-11 | Comptable | Le comptable lit factures, tickets, paiements, avoirs et clôtures, sous les cases que le client coche. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P07-01 | Société | Le client reçoit son devis par un lien et y répond. | changement de règle | à changer : `societe-et-etablissements.md` l. 117 (« devis ») et `devis.md` l. 38 | toutes (Claude ne propose pas de changer la règle) |
| P07-02 | Société | Un devis accepté devient une facture, une seule fois. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (devis, factures) | toutes |
| P07-03 | Société | Chaque envoi d'un document par e-mail se garde, avec son PDF et son état de remise. | règle | `emails-audit-fichiers.md` l. 23 (envoi gardé) ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») | toutes |
| P07-04 | Société | Les relances partent d'elles-mêmes aux professionnels, aux particuliers seulement si on le coche. | changement de règle | à changer : `societe-et-etablissements.md` l. 117 (« relances ») et `emails-audit-fichiers.md` l. 16 | toutes (Claude ne propose pas de changer la règle) |
| P07-05 | Société | Les preuves d'export et de livraison qui manquent sont rappelées. | loi | CGI, art. 262 ter et 262, I (preuve de l'exonération) | toutes |
| P07-06 | Société | La détaxe : le n° du bordereau se note sur le ticket. | loi | CGI, art. 262, I, 2° (détaxe) | toutes |
| P07-07 | Société | « Ventes dans l'Union » prépare chaque mois la liste à déclarer. | loi | CGI, art. 289 B (état récapitulatif) | toutes |
| P07-08 | Comptable | Le comptable lit « Ventes dans l'Union » quand il voit la TVA de la société. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P08-01 | Société | Restauration : chaque vente est « Sur place » ou « À emporter », chaque ligne garde ses deux taux. | loi | CGI, art. 278-0 bis et 279 (taux de la restauration) | toutes |
| P08-02 | Société | Hébergement : la taxe de séjour au réel, son état et son reversement. | loi | CGCT, L. 2333-29 et suivants (taxe de séjour) | toutes |
| P08-03 | Société | Chantiers : un chantier réunit un client, une adresse et un devis accepté ; ses situations s'y rattachent. | règle | `hebergement-chantiers-location.md` l. 65 (chantier et situations : CGI, art. 289) | toutes |
| P08-04 | Société | Location : les dépôts de garantie restent hors chiffre d'affaires et hors TVA. | loi | CGI, art. 256 et 266 (le dépôt de garantie n'est pas une recette) | toutes |
| P08-05 | Société | Hébergement ou restauration : la réservation non honorée se facture. | loi | CGI, art. 256 (réservation non honorée) | toutes |
| P08-06 | Comptable | Le comptable lit les pièces de ces activités comme toutes les autres, dans le suivi des pièces. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P09-01 | Société | Le propriétaire connecte la plateforme agréée. | loi | CGI, art. 289 bis et 1737, IV bis | toutes |
| P09-02 | Société | La société reçoit ses factures électroniques depuis le 01/09/2026. | loi | CGI, art. 289 bis et 1737, IV bis ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») | toutes |
| P09-03 | Société | Une facture reçue au destinataire incertain attend dans « À attribuer ». | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la réception des factures) | toutes |
| P09-04 | Société | Une facture reçue de marchandises s'importe en brouillon de facture d'achat ; sa validation fait l'entrée en stock et crée les produits inconnus. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la réception des factures) | toutes |
| P09-05 | Société | Une facture reçue de frais s'importe en charge « à valider ». | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la réception des factures) | toutes |
| P09-06 | Société | L'e-reporting des ventes aux particuliers part à chaque clôture du jour. | loi | CGI, art. 290 et 290 A ; art. 1788 D ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») | toutes |
| P09-07 | Société | Une transmission coupée reprend d'elle-même, sans doublon. | loi | CGI, art. 290 et 290 A ; art. 1788 D | toutes |
| P09-08 | Comptable | Le comptable lit les factures électroniques reçues que le client lui partage. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P09-09 | Comptable | Le comptable lit l'e-reporting de la société quand il voit sa TVA. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-01 | Société | Une page « Charges » dans l'espace de la société, la même chez le comptable. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (charges) | toutes |
| P10-02 | Société | Une charge se dépose avec sa pièce, obligatoire pour la valider. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (charges) | toutes |
| P10-03 | Société | Chaque ligne reçoit sa TVA déductible proposée, avec une phrase grise qui dit pourquoi. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (charges) | toutes |
| P10-04 | Société | Le mois de TVA d'une charge est proposé et suivi en direct jusqu'à ce que qui valide le fixe. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (charges) | toutes |
| P10-05 | Société | Un vendeur dépose ses notes de frais dans son établissement. | règle | `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (charges, équipe) | toutes |
| P10-06 | Société | La TVA de chaque période : estimation jusqu'à la déclaration, puis le montant de la CA3. | loi | CGI, art. 287 (déclaration de la TVA) | toutes |
| P10-07 | Société | Sans cabinet lié, la société note la CA3 qu'elle a déposée hors de PILIQI. | règle | `declaration-de-tva.md` l. 52 | toutes |
| P10-08 | Société | La société indique le crédit de TVA d'une déclaration déposée ; PILIQI en part. | règle | `charges-et-tva.md` l. 101 | toutes |
| P10-09 | Société | La banque entre par l'import des relevés, sans service extérieur ; PILIQI propose chaque rapprochement. | changement de règle | à changer : `comptabilite.md` l. 12 (« rapprochement bancaire ») et l. 90 | toutes (Claude ne propose pas de changer la règle) |
| P10-10 | Société | La page « Trésorerie » réunit banque, espèces, factures à encaisser et TVA estimée. | réservable | `comptabilite.md` l. 103 (une vue de ce que PILIQI tient déjà, la TVA restant sur la page « TVA ») | Étendue et Complète |
| P10-11 | Comptable | Le cabinet lié et l'expert-comptable déclaré voient, ajoutent et valident les charges ; le propriétaire ne valide que sans comptable. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-12 | Comptable | Le comptable renvoie une charge au client avec un mot obligatoire. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-13 | Comptable | Le comptable voit la TVA de la société quand il voit tous ses établissements et ses charges. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-14 | Comptable | Le cabinet lié prépare la CA3, la valide, l'envoie au client pour accord ; elle se télétransmet après l'accord. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-15 | Société | Seul le propriétaire donne l'accord sur la CA3, avec la double authentification. | règle | `declaration-de-tva.md` l. 36 | toutes |
| P10-16 | Comptable | L'expert-comptable déclaré qui voit la TVA note la CA3 qu'il dépose hors de PILIQI. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-17 | Comptable | Le crédit de départ saisi par le propriétaire est « à vérifier par votre comptable ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P10-18 | Comptable | Le comptable lit la banque de la société sous le partage « banque en lecture seule ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P11-01 | Société | Le tableau de bord réunit, calculé à chaque affichage, ce qui reste à faire, chaque ligne menant d'un clic aux documents. | règle | `abonnements.md` l. 36 ; `tableau-de-bord.md` l. 16 (l'« À faire » porte les obligations) | toutes |
| P11-02 | Société | Chiffres clés et graphiques, pour le propriétaire et ceux à qui il les coche. | réservable | `tableau-de-bord.md` l. 84 (graphiques et chiffres clés lisent des tables de totaux ; les pages « Ventes » et « Recettes » restent) | Étendue et Complète |
| P11-03 | Société | Les documents d'une période se téléchargent en ZIP ou en CSV. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (téléchargement de tout document) ; `societe-et-etablissements.md` l. 117 (« Ce qu'a tout établissement, sans case ») (téléchargements) | toutes |
| P11-04 | Société | PILIQI tient toute la comptabilité générale, même sans cabinet. | changement de règle | à changer : `comptabilite.md` l. 12 (« PILIQI tient toute la comptabilité générale de chaque société ») et l. 25 | toutes (Claude ne propose pas de changer la règle) |
| P11-05 | Société | Une écriture générée naît validée, dans la transaction du document qui la fait (émission, validation, paiement, clôture du jour…). | règle | `comptabilite.md` l. 25 (écriture dans la transaction du document) | toutes |
| P11-06 | Société | Le propriétaire choisit la tenue de chaque exercice. | règle | `comptabilite.md` l. 14 | toutes |
| P11-07 | Société | Le FEC se produit et se télécharge par le propriétaire ou l'expert-comptable de la société. | loi | LPF, L. 47 A (fichier des écritures comptables) | toutes |
| P11-08 | Société | Clôture de l'exercice et comptes annuels dans PILIQI. | changement de règle | à changer : `comptabilite.md` l. 12 et l. 68 | toutes (Claude ne propose pas de changer la règle) |
| P11-09 | Société | Micro-entrepreneur : PILIQI produit de lui-même son livre des recettes. | loi | CGI, art. 50-0 et 102 ter ; C. com., L. 123-28 (livre des recettes) | toutes |
| P11-10 | Comptable | En « Tenue dans PILIQI », le comptable tient la même comptabilité que le propriétaire, celle de la société. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P11-11 | Comptable | Le comptable ne voit jamais les chiffres clés ni les graphiques du client. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P11-12 | Comptable | Le comptable télécharge les documents par période seulement si le propriétaire le lui coche. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P12-01 | Société | Le livre de police se tient dans PILIQI ; chaque rachat s'inscrit le jour même. | loi | C. pén., art. 321-7 (livre de police) | toutes |
| P12-02 | Société | Le récépissé de la déclaration préalable se saisit avant le premier livre. | loi | C. pén., art. 321-7 (déclaration préalable) | toutes |
| P12-03 | Société | Chaque objet racheté devient un produit d'occasion suivi en stock. | règle | `livre-de-police-et-occasion.md` l. 72 | toutes |
| P12-04 | Société | La TVA sur la marge se calcule objet par objet. | loi | CGI, art. 297 A (TVA sur la marge) | toutes |
| P12-05 | Comptable | Le comptable lit un rachat comme une pièce d'achat, jamais le livre. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P13-01 | Société | Le propriétaire désigne lui-même un cabinet vérifié. | réservable | `cabinets.md` l. 79 ; le lien porte les obligations comptables et fiscales du client | toutes |
| P13-02 | Société | Le propriétaire déclare son expert-comptable qui n'est pas encore sur PILIQI. | réservable | `cabinets.md` l. 96 ; même raison | toutes |
| P13-03 | Société | Un seul cabinet à la fois, lié ou déclaré. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P13-04 | Société | Le propriétaire coche et décoche à son gré chacune des huit cases. | réservable | `cabinets.md` l. 84 ; même raison | toutes |
| P13-05 | Société | Le propriétaire choisit les établissements que voit son comptable. | réservable | `cabinets.md` l. 86 ; même raison | toutes |
| P13-06 | Société | Le propriétaire met fin au lien quand il veut ; l'accès s'arrête aussitôt. | règle | `cabinets.md` l. 91 (le lien prend fin quand le propriétaire le veut) | toutes |
| P13-07 | Comptable | Le cabinet est vérifié au tableau de l'Ordre avant tout lien. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P13-08 | Comptable | Le cabinet invite un client par son SIREN et choisit ses établissements. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P13-09 | Comptable | Le cabinet a son espace, distinct de ceux de ses clients. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P13-10 | Comptable | Les rôles d'un dossier : signataire, chef de mission, collaborateur, assistant, consultation. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P13-11 | Comptable | Le jour où le cabinet déclaré est vérifié dans PILIQI, la déclaration devient d'elle-même son lien. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-01 | Comptable | « Ventes et achats » : trois vues, « Journaux », « Mois par mois », « Suivi des pièces ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-02 | Comptable | L'expert-comptable déclaré lit les mêmes pièces sur la même page, dans l'espace de la société. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-03 | Comptable | Le comptable lit les chiffres du client par mois et par année. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-04 | Comptable | Le comptable exporte chaque journal en CSV, chaque export inscrit au journal d'audit du client. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-05 | Société | Le propriétaire règle aussi les partages : banque en lecture seule, justificatifs, factures reçues, paie, juridique. | réservable | `cabinets.md` l. 39 ; même raison | toutes |
| P14-06 | Société | Le propriétaire lit dans son journal d'audit chaque export de son comptable. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (consultation de tout journal) | toutes |
| P14-07 | Comptable | L'expert-comptable déclaré arrive sur sa page « Bonjour » et son « À faire ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P14-08 | Comptable | Une case fermée laisse le journal visible, grisé, sans ses pièces. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P15-01 | Comptable | Le comptable marque une pièce « Traitée » ou pose une question au client sur elle. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P15-02 | Société | Dans l'établissement, qui voit la pièce lit la question sur sa fiche et y répond, par un texte ou des pièces jointes. | réservable | `echanges-cabinet-client.md` l. 24 ; le comptable en a besoin pour ses obligations | toutes |
| P15-03 | Société | L'« À faire » de l'établissement dit les questions du comptable sur les pièces. | réservable | `echanges-cabinet-client.md` l. 24 ; même raison | toutes |
| P15-04 | Comptable | Le comptable demande un document, pour une pièce, une opération ou une période, avec une date attendue. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P15-05 | Société | Chaque échange prévient par la cloche et par un e-mail sans texte ni pièce ; la relance se fait à la main. | réservable | `echanges-cabinet-client.md` l. 18 ; même raison | toutes |
| P15-06 | Société | La société répond sur « Mon cabinet » ou « Mon expert-comptable ». | réservable | `echanges-cabinet-client.md` l. 22 ; même raison | toutes |
| P15-07 | Comptable | L'expert-comptable déclaré a les mêmes échanges que le cabinet lié, depuis la page « Échanges ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P15-08 | Société | La société retire un dépôt tant que le comptable n'en a rien fait. | réservable | `echanges-cabinet-client.md` l. 26 ; même raison | toutes |
| P15-09 | Société | À la fin du lien, la société reçoit une copie figée de ses échanges. | règle | `echanges-cabinet-client.md` l. 27 (copie figée à la fin du lien) | toutes |
| P16-01 | Comptable | En « Tenue par mon cabinet », chaque document ouvert donne une proposition d'écriture, que le cabinet valide. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P16-02 | Comptable | En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société, sans copie de travail. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P16-03 | Comptable | Le cabinet tient aussi la comptabilité de ses dossiers non liés. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P16-04 | Société | Le client lié lit la production de son cabinet en lecture seule, sur les mêmes écrans. | réservable | `cabinets.md` l. 40 ; la société lit sa propre comptabilité | toutes |
| P16-05 | Comptable | Le cabinet rapproche la banque et lettre les comptes. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P16-06 | Comptable | L'expert-comptable déclaré qui tient la comptabilité ouvre la page « Pièces », la même que celle du dossier d'un cabinet. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-01 | Comptable | Chaque dossier a ses échéances fiscales et juridiques, datées par le calendrier fiscal. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-02 | Société | La société lit ses échéances dans « Impôts et taxes ». | réservable | `production-comptable-du-cabinet.md` l. 32 ; les échéances sont des obligations | toutes |
| P17-03 | Comptable | Le cabinet remet ses livrables, copiés dans la société. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-04 | Comptable | PILIQI ne dépose ni la liasse ni les comptes : le dépôt fait ailleurs se note. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-05 | Comptable | « Honoraires à facturer » propose les honoraires de chaque lettre de mission signée. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-06 | Comptable | L'expert-comptable déclaré ouvre « Impôts et taxes » et, quand il tient la comptabilité, « Contrôles ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P17-07 | Société | Le propriétaire signe la lettre de mission depuis sa société. | loi | lettre de mission de l'expert-comptable (`equipe-du-cabinet.md`, art. 151 cité) | toutes |
| P18-01 | Société | La société garde sous « Paie » ses pièces de paie, mois par mois. | loi | C. trav., L. 3243-4 (double du bulletin) | toutes |
| P18-02 | Comptable | Le comptable dépose les pièces de paie et note les DSN, sous le partage « paie ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P18-03 | Comptable | PILIQI ne calcule aucun bulletin : la paie se fait dans le logiciel du comptable. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P18-04 | Comptable | Les variables du mois se demandent et se reçoivent par un échange « Paie ». | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P18-05 | Comptable | Les décisions des associés signées se déposent en PDF ; PILIQI ne tient pas les registres légaux. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P18-06 | Comptable | L'estimation de l'impôt sur les sociétés est un travail du comptable, remise au client. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P19-01 | Société | Un ajustement du stock passe par une fiche de comptage ou de casse numérotée, avec son motif. | règle | `achats-et-stock.md` l. 72 (ajustement par fiche numérotée) | toutes |
| P19-02 | Société | Un transfert entre établissements de la société se fait par deux documents. | règle | `achats-et-stock.md` l. 89 : sans transfert, le stock ne passe pas d'un établissement à l'autre (une société ne se vend pas à elle-même) | toutes |
| P19-03 | Société | Un inventaire d'ouverture s'importe d'un fichier, en brouillon. | réservable | `achats-et-stock.md` l. 41 ; l'arrivée d'une société | toutes |
| P19-04 | Société | Les étiquettes de prix s'impriment depuis le navigateur. | réservable | `catalogue.md` l. 81 ; l'affichage du prix est une obligation (C. consom., L. 112-1) : l'outil qui l'aide reste partout | toutes |
| P19-05 | Société | La cession d'un établissement montre ce qui sort, stock compris. | règle | `societe-et-etablissements.md` (cession) | toutes |
| P19-06 | Comptable | Le comptable lit les fiches de comptage, de casse et de transfert validées. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit | toutes |
| P20-01 | Société | Une pièce compte jusqu'à dix fichiers, photo d'iPhone comprise. | règle | `charges-et-tva.md` l. 30 | toutes |
| P20-02 | Société | Toute pièce reçue est contrôlée avant d'être enregistrée. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P20-03 | Société | Les comptes bancaires des fournisseurs « À confirmer » se vérifient dans l'« À faire ». | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P20-04 | Comptable | Le comptable lit les fichiers reçus et les documents joints, jamais le compte bancaire du fournisseur. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P21-01 | Société | Le propriétaire accepte le contrat de sous-traitance avec les conditions générales. | loi | RGPD, art. 28 (contrat de sous-traitance) | toutes |
| P21-02 | Société | Une demande d'une personne (accès, effacement…) se note et se suit dans « Données personnelles ». | loi | RGPD, art. 12 à 22 ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») | toutes |
| P21-03 | Société | Au départ, l'export complet est livré, puis une attestation. | loi | RGPD, art. 20 ; `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») ; `abonnements.md` l. 76 | toutes |
| P21-04 | Société | Documents, registres et journaux se gardent dix ans, sans purge. | loi | C. com., L. 123-22 ; LPF, L. 102 B ; CGI, art. 289, I, 4 ; `caisse-et-clotures.md` l. 110 | toutes |
| P21-05 | Comptable | Le comptable de la paie prépare l'export des pièces de paie d'un salarié. | loi | RGPD, art. 15 et 20 ; C. trav., L. 3243-4 | toutes |
| P21-06 | Comptable | Les échanges se gardent dix ans, sans purge, même après la fin du lien. | règle | côté comptable : ce que lit ou fait le comptable pour les obligations du client ; aucune formule du client ne le réduit ; conservation dix ans | toutes |
| P22-01 | Société | Si l'éditeur accepte l'API : un jeton agit au nom du compte qui le crée, dans une seule portée. | réservable | `api-et-webhooks.md` l. 21 | Complète (si l'éditeur accepte l'API) |
| P22-02 | Comptable | Ni le cabinet lié ni l'expert-comptable déclaré n'ont de jeton sur la société cliente. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P23-01 | Société | Si l'éditeur accepte le prestataire : le client paie une facture par un lien. | réservable | `integrations-et-paiement-en-ligne.md` l. 29 ; un lien déjà envoyé reste payable après un passage à une formule plus petite | Complète (si l'éditeur accepte le prestataire) |
| P23-02 | Comptable | Le comptable ne branche ni ne voit aucun compte de paiement ; il lit le paiement en ligne comme tout paiement. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P24-01 | Société | L'abonnement compte les établissements, jour par jour. | règle | l'abonnement lui-même | toutes |
| P24-02 | Société | Rien n'est facturé avant la validation, et il n'y a pas de période d'essai. | règle | l'abonnement lui-même | toutes |
| P24-03 | Société | La société résilie à tout moment, en ligne, sans frais ni préavis. | règle | `abonnements.md` l. 71 | toutes |
| P24-04 | Société | La facture de PILIQI arrive par la plateforme agréée, dans « À attribuer ». | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (la réception des factures) | toutes |
| P24-05 | Comptable | Le cabinet paie ses établissements ; chaque client paie les siens. | règle | `abonnements.md` l. 29 | toutes |
| P25-01 | Société | Chaque acte de l'éditeur sur la société s'inscrit à son journal d'audit. | règle | `abonnements.md` l. 67 (« Ni un impayé, ni une suspension, ni une limite de formule ne bloque jamais ») (consultation de tout journal) | toutes |
| P25-02 | Société | Le propriétaire qui a perdu son accès le retrouve par un courrier au siège. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P25-03 | Comptable | Le comptable voit l'état « Suspendue » de la société, jamais le motif. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |
| P26-01 | Société | Une erreur métier s'affiche en alerte claire, en français, qui dit pourquoi. | règle | `ecrans.md` l. 24 et rappel du projet | toutes |
| P26-02 | Société | Une notification arrivée pendant le travail se montre en carte. | règle | `ecrans.md` l. 47 | toutes |
| P26-03 | Société | Sur un téléphone, les listes s'affichent en cartes. | règle | `ecrans.md` l. 36 (accessibilité) | toutes |
| P26-04 | Comptable | Le propriétaire du cabinet passe de l'espace du cabinet à l'administration de sa société par le menu du compte. | règle | règle du socle (sécurité, isolation, comptes) : n'est pas une fonction à vendre | toutes |

### Fonctions proposées par l'étude des logiciels

Produit par `outils/classer_propositions.py` depuis `comparaison/logiciels/propositions.json`. Ces onze fonctions ne sont pas dans l'inventaire ; chacune passe les mêmes contrôles que les 185 (une loi, une règle, `abonnements.md` l. 67, `societe-et-etablissements.md` l. 117), plus un : une descente de formule ne doit rien perdre ni laisser en plan. Chaque place ne vaut que si l'éditeur retient l'option a de la proposition.

Fonctions proposées : 11. Dans l'Étendue et la Complète seulement, si l'éditeur les retient : QL3 (Trésorerie des semaines à venir), QL4 (Commande au fournisseur, proposée depuis le stock bas, en partie), QL8 (Fidélité par une remise). Toutes les autres sont dans chaque formule.

| N° | Fonction | Classe | Formules | Condition | Pourquoi |
|---|---|---|---|---|---|
| QL1 | Factures récurrentes | réservable | toutes | si l'éditeur retient QL1 : a | Chaque facture préparée compte dans la limite : le prix suit déjà l'usage. Réservée, elle laisserait après une descente des brouillons déjà préparés, qui devraient rester émissibles, car une facture due ne se retient pas (CGI, art. 289, I, 3). |
| QL2 | Variantes d'un produit (taille, couleur) | réservable | toutes | si l'éditeur retient QL2 : a | Le catalogue ne dépend pas de la formule : une descente changerait la recherche à la caisse des produits déjà regroupés et la saisie en grille des factures d'achat, dont la réception ne se gêne jamais (`abonnements.md` l. 67). Sellsy la réserve à ses formules supérieures : option d de QA10. |
| QL3 | Trésorerie des semaines à venir | réservable | Étendue et Complète | si l'éditeur retient QL3 : a | Onglet de la page « Trésorerie » (P10-10), qu'il suit. Après une descente, il se cache avec la page, et sa table de totaux continue. |
| QL4 | Commande au fournisseur, proposée depuis le stock bas | réservable en partie | le bon de commande : toutes ; « Proposer depuis le stock bas » : Étendue et Complète | si l'éditeur retient QL4 : a | Une commande déjà faite reste lisible et se reprend dans une facture d'achat après une descente (`abonnements.md` l. 67 : réception des factures, consultation de tout document). Seules les quantités proposées, lues dans les totaux de ventes, se réservent ; Square réserve de même ses commandes automatiques à sa formule supérieure. |
| QL5 | Logo sur les documents | règle | toutes | si l'éditeur retient QL5 : a | Aucune règle ne fige le PDF d'une facture à son émission ; seul le PDF envoyé se garde (`emails-audit-fichiers.md` l. 23). Un logo réservé changerait donc, après une descente, une facture émise, qui ne change plus jamais (`documents-de-vente.md` l. 16). |
| QL6 | Indemnités kilométriques dans les notes de frais | réservable | toutes | si l'éditeur retient QL6 : a | Le calcul suit le cumul des kilomètres de l'année : une descente en cours d'année le couperait et fausserait les trajets suivants, alors qu'un montant enregistré ne se recalcule pas. |
| QL7 | Bon de livraison imprimé pour le client | réservable | toutes | si l'éditeur retient QL7 : a | Une simple impression d'un document existant, sans donnée gardée : la réserver fâcherait sans rien rapporter. |
| QL8 | Fidélité par une remise | réservable | Étendue et Complète | si l'éditeur retient QL8 : a | Ni `abonnements.md` l. 67 ni `societe-et-etablissements.md` l. 117 ne la protègent. Une descente ne perd rien : aucun point, aucun champ sur la fiche, les remises faites restent sur leurs documents ; la caisse cesse seulement de la proposer. Elle donne aux boutiques qui vendent au ticket une raison de monter ; Lightspeed Restaurant ajoute la fidélité d'une formule à l'autre. |
| QL9 | Centre d'aide public | pour tous | pour tous, même sans compte | si l'éditeur retient QL9 : a | Pages publiques, sans donnée de société : l'aide est pour tous (demande de Claude, 14/12/2026). |
| QL10 | Joindre l'éditeur | pour tous | toutes | si l'éditeur retient QL10 : a | Joindre l'éditeur est pour tous, comme l'aide (demande de Claude, 14/12/2026) ; l'assistance est à la demande du propriétaire (`administration-de-l-editeur.md` l. 39). |
| QL16 | Savoir quand le client a ouvert son devis | règle | toutes | si l'éditeur retient QL16 : a | Une date sur la fiche du devis, née de la première visite de son lien (`devis.md` l. 39) : elle suit le devis par lien (P07-01), qui reste dans chaque formule. |
