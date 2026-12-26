# Écrans et règles : écarts trouvés en écrivant l'aide du logiciel

Les réponses suivent les règles. Un écart se corrige sur l'écran ; un point sans règle se pose à l'éditeur ou se lit dans la loi au début du lot.

## G3, G4

### Écrans contre règles

- Menu du compte dans un établissement : ECR73 et ECR78 excluent « Administration de la société », alors que la fiche societe/tableau-de-bord.md l’y met comme passage à l’espace de la société. Règle suivie.
- Dépôt de garantie, écran C8.1 « Remise en état du bien loué » : une facture avec TVA, alors que HCL103 et PAI85 disent indemnité sans TVA pour un dommage au bien loué. La réponse lobjet-loue-revient-abime-garder ne tranche pas.
- Écran V2-verification-courrier-impossible : « Décision de l’éditeur : elle valide la société, sur pièces », alors qu’INS33 dit que cette procédure ne valide jamais la société ; l’écran V8 suit INS33.
- Écran E12.1 du nouveau dépôt : « Copie de la pièce (facultatif) », alors que LDP34 dit que PILIQI n’en demande ni n’en garde.
- Livre de police d’un établissement : le texte de l’écran cite « Ouvrir un livre », alors que le bouton est « Ouvrir le livre », dans societe/stock-et-occasions.
- Liste E9.6 des factures d’achat : « Ce brouillon ne se validera jamais : sa facture est contestée. », alors que FEL42 ne bloque que tant qu’elle reste contestée.
- Profil : CNX53 dit que le nom se change en donnant le mot de passe actuel, alors que l’écran du profil n’a que le champ « Nom » et « Enregistrer ». Réponse changer-nom laissée telle quelle.
- Écran N26.20 de « La société » : « seul le propriétaire de la société les change », alors que l’écran F3.6 ajoute l’administrateur qu’il y autorise (TEX74 aussi).

### Points sans règle

- corriger-achat : que faire d’une erreur sur une facture reçue automatiquement ou déjà visée par un avoir, les règles ne le disent pas.
- payer-achat : où noter un achat payé en espèces, que « Noter le paiement » exclut, les règles ne le disent pas.
- fournisseur-franchise-tva-saisir : aucun choix « sans TVA » n’est décrit pour un fournisseur en franchise ; une TVA à zéro peut afficher « TVA à vérifier » à chaque achat.
- avoir-fournisseur : « Avoir sans retour » n’est montré que par l’écran, aucune règle ne le décrit.
- devient-montant-lavoir-fournisseur : avoir sur un achat déjà payé, le suivi de la somme due par le fournisseur n’est pas dit.
- annuler-commande : les règles ne disent pas si le fournisseur est prévenu de l’annulation d’une commande envoyée.
- jai-fait-erreur-inventaire-valide : aucune correction n’est décrite pour une erreur de coût dans un inventaire validé.
- quel-taux-tva-travaux-chez : les règles lues ne disent pas quels travaux relèvent de 5,5 % plutôt que de 10 %.
- suis-sous-traitant-facturer-sans : le libellé à choisir pour la sous-traitance dans la nature de l’opération ne se voit sur aucun écran.
- courrier-depart : la réponse ne dit pas le cas rare où aucune adresse n’est lisible et où aucun courrier ne part (INS28).
- adresse-change-depuis-linscription : ni règle ni écran ne disent quoi faire si le siège change avant le premier courrier.

## G5

### Écrans contre règles

- Fermeture d’un établissement : la fenêtre E24.5 demande le code de l’application d’authentification, SOC22 dit mot de passe redemandé. Règle suivie.
- Fermeture d’un établissement : la fenêtre E24.5 dit « Cessation d’activité · L’établissement ferme pour toujours », SOC22 et CAC109 permettent la réouverture après une cessation ; seul un établissement cédé ne se rouvre jamais (SOC26). Règle suivie.
- Comptes : le tableau des boutons de societe/comptes dit « dans la limite des comptes de l’abonnement » pour « Réintégrer » et « Réactiver », AFO37 et AFO38 disent qu’un compte ne se bloque jamais. La réponse n’annonce aucune limite.
- Charges : les écrans appellent les autorisations « Ajouter des charges » et « Déposer mes notes de frais », CEQ57 et CEQ59 les nomment « Charges : ajouter » et « Charges : déposer mes notes de frais ». Noms de l’écran gardés, seuls acceptés par verifier.py.
- Charges : l’écran N10.1 montre « Corriger avec un motif » sur une charge validée par le cabinet, la charge nouvelle étant « À valider », ce qui semble donner le geste à la société, alors que CHT46 le réserve à qui valide. Règle suivie.
- Ventes de la société : l’écran E6.12 a un bouton « Facture à un professionnel », SOC34 et l’écran N10.6 disent qu’aucune facture ne s’émet depuis l’espace de la société. Règle suivie.
- Crédit de TVA de départ : le tableau des boutons parle de la dernière déclaration, PRR37 laisse choisir toute période terminée depuis l’arrivée. Règle suivie.

### Points sans règle

- noter-trajet : aucune règle ni aucun écran ne dit où le propriétaire et l’administrateur, qui n’ont pas « Mes notes de frais », ouvrent « Ajouter un trajet ». La réponse ne donne que le chemin du vendeur.
- importer-fournisseurs : le bouton qui ouvre l’import n’est dessiné sur aucun écran de la page « Fournisseurs » de la société. La réponse ne le nomme pas.
- voir-detail-tva-chaque-etablissement : la page « TVA » n’a pas de détail par établissement. La réponse passe par le filtre de la page « Charges ».
- partager-charge-entre-plusieurs-etablissements : aucune règle ne prévoit de répartir une charge entre établissements. La réponse n’annonce aucune répartition.
- noter-ca3-deposee-impots-gouv : la fenêtre qui note une CA3 (« Enregistrer la note ») n’est dessinée que dans le dossier du comptable (R17.1). Les règles DTV52 et DTV53 donnent ce geste au propriétaire, mais son écran n’a pas pu être comparé.
- relu/G6-ecartes.json n’est pas une copie exacte de brut/G6-ecartes.json : une entrée y est ajoutée, « Enregistrer (à valider par le cabinet) ». Les autres boutons écartés de G5 et de G6 le sont à raison.

## G1 et G2

### Écrans contre règles

- Import de clients : EAF92 dit 5 Mo et 20 000 lignes, l'écran N4.7 dit 1 000 lignes (réponse : la règle).
- Comptage : CAC28 l'ouvre à toute caisse personnelle, mais les écrans « Ma caisse » d'un vendeur (E6.6, F6.8) n'ont pas de bouton « Compter » ; seul « Les caisses » l'a (réponse : la règle).
- Remise de fidélité et barème : l'écran E5.9 en lecture seule dit « Prix de vente : régler », la page de l'équipe « Barème des prix de vente ».
- Rappel d'un devis : EAF28 dit « à partir du troisième jour », l'écran E7.2 montre un jour de plus.
- Remise sur le total : PTV77 dit en % ou en euros, l'écran de la caisse et celui de la facture ne montrent que le %.
- Devis en brouillon : l'écran montre « Envoyer », la règle DVS27 dit « Envoyer par e-mail ».
- « Nouveau produit » (E3.6) crée une fiche avec « Stock actuel 0 », alors que ACS22 réserve la naissance d'un produit suivi en stock à l'achat, à l'inventaire d'ouverture ou au livre de police (réponse : la règle, fiche sans suivi de stock).
- Services : la page de l'équipe a des cases « Créer » et « Modifier » séparées, CAT59 dit que « Services : modifier » permet aussi de créer (réponse : la règle).
- Prix d'un service : « Remises et prix d'un service » sur la page de l'équipe, « Accorder des remises et fixer le prix d'un service » dans la règle et sur la fiche du service (les réponses emploient l'un ou l'autre).
- Stock : « Gérer le stock » sur la page de l'équipe, « Produits : ajuster le stock (comptage, casse) et recevoir les alertes de stock » dans ACS72 et EAF20 (réponses : le nom que lit le client).
- Compte Stripe : l'écran N23.6 le connecte depuis la page de l'établissement, avec des onglets « Notifications » et « Versements » absents de N23.1 ; CEQ99 et N23.1 disent qu'il se connecte dans « Intégrations ».

### Points sans règle

- importer-services-plats-depuis-fichier : aucun écran ne montre par quel bouton s'ouvre « Importer des articles fabriqués » ; le chemin n'est donc décrit que pour les services.
- annuler-facture-refaire : le code de l'application d'authentification se lit sur l'écran, mais aucune règle lue ne range « Annuler et refaire » parmi les gestes qui le demandent ; phrase gardée, doute noté.
- annuler-avoir : les règles ne disent pas comment réparer un avoir émis par erreur.
- jai-pris-article-moi-sortir : aucune règle ne prévoit la sortie d'un article pris pour un usage personnel.
- client-paye-trop : les règles ne disent pas que faire du surplus reçu hors paiement en ligne.
- ne-pas-relancer-client et client-ne-veut-plus-etre : aucun réglage n'arrête les relances automatiques d'un seul client.
- vendre-entreprise-depuis-caisse : le tableau des boutons dit que « Encaisser » émet le ticket « ou la facture », sans qu'aucune règle dise quand la caisse émet une facture.
- attestation-caisse et controle-fiscal : les réponses suivent CAC115 ; LOI64 ne confirme pas que l'attestation individuelle suffit encore après le 31/12/2026, à relire avant la mise en ligne.
- veulent-dire-etats-dune-facture : le sens de chaque état n'est pas défini mot à mot par les règles ; la réponse garde leur sens courant.

## G7, G8

### Écrans contre règles

- IPL24 (la case de la commission se coche avant le bouton « Connecter votre compte Stripe ») contre l'écran N23.8 (case dans la fenêtre ouverte par le bouton) : la réponse suit la règle.
- FEL107 et FEL108 (transmission et rectification de l'e-reporting faites d'elles-mêmes) contre le bouton « Transmettre la rectification » du tableau de la partie et de l'écran N9.6 : réponse periodes-reporting-retard laissée telle quelle.
- FEL100 (« Tout rattraper » transmet les périodes d'e-reporting) contre l'écran C9.3 (transmet aussi des factures).
- CAB78 contre l'écran où le propriétaire a le geste « Envoyer le lien ».
- GUO90 dit que « Guichet unique (OSS) » s'ouvre depuis « Ventes à distance dans l'Union », dont aucun chemin d'accès n'est écrit sans « TVA en temps réel ».
- Écran N10.2 : cite le formulaire n° 3519, absent des règles.
- Bouton « Certifier » d'un écran et « bilan certifié » de MIS37 : mot interdit par les consignes de l'aide.
- PTV134 : la formation professionnelle continue est absente des premiers motifs d'exonération, alors que la question en parle.
- CPT15, CPT16 et CCB24 contre l'écran C11.5 (« l'exercice en cours à l'arrivée ne se tient pas dans PILIQI »).
- EAF63 et EAF65 (registre des achats aussi pour l'hébergement et en franchise en base) contre le menu « Registre des achats » (micro-BIC de vente seulement).
- CCB36 (la facture ou la charge revient à son état d'avant) contre le tableau des boutons de « Banque » (« annule le paiement noté »).
- DPE49 (code et nom de la société pour les deux choix de départ) contre l'écran N21.8 (nom seul, pour « Effacer maintenant » seulement).
- Écran E10.5 « Noter une échéance » sans champ de code contre le tableau des boutons (« avec la double authentification »).
- MIS33 (les associés se tiennent dans les réglages juridiques) contre la fenêtre « Modifier les réglages », sans champ d'associé.
- Contenu du ZIP d'un salarié : l'écran E21.3 y met la DSN, l'écran N21.11 non.

### Points sans règle

- Délais écrits dans des réponses alors que les consignes interdisent d'en promettre : « dans les 24 heures » (plus-avis-violation-donnees, DPE41), « dans les 30 jours » (partir, documents-apres-depart, OUT76), « dans le mois » (droits-donnees, CEQ28). Ils sont écrits dans les règles, et l'aide publique porte déjà ceux de partir, documents-apres-depart et droits-donnees : laissés tels quels, à trancher.
- Guichet unique (4 réponses) : aucune règle ni aucun écran ne dit d'où s'ouvre la page « Ventes à distance dans l'Union » sans la fonction « TVA en temps réel ».
- declarer-lurssaf-trouver-chiffre-daffaires : aucune règle ne dit si le livre des recettes est HT ou TTC, ni comment se fait la déclaration à l'Urssaf.
- enregistrer-dividendes : aucun écran ne montre le bouton qui ouvre « Noter le paiement et la 2777 », ni si « Saisir l'écriture » sert avant ou après le dépôt de la décision.
- enregistrer-dividendes : MIS37 demande pour un acompte un « bilan certifié » ; le mot est interdit par les consignes, la réponse dit seulement « un bilan ».
- deposer-fiches-paie-mois : aucun écran ne montre le bouton qui ouvre le dépôt des pièces de paie.
- Les pages « Bilan d'ouverture » et « Comptes annuels et liasse » ne sont pas dans le menu : aucun chemin écrit pour y aller.
- Noter le paiement d'un impôt : aucune règle ne le décrit.
- Question sur l'accord avec la plateforme qui arrive à sa fin : aucune règle ni aucun écran ne parle d'un accord qui expire.
- Boutons écartés de G7 et de G8 : tous vérifiés à raison et recopiés tels quels.

## Doutes des réponses

- etablissement/caisse, titres-restaurant : LOI76 : les produits payables changent en 2027, puis le dimanche et les plafonds en 2028 ; l’avertissement du dimanche sera alors à revoir.
- etablissement/caisse, erreur-ticket : Certaines pages de la caisse nomment ce bouton « Retour d’un ticket » et d’autres « Retrouver un ticket ».
- etablissement/caisse, vendre-entreprise-depuis-caisse : Les règles ne disent pas si la caisse émet d’elle-même une facture à un client professionnel.
- etablissement/caisse, pourquoi-bouton-encaisser-reste-gris : Aucune règle ne dit quand le bouton devient gris : la réponse donne les refus de la caisse.
- etablissement/caisse, materiel : Aucune règle ne liste les modèles compatibles d’imprimante ou de douchette, ni le tiroir-caisse.
- etablissement/les-caisses, fermer-caisse-compter-especes : L’écran « Ma caisse » d’un vendeur ne montre que « Fermer ma caisse » ; « Compter » se voit sur « Les caisses ». La règle ouvre le comptage à toute caisse personnelle.
- etablissement/les-caisses, ecart-especes : Les règles ne disent pas ce qu’il faut faire après un écart.
- etablissement/clotures-de-caisse, quy-ticket-z : Le détail des rubriques vient de la fiche de clôture affichée à l’écran.
- etablissement/clotures-de-caisse, verifier-quune-cloture-na-pas : L’écran ne montre ce bouton que sur les clôtures du mois et de l’exercice, pas sur le ticket Z.
- etablissement/caisse-securisee, attestation-caisse : LOI64 : il n’est pas confirmé que l’attestation individuelle suffise encore après le 31/12/2026.
- etablissement/caisse-securisee, controle-fiscal : LOI64 : il n’est pas confirmé que l’attestation individuelle de l’éditeur suffise encore après le 31/12/2026 (un certificat d’organisme pourrait être exigé). La liste de ce qu’un contrôle demande n’est pas écrite dans les règles.
- etablissement/reglages-de-la-caisse, regler-remise-fidelite : Le nom exact de l’autorisation diffère entre la page « Prix de vente » et la page de l’équipe.
- etablissement/clients, importer-clients-depuis-fichier : La fenêtre d’import affiche une limite de 1 000 lignes, la règle 20 000.
- etablissement/clients, client-ne-veut-plus-etre : Aucun réglage n’arrête les relances d’un seul client d’après les règles lues.
- etablissement/devis, devis-en-facture : Les règles ne disent pas en toutes lettres que « Transformer en facture » crée un brouillon : c’est déduit des tables écrites (aucune série de numéros).
- etablissement/devis, demander-acompte : Un écran du devis dit que l’acompte ne s’enregistre pas encore dans PILIQI ; les règles disent le contraire.
- etablissement/devis, rappeler-devis-reste-sans-reponse : Un écran donne une date de rappel qui diffère d’un jour de la règle.
- etablissement/factures, annuler-facture-refaire : Le code de l’application d’authentification se lit sur l’écran de « Annuler et refaire » ; aucune règle lue ne nomme ce geste parmi ceux qui le demandent.
- etablissement/factures, veulent-dire-etats-dune-facture : Le sens précis de chaque état affiché n’est pas défini mot à mot par les règles : la réponse reprend leur sens courant.
- etablissement/factures, prouver-quune-vente-bien-partie : Le délai de 150 jours vaut pour l’export ; la réponse ne détaille pas les autres cas de preuve.
- etablissement/avoirs, annuler-avoir : Les règles ne disent pas comment réparer un avoir émis par erreur.
- etablissement/paiements, client-paye-trop : Les règles ne disent pas que faire du surplus reçu hors paiement en ligne.
- etablissement/paiement-en-ligne, cout-lien : Les frais de Stripe ne sont pas chiffrés dans les règles.
- etablissement/relances, ne-pas-relancer-client : Aucune règle ni aucun écran lu ne montre un réglage pour exclure un seul client des relances.
- etablissement/factures-et-devis, aspect-factures : Les règles ne prévoient que le logo ; elles ne disent pas en toutes lettres que couleurs et mise en page ne se changent pas.
- etablissement/e-reporting, ventes-particuliers : La date de départ de l’e-reporting se déduit de FEL100 et des écrans ; les règles ne disent pas s’il commence plus tôt.
- etablissement/produits, produits-automatiques : L’écran propose « Nouveau produit » alors que la règle réserve les produits suivis en stock à d’autres voies ; la réponse suit la règle : cette fiche n’a pas de suivi de stock.
- etablissement/produits, jai-pris-article-moi-sortir : Aucune règle ne prévoit la sortie d’un article pris pour un usage personnel.
- etablissement/services, importer-services-plats-depuis-fichier : Aucun écran ne montre par quel bouton s’ouvre « Importer des articles fabriqués » : le chemin n’est décrit que pour les services.
- etablissement/factures-d-achat, corriger-achat : Que faire d’une erreur sur une facture reçue automatiquement ou déjà visée par un avoir : les règles ne le disent pas.
- etablissement/factures-d-achat, payer-achat : Un achat payé en espèces : « Noter le paiement » l’exclut, les règles ne disent pas où le noter.
- etablissement/factures-d-achat, fournisseur-franchise-tva-saisir : Achat à un fournisseur en franchise : aucun choix « sans TVA » n’est décrit, et mettre la TVA à zéro peut marquer chaque fois « TVA à vérifier ».
- etablissement/avoirs-fournisseur, avoir-fournisseur : « Avoir sans retour » n’est montré que par l’écran ; aucune règle ne le décrit.
- etablissement/avoirs-fournisseur, devient-montant-lavoir-fournisseur : Avoir sur un achat déjà payé : les règles ne disent pas comment se suit la somme que le fournisseur doit.
- etablissement/commandes-aux-fournisseurs, annuler-commande : Les règles ne disent pas si le fournisseur est prévenu de l’annulation d’une commande envoyée.
- etablissement/inventaire-d-ouverture, jai-fait-erreur-inventaire-valide : Une erreur de coût dans un inventaire validé : aucune correction n’est décrite.
- etablissement/livre-de-police, depot-vente : L’écran du dépôt propose « Copie de la pièce (facultatif) », alors que la règle dit que PILIQI n’en demande ni n’en garde.
- etablissement/chantiers, quel-taux-tva-travaux-chez : Quels travaux relèvent de 5,5 % plutôt que de 10 % : les règles lues ne le disent pas.
- etablissement/chantiers, suis-sous-traitant-facturer-sans : Le libellé à choisir pour la sous-traitance dans la nature de l’opération ne se voit sur aucun écran.
- etablissement/contrats-de-location, lobjet-loue-revient-abime-garder : Règles HCL103 et PAI85 : un dommage est une indemnité sans TVA ; l’écran propose « Remise en état du bien loué » avec une facture avec TVA.
- societe/tableau-de-bord, aller-etablissement-revenir-societe : ECR73 et ECR78 : aucun chemin ne ramène d’un établissement à la société ; la fiche societe/tableau-de-bord met pourtant « Administration de la société » au menu du compte d’un établissement.
- societe/verification, courrier-depart : La réponse ne dit pas le cas rare où aucune adresse n’est lisible et où aucun courrier ne part (INS28).
- societe/verification, adresse-change-depuis-linscription : Ni les règles ni les écrans ne disent quoi faire si le siège a changé avant le premier courrier.
- societe/etablissements, fermer-etablissement : Confirmation : SOC22 dit mot de passe redemandé, la fenêtre E24.5 demande le code d’authentification ; la réponse suit la règle.
- societe/etablissements, rouvrir-etablissement-ferme : Réouverture après une cessation d’activité : SOC22 et CAC109 la permettent, la fenêtre de fermeture E24.5 dit « ferme pour toujours » ; la réponse suit la règle.
- societe/comptes, remettre-compte-suspendu-retire : Le tableau des boutons dit « dans la limite des comptes de l’abonnement » pour « Réactiver » et « Réintégrer », alors qu’AFO38 dit qu’un compte ne se bloque jamais : aucune limite n’est annoncée.
- societe/comptes, transmettre-societe : « Renvoyer le lien » : CEQ104 et le tableau des boutons gardent la même heure de fin, l’écran T9 dit 24 heures ; la réponse ne dit que le remplacement du lien.
- societe/fournisseurs, importer-fournisseurs : Le bouton qui ouvre l’import des fournisseurs n’est pas dessiné sur la page de la société.
- societe/charges, noter-trajet : Le chemin vers « Ajouter un trajet » pour le propriétaire et l’administrateur, qui n’ont pas forcément la page « Mes notes de frais », n’est pas dit clairement.
- societe/charges, partager-charge-entre-plusieurs-etablissements : Aucune règle ne prévoit de répartir une charge entre établissements par pourcentage.
- societe/tva, credit-de-tva : La page parle de la dernière déclaration déposée, la règle laisse choisir toute période terminée depuis l’arrivée.
- societe/tva, voir-detail-tva-chaque-etablissement : La page « TVA » ne montre pas de détail par établissement, le chemin donné passe par la page « Charges ».
- societe/declaration-ca3, ne-comprends-pas-montant-poser : Les règles ne disent pas où se lit la réponse du comptable à une question posée sur la CA3.
- societe/credit-de-tva-et-prorata, demander-remboursement-credit-tva : Les règles lues ne disent pas si le formulaire de remboursement joint à la CA3 se remplit dans PILIQI.
- societe/credit-de-tva-et-prorata, noter-reponse-impots-remboursement : Les règles ne disent pas quel compte peut noter la décision des impôts.
- societe/credit-de-tva-et-prorata, quest-prorata-tva-suis-concerne : Les règles ne disent pas clairement quelle fonction ouvre le prorata, « Charges » ou « TVA en temps réel ».
- societe/guichet-unique-oss, passe-dela-10-000-ventes : Aucune règle ni aucun écran ne dit d’où s’ouvre la page « Ventes à distance dans l’Union », surtout sans la fonction « TVA en temps réel ».
- societe/guichet-unique-oss, noter-inscription-guichet-unique : Aucune règle ni aucun écran ne dit d’où s’ouvre la page « Ventes à distance dans l’Union », surtout sans la fonction « TVA en temps réel ».
- societe/guichet-unique-oss, declarer-payer-tva-guichet-unique : Aucune règle ni aucun écran ne dit d’où s’ouvre la page « Ventes à distance dans l’Union », surtout sans la fonction « TVA en temps réel ».
- societe/guichet-unique-oss, plus-sortir-du-guichet-unique : Aucune règle ni aucun écran ne dit d’où s’ouvre la page « Ventes à distance dans l’Union », surtout sans la fonction « TVA en temps réel ».
- societe/parametres-fiscaux, franchise-tva : Le bouton qui confirme les ventes faites ailleurs porte un mot que la consigne interdit : la réponse décrit le geste sans le nommer.
- societe/parametres-fiscaux, suis-exonere-tva-sante-formation : La formation professionnelle continue ne figure pas parmi les premiers motifs d’exonération des règles, alors que la question la cite.
- societe/parametres-fiscaux, changer-fin-exercice : La démarche à suivre pour un changement légal de clôture après la première vente n’est pas décrite au client.
- societe/parametres-fiscaux, quest-globalisation-tva-marge : La globalisation est prévue avec le registre des objets : elle peut manquer tant que ce lot n’est pas codé.
- societe/facture-electronique, activer-electronique : L’ordre entre la déclaration de la taille de l’entreprise et la connexion n’est pas fixé par les règles.
- societe/facture-electronique, code-routage : Les règles ne disent pas qui peut ajouter un code de routage.
- societe/facture-electronique, accord-avec-plateforme-arrive-fin : Ni les règles ni les écrans ne parlent d’un accord qui expire ; la question suppose une fin que la réponse ne peut pas confirmer.
- societe/integrations, connecter-stripe : L’écran place l’acceptation de la commission dans une fenêtre, alors que la règle la montre avant le bouton de connexion.
- societe/cabinet-comptable, comptable-envoye-invitation-laccepter : Le libellé du bouton qui accepte la demande d’un cabinet quand la fonction est déjà prise n’apparaît à aucun écran.
- societe/tenue-de-l-exercice, reprendre-comptabilite-dun-autre-logiciel : Le chemin qui mène à la page « Bilan d’ouverture » (hors menu) n’est écrit ni dans les règles ni sur les écrans.
- societe/tenue-de-l-exercice, changer-tient-lexercice-cours : L’écran C11.5 dit que l’exercice en cours à l’arrivée de la société ne se tient pas dans PILIQI et propose d’autres choix, ce qu’aucune règle ne dit.
- societe/livres-du-micro-entrepreneur, declarer-lurssaf-trouver-chiffre-daffaires : Ni les règles ni les écrans ne parlent de la déclaration à l’Urssaf, et aucun ne dit si les montants du livre des recettes sont HT ou TTC.
- societe/impots-et-taxes, noter-impot-deja-declare-paye : Aucune règle ne dit comment noter le paiement d’un impôt ; seul le dépôt d’une déclaration se note.
- societe/cloture-de-l-exercice, obtenir-bilan-compte-resultat : Le chemin vers la page « Comptes annuels et liasse » (hors menu) n’est écrit ni dans les règles ni sur les écrans.
- societe/associes-et-dividendes, enregistrer-associes : La fenêtre « Modifier les réglages » de l’écran ne montre aucun champ pour le nom ou les titres d’un associé, alors que les règles disent qu’elle les enregistre.
- societe/associes-et-dividendes, enregistrer-dividendes : Aucun écran ne montre le bouton qui ouvre la fenêtre « Noter le paiement et la 2777 », ni ne dit si « Saisir l’écriture », placé dans la fenêtre de la décision, sert avant ou après son dépôt. Pour un acompte, la règle MIS37 pose une condition au bilan joint, dont le mot est interdit par les consignes : la réponse dit seulement qu’il faut un bilan.
- societe/remunerations, deposer-fiches-paie-mois : Le nom du bouton qui ouvre la fenêtre de dépôt depuis « Rémunérations » n’est pas montré sur les écrans.
- etablissement/charges-de-l-etablissement, remplacer-piece-note : Les écrans ne montrent le bouton que sur une note renvoyée ; la règle permet de remplacer avant la validation.
- etablissement/charges-de-l-etablissement, corriger-supprimer-charge-etablissement : Des écrans du panneau d’un établissement montrent « Corriger », que la règle réserve à qui valide.
- etablissement/fournisseurs-etablissement, ajouter-fournisseur-etablissement : L’écran des autorisations montre aussi une case « Créer » pour les fournisseurs, absente des règles.
- etablissement/fournisseurs-etablissement, archiver-fournisseur-etablissement : Un écran de la fiche dans l’établissement montre « Archiver », que les règles interdisent.
- etablissement/donnees-personnelles-etablissement, noter-demande-client : La page « Données personnelles » renvoie au menu « ⋯ » de la fiche, alors que la fiche montre directement « Noter une demande ».
- societe/les-caisses-de-la-societe, ticket-z-manquant : Ni les règles ni les écrans ne disent quoi faire quand « Ticket Z manquant » reste affiché.

## Doutes notés en écrivant

- G4 : Dépôt de garantie d’un bien abîmé : les règles (HCL103, PAI85) en font une indemnité sans TVA, alors que l’écran « Remise en état du bien loué » crée une facture avec TVA ; la réponse reste neutre.
- G4 : Retour d’un établissement à la société : ECR78 dit qu’aucun chemin n’y ramène, alors que le menu du compte propose « Administration de la société » ; la réponse donne les deux voies.
- G4 : Siège déplacé avant le premier courrier : ni les règles ni les écrans ne disent quoi faire ; la réponse passe par le nouveau courrier puis le dépôt de pièces.
- G4 : La réponse « Quand le courrier part-il », reprise telle quelle, ne dit pas le cas rare où aucune adresse n’est lisible et où aucun courrier ne part (INS28).
- G4 : verifier.py ne lit pas les questions « plus- » : les boutons qu’elles seules expliquent sont aussi inscrits dans G4-ecartes.json avec la mention « expliqué par la question ajoutée » ; ne pas les prendre pour des boutons sans réponse.
- G4 : « J’ai perdu le téléphone » et « Le courrier n’arrive pas » décrivent la récupération et l’examen des pièces par l’éditeur, à confirmer au regard de l’interdit sur les gestes de l’éditeur.
- G4 : Les réponses sur les postes reconnus disent qu’un compte sans mot de passe choisi ne s’ouvre que là, sans dire quel est ce premier mot de passe ; à confirmer au regard des secrets.
- G4 : La réponse « Pourquoi ai-je été déconnecté » donne les durées d’inactivité (2 heures, 12 heures sur un poste reconnu) ; à retirer si elles comptent comme protections internes.
- G4 : Coordonnées imprimées : l’écran de l’établissement montre l’e-mail mais aucun champ « Téléphone » lisible ; la réponse parle de « coordonnées de contact ».
- G5 : Fermeture d’un établissement : SOC22 redemande le mot de passe alors que la fenêtre E24.5 demande le code d’authentification ; la réponse dit seulement « Confirmez ».
- G5 : Réouverture après une cessation d’activité : CAC109 la prévoit alors que la fenêtre dit « ferme pour toujours » ; la réponse ne promet que la réouverture après une fermeture temporaire.
- G5 : « Renvoyer le lien » d’une transmission : CEQ104 et le tableau des boutons gardent la même heure de fin, l’écran T9 dit 24 heures ; la réponse parle seulement d’un lien remplacé.
- G5 : « Réactiver » et « Réintégrer » un compte : le tableau des boutons parle d’une limite des comptes de l’abonnement, AFO38 dit qu’un compte ne se bloque jamais ; aucune limite n’est annoncée.
- G5 : verifier.py ne lit pas les questions ajoutées (plus-) : 7 boutons expliqués seulement par elles figurent dans G5-ecartes.json avec cette raison, et ces questions ont été contrôlées à part, pour la forme seulement.
- G3 : L’écran du dépôt-vente propose « Copie de la pièce (facultatif) », alors que LDP34 dit que PILIQI ne demande ni ne garde aucune copie de la pièce d’identité.
- G3 : Seules « Factures d’achat : voir » et « créer » se lisent à l’écran : les réponses parlent du « droit de valider un achat » sans nom d’autorisation.
- G3 : Les règles ne disent pas comment corriger une erreur sur une facture d’achat reçue automatiquement ou déjà visée par un avoir.
- G3 : « Noter le paiement » exclut les espèces et les règles ne disent pas où noter un achat payé en espèces.
- G3 : Aucun choix « sans TVA » n’est décrit pour un fournisseur en franchise : mettre la TVA proposée à zéro peut marquer chaque fois l’achat « TVA à vérifier ».
- G3 : Les règles ne disent pas comment se suit l’argent dû par le fournisseur après un avoir sur un achat déjà payé, et « Avoir sans retour » n’est montré que par l’écran.
- G3 : Aucune correction n’est décrite pour un coût faux dans un inventaire d’ouverture validé.
- G3 : Les règles lues ne disent pas quels travaux relèvent de 5,5 % plutôt que de 10 %.
- G3 : Le libellé à choisir pour la sous-traitance dans la nature de l’opération ne se voit sur aucun écran.
- G3 : Le vérificateur ne lit pas les questions « plus- » : les quatre boutons du livre de police qu’elles expliquent sont aussi inscrits dans G3-ecartes.json.
- G2 : Onze boutons figurent dans brut/G2-ecartes.json seulement parce que verifier.py ne lit pas les réponses ajoutées « plus- », qui les expliquent bien (et ne sont contrôlées que par une variante du vérificateur lancée en mémoire, elle aussi à 0).
- G2 : L’écran propose « Nouveau produit » alors qu’ACS22 réserve la naissance d’un produit suivi en stock à la facture d’achat, à l’inventaire d’ouverture et au livre de police : la réponse dit seulement que la fiche naît sans stock.
- G2 : IPL50 dit que les e-mails du paiement en ligne ne vont jamais aux clients, alors qu’EAF16, EAF26 et l’écran font envoyer le reçu au client : la réponse suit EAF et l’écran.
- G2 : Aucune règle ne dit comment réparer un avoir émis par erreur : la réponse dit seulement qu’il ne se modifie ni ne se supprime à l’écran.
- G2 : Aucune règle ne dit que faire d’une somme reçue en trop hors paiement en ligne : la réponse renvoie à une entente avec le client.
- G2 : Aucun motif de casse ne couvre un article pris pour soi : la réponse renvoie au propriétaire.
- G2 : Aucun réglage lu ne permet d’exclure un seul client des relances.
- G2 : CAT59 dit que « Services : modifier » permet aussi de créer une fiche, alors que l’écran d’équipe montre une autorisation « Services : créer » à part.
- G2 : Les écrans d’e-reporting montrent « Aperçu, non transmis », état absent de FEL107, qui ne donne que « Déposée » puis « Transmise ».
- G2 : Les règles ne chiffrent pas les frais de Stripe ; la réponse sur le coût d’un lien ne donne que la commission de PILIQI, 0,22 € TTC.
- G1 : LOI64 : il n’est pas confirmé que l’attestation individuelle de l’éditeur suffise encore après le 31/12/2026, et les réponses sur l’attestation et le contrôle fiscal en dépendent.
- G1 : LOI76 : les produits payables en titres-restaurant changent en 2027, puis le dimanche et les plafonds en 2028, ce qui obligera à revoir la réponse.
- G1 : L’écran d’import des clients annonce 1 000 lignes au plus alors que la règle en permet 20 000 ; la réponse suit la règle.
- G1 : Un écran de devis dit que l’acompte ne s’enregistre pas encore dans PILIQI, alors que les règles permettent de l’enregistrer ; la réponse suit les règles.
- G1 : Pour le rappel d’un devis, la date donnée à l’écran diffère d’un jour de la règle (à partir du troisième jour après l’envoi).
- G1 : La caisse montre tantôt « Retour d’un ticket », tantôt « Retrouver un ticket » ; les réponses emploient « Retrouver un ticket ».
- G1 : L’autorisation de réglage de la remise de fidélité n’a pas le même nom sur la page « Prix de vente » et sur la page de l’équipe, donc la réponse ne la cite pas entre guillemets.
- G1 : Aucune règle ne dit quand le bouton « Encaisser » devient gris, donc la réponse énumère les refus de la caisse.
- G1 : Aucune règle lue ne permet d’arrêter les relances d’un seul client, hors le traitement de sa demande d’opposition.
- G1 : Les règles ne disent pas si la caisse émet d’elle-même une facture à un client professionnel ; la réponse passe par la transformation du ticket ou par « Factures ».
- G6 : Le bouton qui ouvre l’import des fournisseurs n’est pas dessiné sur la page « Fournisseurs » de la société.
- G6 : La fenêtre « Nouveau fournisseur » de la société ne montre pas son bouton final, et la réponse dit seulement « Enregistrez la fiche ».
- G6 : Le chemin vers « Ajouter un trajet » n’est pas dit clairement pour le propriétaire ou l’administrateur sans la page « Mes notes de frais ».
- G6 : La page « TVA » parle du crédit de la dernière déclaration déposée, alors que la règle laisse choisir toute période terminée depuis l’arrivée.
- G6 : Aucune règle ne permet de répartir une charge entre établissements, et la réponse renvoie à « Toute la société ».
- G6 : La page « TVA » ne montre aucun détail par établissement, et la réponse passe par « La TVA du mois » de la page « Charges » filtrée, à confirmer.
- G6 : L’autorisation s’écrit « Ajouter des charges » à l’écran et « Charges : ajouter » dans les règles, et la réponse reprend le nom de l’écran.
- G6 : verifier.py ne contrôle pas les questions ajoutées « plus- », que j’ai vérifiées à part avec les mêmes critères.
- G7 : Ni les règles ni les écrans ne parlent d’un accord avec la plateforme qui arrive à sa fin : la réponse ne traite que l’accord formel pas encore signé.
- G7 : La réponse sur la franchise décrit la confirmation des ventes faites ailleurs sans nommer le bouton, dont le libellé contient un mot interdit par la consigne.
- G7 : La formation professionnelle continue, citée dans la question sur l’exonération, n’est pas parmi les premiers motifs prévus par les règles.
- G7 : Les règles ne disent pas quel compte peut noter la décision des impôts sur un remboursement de crédit de TVA.
- G7 : Les règles ne disent pas qui peut ajouter un code de routage.
- G7 : Le chemin vers le guichet unique sans la fonction « TVA en temps réel » n’est pas clair, alors que le guichet unique est dans le forfait.
- G7 : Les règles ne disent pas clairement quelle fonction ouvre le prorata, « Charges » ou « TVA en temps réel ».
- G7 : Le bouton qui accepte la demande d’un cabinet quand « Votre comptable » est déjà pris n’a de libellé sur aucun écran.
- G7 : Stripe : l’écran place l’acceptation de la commission dans une fenêtre, alors que la règle la met avant le bouton de connexion.
- G7 : La globalisation de la marge est prévue avec le registre des objets et peut manquer tant que ce lot n’est pas codé.
- G8 : L’écran C11.5 dit que l’exercice en cours à l’arrivée de la société ne se tient pas dans PILIQI et propose d’autres choix de tenue, ce qu’aucune règle ne dit.
- G8 : Ni les règles ni les écrans ne parlent de la déclaration à l’Urssaf, et aucun ne dit si les montants du livre des recettes sont HT ou TTC.
- G8 : La fenêtre « Modifier les réglages » ne montre aucun champ pour le nom ou les titres d’un associé, alors que les règles disent que « Enregistrer les réglages » enregistre les associés.
- G8 : Aucune règle ne dit comment noter le paiement d’un impôt : seul le dépôt d’une déclaration se note.
- G8 : Le chemin vers les pages hors menu « Bilan d’ouverture » et « Comptes annuels et liasse » n’est écrit ni dans les règles ni sur les écrans.
- G8 : Le nom du bouton qui ouvre la fenêtre de dépôt des pièces de paie depuis « Rémunérations » n’est pas montré sur les écrans.
- FEL108 contre N9.6 : l’écran montre « Transmettre la rectification » sur une période déjà rectifiée, le bouton ne sert qu’à une période rejetée.
