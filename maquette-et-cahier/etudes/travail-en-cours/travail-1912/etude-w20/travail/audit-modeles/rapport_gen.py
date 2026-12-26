import json,re
G=json.load(open('groupes.json'))
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/audit-modeles/'
def nm(k): return k.split('__',1)[1].replace('images-module-','')
def pages(g):
    l=G[g]; base=[nm(k) for k in l if not re.match(r'(F26\.22|F14\.11a|F18\.19|F17\.12-R14)',nm(k))]
    cop=len(l)-len(base)
    s=', '.join(base)
    if cop: s+=f' (+ {cop} copie{"s" if cop>1 else ""} corrigée{"s" if cop>1 else ""} F26.22/F14.11a/F18.19/F17.12)'
    return f'{len(l)} : '+s
def cap(n): return f'`modeles/{n}.png`'
# (clé, titre de la vue, comment l'ouvrir, capture, verdict, gravité, perdu[], plus[])
V=[]
def v(*a): V.append(a)
S='suit son modèle'; E='s’en écarte'
v('accueil-c-209','Accueil du cabinet (écran 209 « Cabinet Exemple »)','`{v:"c",t:"dash"}`, compte Claire D.','accueil-c-209',E,'nette',
 ['carte « Ma démonstration » (« Créer ma démonstration »)','carte « Vérification du cabinet » (phrase d’état + SIREN)','tableau « Vos clients » (Client, SIREN, Statut, Fin d’exercice, Établissements, Factures à encaisser, Charges, Lié le, Ouvrir)','salutation « Bonjour Claire D. » et bouton « Déconnexion »','la carte « Vos étapes » n’est plus qu’une ligne repliée (« les huit sont faites », Afficher/Masquer)'],
 ['quatre tuiles de chiffres (À faire, Pièces à traiter, Opérations à affecter, Échéances des 20 jours)','carte « Votre société »','carte « À faire » (puces Tout / Urgent / En attente / Pour information et une puce par dossier, avec leur nombre)','« Mes signatures », « Échéances à venir », « Activité récente »','pastille « Cabinet actif », bouton « Nouveau dossier », états cabinet non actif / suspendu / sans dossier / membre sans rôle'])
v('accueil-portefeuille-110','Portefeuille (écran 110 « Bonjour Claire »)','`{v:"home"}`, compte Claire D.','accueil-portefeuille-110',S,'',
 ['salutation « Bonjour Claire D. » (devient « Accueil »)','boutons « Nouveau client » et « Rechercher »','liste « Vos priorités » (7 lignes + « Voir les 30 actions ») : remplacée par la carte « À faire » complète'],
 ['même contenu que la ligne précédente (les écrans 209 et 110 sont fondus en une page : tuiles, échéances à venir et activité récente de 110 sont gardées)'])
v('collaborateurs-210','Collaborateurs (écran 210)','`{v:"c",t:"collab"}`, Claire D.','collaborateurs-210',S,'',
 ['colonnes « Clients confiés » et « À surveiller » (remplacées par Qualité, Rôles, Double authentification)','sélecteur « par page » (devient une phrase « par page : 10 »)'],
 ['deux onglets avec nombre « Membres 7 » / « Équipes des dossiers 9 »','puces « Tous 7 / Actifs 6 / Retirés 1 »','carte « Responsable du dispositif anti-blanchiment »','avis « quinze fois »'])
v('equipe-droits-219','Équipe et droits (écran 219)','`{v:"team"}`, Claire D.','equipe-droits-219',E,'nette',
 ['carte « Droits par personne » : la matrice (Production comptable, Télétransmission, Signature des missions, Paie et DSN, Juridique, Inviter un client) à cases « Modifier / Autorisé »','note « En clair » sous la matrice','colonnes séparées « Comptable au quotidien », « Gestionnaire de paie », « Juriste » et « Accès au dossier » (fondues en une colonne « Autres rôles »)'],
 ['onglets Membres / Équipes des dossiers','bandeau rouge « Un dossier est sans signataire »','bouton « Équipe du dossier » par ligne, état du dossier (Lié, Invitation envoyée, Lien terminé)'])
v('verification-211','Vérification du cabinet (écran 211)','`{v:"c",t:"verif"}`, Claire D.','verification-211',S,'',
 ['la phrase d’état seule « Votre cabinet est validé depuis… » (devient un parcours)'],
 ['parcours en 4 pastilles (« 3 sur 4 »), badges Fait / À faire','bandeau « Seul le propriétaire du cabinet mène la vérification »','cartes « Code d’activité » et « Inscription à l’Ordre » côte à côte, avec version NAF, numéro et conseil régional'])
v('identite-212','Identité du cabinet (écran 212)','`{v:"c",t:"id"}`, Claire D.','identite-212',S,'',
 ['champs sur deux colonnes (ils passent sur une seule colonne, pleine largeur)'],
 ['cartes « Inscription à l’Ordre », « Code d’activité », « Établissements » sous « Siège social »'])
v('clients-213','Clients (écran 213) et son bloc « Invitations et demandes »','`{v:"c",t:"clients"}`, Claire D.','clients-213',S,'',
 ['barre de progression de la colonne « Novembre » (devient « 94 pièces… 60 % traitées » en texte)','pastille carrée colorée du code dossier (devient un point + le code)','chevron de fin de ligne (devient le bouton « Ouvrir »)','bouton « Inviter par SIREN » (retiré par F13.12)'],
 ['nombres dans les puces (Tous 9, Liés 6…) et puces « Invitations envoyées », « Liens terminés »','sélecteur « Établissement de facturation », colonne « État et mon rôle »','« Invitations et demandes » avec états Envoyée, Non activée, Refusée, Close, Expirée','pagination « 50 par page »'])
v('telecharger-214','Télécharger les documents (écran 214)','`{v:"c",t:"dl"}`, Claire D.','telecharger-214',E,'nette',
 ['carte « Documents trouvés : 1482 » : tableau avec cases, Tout sélectionner / Tout désélectionner, pagination, total de la sélection','carte « Format et téléchargement » (PDF ZIP ou récapitulatif CSV, bouton « Télécharger »)','bloc « Vos téléchargements des sept derniers jours » sur la même page (il est dessiné à part : R14.4-telechargement-pret-et-expire)','groupes « Origine des factures d’achat et des avoirs fournisseurs » et « Charges validées / toutes »','le choix du client dans une carte à part en tête'],
 ['puces de période (Ce mois, Mois dernier, Trimestre en cours, Exercice en cours, Exercice précédent)','bloc « État du stock à une date » (date, origine Toutes / Rachat / Dépôt-vente)','bouton « Préparer le téléchargement »','liste de clients limitée au rôle (page à part)'])
v('journal-audit-215','Journal d’audit (écran 215)','`{v:"c",t:"audit"}`, Claire D.','journal-audit-215',S,'',
 ['colonne « Auteur » (devient « Qui »)'],
 ['période obligatoire, filtres Membre et Dossier, bouton « Télécharger la période (CSV) »','puces de catégorie et d’origine','lignes « Avant / Après » dépliées'])
v('a-traiter-216','À traiter (écran 216)','`{v:"queue"}`, Claire D.','a-traiter-216',E,'nette',
 ['l’écran à part (retiré, ses lignes passent dans l’« À faire » de l’accueil)','les trois blocs titrés « Urgent 4 », « Cette semaine 15 », « À planifier 11 », chacun avec sa liste de lignes « code · titre · société · Ouvrir »'],
 ['une seule liste de 44 lignes avec puces Tout / Urgent / En attente / Pour information (les puces par dossier avec leur nombre du modèle sont gardées)','lignes à icône et boutons propres au type (Accepter/Refuser, Composer l’équipe, Noter la date, Ouvrir les échanges)'])
v('echeancier-217','Échéancier (écran 217)','`{v:"ech"}`, Paul R.','echeancier-217',S,'',
 ['la liste de tous les mois à la suite (la page lit 20 jours, avec « Vingt jours précédents / suivants »)','puces Social / Juridique / Local / Ventes (le rôle de Paul R. ne lit que le fiscal ; les autres rôles ont leur page)'],
 ['carte « Mes échéances » et quatre tuiles (CA3 à préparer, En attente d’accord, Rejetées, Échéances passées)','filtres « Dossier » et « Rôle »','groupe « Échéances passées » ; états À faire / En attente d’accord / Passée sans dépôt'])
v('messagerie-218','Messagerie (écran 218)','`{v:"msgs"}`, Claire D.','messagerie-218',S,'',
 ['liste par dossier (une conversation par dossier) : devient une liste de fils par sujet'],
 ['puces Tous / Non lus / Mes dossiers, filtre « Dossier », recherche','boutons « Nouveau fil », « Clore le fil », « Joindre des fichiers », pièces jointes visibles','marque « Paie »'])
v('journal-dossiers-221','Journal des dossiers (écran 221)','`{v:"audit"}`, Claire D.','journal-dossiers-221',E,'partielle',
 ['la liste « Dernières actions » en phrases (avatar + phrase + pastille du dossier, lisible d’un coup d’œil)'],
 ['un tableau à cinq colonnes (Quand, Qui, Dossier, Nature, Action) avec filtres Du / au, Dossier, Membre, Nature','pagination « Page suivante », « trois mois au plus par lecture »'])
v('juridique-229','Juridique (portefeuille, écran 229)','`{v:"jur"}`, Marc L.','juridique-229',S,'',
 ['la carte « Dernières actions » (vide dans le modèle) ; colonne « Société » (devient « Dossier »)'],
 ['colonne « Votre rôle »','carte « À faire du juridique » (5 lignes) et phrase de pied'])
v('dos-synthese','Dossier · Synthèse','`{v:"dos",d:"0427",t:"syn"}`, Paul R.','dos-synthese',E,'nette',
 ['six tuiles de chiffres (Chiffre d’affaires 2027, Résultat provisoire, Trésorerie, Clients à encaisser, Fournisseurs à payer, TVA de novembre) — la bande cite F13.21 « ni chiffres clés ni graphiques d’un client pour le cabinet »','graphique « Chiffre d’affaires par mois » (12 barres, « Voir le tableau »)'],
 ['carte « Tenue de l’exercice » (12 mois en puces Figé / Ouvert), bandeau « Tenue par mon cabinet », ligne « Votre rôle dans ce dossier »','fil d’Ariane « Dossiers › Dossier 0427 », onglet « Ventes et achats »','bannières d’état (lien terminé, sans signataire, société suspendue, lien insuffisant, client non lié)','blocs gardés : Avancement de novembre, Prochaines échéances, Équipe, Contrôles en continu, Mission 2027, Activité'])
v('dos-fiche','Dossier · Fiche','`{v:"dos",d:"0427",t:"fiche"}`, Paul R.','dos-fiche',E,'moyenne',
 ['grille à deux colonnes (Identité | Fiscalité, Mission et équipe | Social + Lien avec le client, Dossier permanent | Prochaines obligations) : tout passe en une colonne de cartes pleine largeur','titre « Fiche du dossier » avec sa phrase d’introduction ; badge « 6/6 » du dossier permanent'],
 ['« Lien avec le client » détaillé : huit cases cochées par la société, cinq partages, « Mettre fin au lien »','cartes « Comptabilité » et « Banques »','« Équipe proposée » et « Fin de la relation avec le client » (pages d’état)'])
v('dos-pieces','Dossier · Pièces','`{v:"dos",d:"0427",t:"pieces"}`, Paul R.','dos-pieces',S,'',
 ['l’aperçu du document (facture dessinée) : devient une fiche « Pièce sélectionnée » en champs','la proposition d’écriture modifiable (liste de comptes, montant HT, TVA) : devient un tableau d’écriture en lecture','phrase « 15 factures de novembre déjà comptabilisées automatiquement »'],
 ['sélecteur de mois, recherche, bandeau « 12 propositions prêtes » + « Valider les 12 propositions prêtes »','boutons « Rejeter », « Poser une question », « Rapprocher aussi l’opération bancaire »'])
v('dos-charges','Dossier · Charges (même écran que « Charges » de la société)','`{v:"dos",d:"0427",t:"charges"}` ; société : `{v:"fin",t:"charges"}` (compte S. Haddad)','dos-charges',E,'nette',
 ['les trois sélecteurs « Période », « Vue », « Établissement » (devenus des pastilles)','boutons « Types de charge » et « Ajouter un type » (« Supprimer un type » n’existe que dans la société)','la ligne de mois cliquable (Janv. … Déc.) sous « Charges de novembre 2027 »','la colonne « Établissement » des dossiers à plusieurs établissements (le modèle du dossier 0641 la montre ; les pages R14.2 des dossiers 0641 et 0702 n’en ont pas ; le dossier 0427 du modèle n’en a pas non plus)','boutons d’icônes en ligne (document, modifier, renvoyer, supprimer, « Valider » vert) : remplacés par des boutons à texte empilés (Pièce, Corriger / Modifier, Renvoyer, Supprimer, Valider)','dans « La TVA du mois » : le sélecteur « Mois » et le tableau « TVA du mois après le report du crédit » (lignes Réelle / Estimation, 6 colonnes), réduits à une phrase','le titre « La TVA du mois » (devient « …telle que la société la compte »)'],
 ['en-tête du dossier + onglets, « Votre rôle dans ce dossier »','tuiles avec icônes, pastilles « À valider 2 » et « Renvoyées au client 0 »','fenêtre « Renvoyer » avec mot obligatoire (page à part)'])
v('dos-banque','Dossier · Banque','`{v:"dos",d:"0427",t:"banque"}`, Paul R.','dos-banque',S,'',
 ['puce « Rapprochées 24 » (renommée « Affectées 24 »)'],
 ['sélecteur de compte, bouton « Règles de ce dossier »','cartes « Compte d’attente 4711 » et « États arrêtés », bouton « Arrêter l’état au 30/11 »','états : banque non partagée, versement du prestataire à affecter'])
v('dos-ecritures','Dossier · Écritures','`{v:"dos",d:"0427",t:"ecr"}`, Paul R.','dos-ecritures',S,'',
 ['boutons « Filtrer » et « Nouvelle écriture »','pastille du code de journal sur chaque ligne'],
 ['ruban des 12 mois (Figé / Ouvert), « Figer novembre », filtre « État »','lignes d’écriture dépliées avec états Brouillard / Validée / Déséquilibrée','carte « Remise du FEC à la société »'])
v('dos-comptes','Dossier · Comptes','`{v:"dos",d:"0427",t:"comptes"}`, Paul R.','dos-comptes',S,'',
 ['la balance complète de toutes les classes (la page s’ouvre sur les comptes 60 et 70 : 9 sur 57)','numéros de compte en liens, ligne « Total » en bas du tableau (déplacée dans une carte « Totaux »)'],
 ['sous-onglets « Lettrage » et « Éditions »','filtres d’exercice, de période, de comptes et recherche','bandeau « Compte d’attente 4711 non soldé », colonnes Ouverture et Mouvements'])
v('dos-tva','Dossier · TVA (même écran que « TVA » de la société, seuls les gestes changent)','`{v:"dos",d:"0427",t:"tva"}` ; société : `{v:"fin",t:"tva"}` (compte S. Haddad)','dos-tva',E,'nette',
 ['le gros montant « Montant à payer » à droite du titre et la phrase sous le titre','carte « Déclaration CA3 · calculée en direct depuis la comptabilité » (retitrée « TVA de la période, calculée par PILIQI… », lignes A1, 08, 16, 19, 20, 22, 23, 28, 32 gardées ; libellés explicatifs raccourcis)','tuiles « Selon la comptabilité » / « Avec les pièces en attente » (devenues « TVA de la période » / « Estimation avec les charges à valider »)','frise des six étapes (devenue six cartes encadrées)','« Comment ce montant est calculé » (replié) et « Règles appliquées » (liste de puces → un seul paragraphe)','dans l’écran TVA de la société : carte « Votre crédit de TVA » avec tableau Déclaration / Solde / État / Gestes et bouton « Modifier » (le dossier du modèle a « Le crédit de TVA de la société » et « Indiquer le crédit de TVA », que la page garde)'],
 ['en-tête du dossier, bandeau « Tenue par mon cabinet », « Votre rôle dans ce dossier »','boutons « Valider et envoyer au client », « Recalculer », « Relancer le client », « Noter le dépôt »','colonne « État » et sous-lignes dans « Déclarations de TVA 2027 »','états : rejetée, rectificative, lien terminé, société suspendue, TVA sur la marge, ventes dans l’Union'])
v('dos-controles','Dossier · Contrôles','`{v:"dos",d:"0427",t:"ctrl"}`, Paul R.','dos-controles',S,'',
 ['note « En clair » (relance des contrôles)'],
 ['sélecteur d’exercice, ligne « Contrôles calculés le… », bouton « Relancer les contrôles »','pastilles d’état par ligne, regroupement « Immobilisations, personnel et écritures »','carte « Clôture de l’exercice » avec « Ouvrir la clôture »'])
v('dos-declaration-2035','Dossier · Déclaration 2035 (dossier non lié 0388)','`{v:"dos",d:"0388",t:"bnc"}`, Paul R.','dos-declaration-2035',S,'',
 ['le texte d’accueil avec ses trois coches (relevés d’un coup, partage arrêtable, déclaration au fil de l’eau)'],
 ['cartes « Déclaration 2035 des revenus 2027 » (état, échéance, « Préparer la 2035 ») et « Rubriques de la 2035 »','bandeau « Client non lié », bouton « Inviter… » gardé'])
v('dos-mission','Dossier · Mission','`{v:"dos",d:"0427",t:"mission"}`, Paul R.','dos-mission',E,'partielle',
 ['grille à deux colonnes (Lettre de mission | Temps passé ; Lettre de mission 2028 | Honoraires facturés) : tout passe en une colonne','barre de progression « 118,5 h sur 142 h » (devient « 83 % »)'],
 ['sélecteur d’exercice, « Mandat de télétransmission », temps par mission / par mois / par membre','tableau des honoraires complet (11 lignes, états « Restant dû » / « Payée ») au lieu de 4','alerte temps au-delà du budget, bouton « Télécharger le PDF »'])
v('dos-echanges','Dossier · Échanges','`{v:"dos",d:"0427",t:"echanges"}`, Claire D.','dos-echanges',S,'',
 ['le formulaire « Nouvelle demande au client » en bas (Objet, Message, Réponse attendue avant le) : devient le bouton « Nouvelle demande » + fenêtre','le fil unique « Messages avec J. Morel » : devient « Fils » par sujet + « Fil ouvert »'],
 ['quatre tuiles (En attente du client, En retard, Réponse reçue, Non lus)','« Questions sur les pièces », « Dépôts du client », « Déjà traité », boutons Relancer / Annuler / Redemander / Clore, marque « Paie »'])
v('dos-conseil','Dossier · Conseil et IS','`{v:"dos",d:"0427",t:"conseil"}`, Paul R.','dos-conseil',E,'partielle',
 ['grille à deux colonnes (Estimation | « Pistes pour 2028 » avec trois coches et note « En clair ») : « Pistes pour 2028 » devient « Notes de conseil », carte pleine largeur placée plus bas','bouton « Publier dans l’espace du client » (devient « Remettre au client », avec « Enregistrer l’estimation »)'],
 ['les trois conditions du taux réduit à cocher','carte « Historique des estimations » (En cours / Remplacée), « Modifier les notes »'])
v('dos-paie','Dossier · Paie et DSN','`{v:"dos",d:"0427",t:"paie"}`, Claire D.','dos-paie',E,'partielle',
 ['grille à deux colonnes (DSN de novembre | Décembre 2027)','frise à trois étapes (Bulletins publiés / DSN contrôlée, prête / Déposée) : devient une ligne « État »','bouton « Déposer la DSN » (devient « Noter le dépôt de la DSN »)','tableau « Bulletins de novembre » (devient « Pièces de paie » avec « Ouvrir » par salarié)'],
 ['carte « À faire » en tête','carte « DSN des mois passés » (« Ouvrir le compte rendu »), « Décembre 2027 : variables » avec « Demander les variables »','états : DSN déposée / rejetée / à déposer, établissements employeurs, aucune paie'])
v('dos-juridique','Dossier · Juridique','`{v:"dos",d:"0427",t:"juridique"}`, Marc L.','dos-juridique',E,'partielle',
 ['grille à deux colonnes (Vie sociale | « Fiche juridique » : forme, dirigeant, associés, SIREN, siège, clôture, résultat provisoire) : devient une colonne ; la fiche devient « Associés et réglages juridiques » (formulaire à cocher)'],
 ['quatre boutons (Programmer l’approbation, Déposer une décision signée, Noter une distribution, Noter une formalité), « Ouvrir la décision », « Ouvrir le récépissé »','distribution des dividendes, états Fait / À programmer'])
v('soc-charges','Société · Charges (la référence du dossier)','`{v:"fin",t:"charges"}`, S. Haddad','soc-charges',S,'',
 ['(rien : ces pages sont des écrans de la société corrigés, pas des écrans du cabinet)'],
 ['marques « Correction proposée » en pointillés, « Types de charge » montrés au comptable'])
v('soc-tva','Société · TVA (la référence du dossier)','`{v:"fin",t:"tva"}`, S. Haddad','soc-tva',S,'',
 ['(rien : mêmes blocs, même ordre)'],
 ['bandeau « Crédit de TVA saisi… à vérifier » avec Confirmer / Corriger, carte « Noter une CA3 », TVA du 4e trimestre, fenêtres d’accord sur la CA3'])
v('menu-cabinet','Menu latéral du cabinet','barre latérale de `{v:"c",t:"dash"}`, Claire D. (et Paul R.)','menu-cabinet-claire',E,'nette',
 ['les deux blocs du modèle (« Tableau de bord, Collaborateurs, Vérification, Identité, Clients, Télécharger, Journal d’audit » puis « Proposé · cahier des charges : Portefeuille, À traiter, Échéancier, Messagerie »)','« À traiter » (retiré)','les noms : Tableau de bord → Accueil, Clients → Dossiers, Collaborateurs et droits → Membres et équipes, Identité → Identité du cabinet'],
 ['entrée « Juridique », « Abonnement », « Données personnelles », « Assistance de PILIQI », « API et webhooks »','groupes « Dossiers » et « Cabinet », pied « Règles fiscales 2027.4 »'])
v('menu-du-compte','Menu du compte (nom + rôle, liste de boutons)','clic sur le nom en haut à droite','menu-du-compte',S,'',
 ['« Changer de personne (démonstration) » (outil de la démonstration)'],
 ['« Votre profil », « Administration de la société », « Mes établissements », « Aide et contact », « Écrire à l’éditeur », « Informations légales »'])
v('fenetre-nouveau-client','Fenêtre « Nouveau client »','bouton « Nouveau client » de Clients','fenetre-nouveau-client',E,'nette',
 ['grande fenêtre en deux étapes : annuaire de démonstration (SIREN ou nom + suggestions), dénomination, forme, SIRET, activité, siège, date de création, dirigeant','étape « Le type de dossier » (type, chiffre d’affaires, salariés, TVA, paie)','panneau « Ce que Piliqi paramètre seul » (régime, exercice, plan comptable, journaux, déclaration, honoraires, échéancier généré)'],
 ['petite fenêtre « Nouveau dossier » : SIREN, dénomination, « Établissement du cabinet où le dossier se facture »'])
v('fenetre-inviter-par-siren','Fenêtre « Inviter un client »','bouton « Inviter par SIREN » de Clients','fenetre-inviter-par-siren',S,'',
 ['(depuis la fiche du dossier, plus depuis la liste)'],
 ['établissements à ouvrir au lien (répertoire Sirene), activités à cocher par établissement, bandeau « le client n’est pas encore inscrit »'])
v('fenetre-creer-collaborateur','Fenêtre « Créer un collaborateur »','bouton « Créer un collaborateur » de Collaborateurs','fenetre-creer-collaborateur',S,'',
 ['(rien)'],
 ['mot de passe en présence du propriétaire et sa répétition, code de double authentification, identifiant expliqué'])
json.dump([x[:6] for x in V],open(W+'verdicts.json','w'),ensure_ascii=False)
out=[]
A=out.append
A('# Relevé : les écrans modernisés de l’espace du cabinet suivent-ils leur modèle ?\n')
A('Relevé en lecture seule, fait le 21/12/2026. Rien n’a été changé dans les pages ni les règles. Les captures des modèles sont dans `modeles/` (dossier de ce rapport) ; les scripts sont à côté du rapport.\n')
A('**Comment j’ai lu** : chaque page modernisée a été ouverte dans le navigateur (1280 de large) ; chaque vue du modèle a été ouverte dans `piliqi-demo.html` avec le compte qui la voit ; j’ai comparé côte à côte la page principale de chaque groupe (cartes, onglets et leurs nombres, puces, tuiles de chiffres, blocs, liste ou tableau, boutons), puis, pour les autres pages du groupe, les titres de blocs et les boutons (comparaison par script) pour trouver celles dont la disposition change. Pour « Charges » et « TVA » du dossier, le modèle est, comme demandé, l’écran de la société (compte S. Haddad) : le dossier du modèle (compte Paul R.) est le même écran.\n')
A('Gravité : « nette » = un bloc entier du modèle disparaît ; « moyenne » ou « partielle » = la mise en page change (colonnes, tableau au lieu de liste, frise) mais les blocs restent.\n')
A('## 1. Tableau : une ligne par vue du modèle\n')
A('| # | Vue du modèle (comment l’ouvrir) | Capture | Pages modernisées qui la redessinent | Verdict |')
A('|---|---|---|---|---|')
for i,x in enumerate(V,1):
    k,t,o,c,ve,gv,pe,pl=x
    pg=pages(k) if k in G else ('1 fenêtre : R13.3-nouveau-dossier' if k=='fenetre-nouveau-client' else '1 fenêtre : R13.3-inviter-sur-piliqi' if k=='fenetre-inviter-par-siren' else '1 fenêtre : R13.4-nouveau-membre')
    A(f'| {i} | {t} — {o} | {cap(c)} | {pg} | **{ve}**{" ("+gv+")" if gv else ""} |')
A('')
A('## 2. Pour chaque vue qui s’écarte : ce que le modèle a et que la page n’a plus / ce que la page a de plus\n')
for i,x in enumerate(V,1):
    k,t,o,c,ve,gv,pe,pl=x
    if ve!=E: continue
    A(f'### {i}. {t} — s’en écarte ({gv})')
    A('**Le modèle a, la page n’a plus :**'); [A(f'- {a}') for a in pe]
    A('**La page a de plus :**'); [A(f'- {a}') for a in pl]
    A('')
A('## 3. Pour mémoire : les vues qui suivent leur modèle (écarts de détail)\n')
for i,x in enumerate(V,1):
    k,t,o,c,ve,gv,pe,pl=x
    if ve!=S: continue
    A(f'- **{i}. {t}** — perd : '+' ; '.join(pe)+' — gagne : '+' ; '.join(pl)+'.')
A('')
open(W+'rapport-part1.md','w').write('\n'.join(out))
print(len(V))
