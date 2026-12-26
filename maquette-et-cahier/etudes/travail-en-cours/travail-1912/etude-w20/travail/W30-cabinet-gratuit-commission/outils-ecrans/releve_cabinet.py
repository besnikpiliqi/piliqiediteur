import json,re,collections
BASE="/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/"
OUT=BASE+"W30-cabinet-gratuit-commission/"
exec(open(OUT+"outils-ecrans/commun.py").read())

# Versions : F26.22 puis F18.2 remplacent les autres copies du même écran ; 1d/2d remplace 1d/2c.
def rang(f):
    n=f.split("/")[-1]
    return 3 if "F26.22-" in n else 2 if "F18.2-" in n else 1
groupes=collections.defaultdict(list)
for f in cur: groupes[base(f)].append(f)
remplace=set()
for b,l in groupes.items():
    m=max(rang(f) for f in l)
    if m>1: remplace|={f for f in l if rang(f)<m}
for f in list(cur):
    if "images-module-2c-" in f and f.replace("images-module-2c-","images-module-2d-") in cur: remplace.add(f)
for f in remplace: cur.pop(f,None)

def trouve(nom):
    l=[f for f in cur if base(f)==base("x/"+nom+".html")]
    if not l: raise SystemExit("introuvable : "+nom)
    return sorted(l)

rows={}   # chemin -> (groupe, montre, changement)
def add(noms,g,montre,chg):
    for n in noms.split():
        for f in trouve(n):
            rows.setdefault(f,(g,montre,chg))

# ---------------- (b) naissance du dossier, invitation ----------------
add("R13.3-nouveau-dossier","b","Fenêtre « Nouveau dossier » en deux étapes (société, puis mission et établissement d'honoraires)","RETIRER : plus aucun dossier créé à la main ; la fenêtre et le bouton cèdent la place à « Inviter un client » ; l'établissement d'honoraires se choisit après l'acceptation")
add("R13.3-inviter-sur-piliqi R24.1-inviter-sur-piliqi-qui-paie","b","Fenêtre d'invitation ouverte depuis le dossier 0719, avec établissements et activités lus au répertoire Sirene","RÉÉCRIRE : fenêtre « Inviter un client » ouverte depuis la liste, sans dossier (SIREN et adresse e-mail, option a de Q8) ; « qui paie » reste le client ; bloc « Établissements à ouvrir au lien » : point ouvert 1")
add("R13.3-inviter-limite-du-jour","b","Fenêtre d'invitation, plafond d'invitations du jour atteint, depuis le dossier 0719","RÉÉCRIRE : même refus dans la fenêtre « Inviter un client » sans dossier")
add("N13.3-retrait-invitation-envoyee-cabinet-confirmation N24.1-retrait-invitation-envoyee-cabinet-confirmation N26.22-retrait-invitation-ou-demande-rattachement-envoy","b","Confirmation du retrait d'une invitation envoyée, sur la liste des dossiers","RÉÉCRIRE : le retrait part de la liste des invitations et demandes ; aucun « dossier non lié » ne reste ; le texte « le dossier reste dans vos dossiers, non lié » disparaît")
add("N13.3-retrait-invitation-envoyee-cabinet-confirmation-apres N24.1-retrait-invitation-envoyee-cabinet-confirmation-apres N26.22-retrait-invitation-ou-demande-rattachement-envoy-apres","b","Liste des dossiers après le retrait (ligne devenue « non lié »)","RÉÉCRIRE : l'invitation retirée sort de la liste des invitations ; compteurs « Non liés » ôtés ; aucune ligne de dossier")
add("N24.14-dossiers-invitation-en-attente R24.1-dossiers-invitations-envoyees-qui-paie","b","Liste des dossiers avec l'invitation envoyée à Boulangerie des Quais en ligne de dossier","RÉÉCRIRE : l'invitation en attente se lit dans la liste des invitations (sans dossier ni numéro) ; la liste des dossiers ne porte que les clients liés ou au lien terminé ; texte sur la formule du client à reprendre avec le passage à la carte")
add("N13.1-dossier-dr-k-apres-acceptation-sa-demande-lien","b","Dossier 0388 du Dr A. K. juste après l'acceptation de sa demande de lien","RÉÉCRIRE : le dossier NAÎT à l'acceptation (numéro, équipe à composer, aucun travail antérieur)")
add("N13.1-dossier-dr-k-apres-refus-sa-demande-lien","b","Dossier 0388 après refus de la demande : « le dossier reste non lié »","RETIRER : un refus ne laisse aucun dossier")
add("N16.1-demande-lien-dr-k-refusee","b","Demande de lien refusée, sur la fiche d'un dossier non lié","RETIRER (même raison) ; le refus se lit dans la liste des invitations et demandes et dans le journal")
add("N16.10-refus-demande-lien-dr-k N16.10-refus-demande-lien-dr-k-apres","b","Refus d'une demande de lien depuis le dossier 0388, avant et après","RÉÉCRIRE : refus depuis la liste des demandes, sans dossier")
add("F9.4-dossier-du-cabinet-date-de-l-obligation R9.4-identification-du-client-vigilance R9.4-identification-du-client-vigilance-apres R9.4-bilan-d-ouverture-du-dossier R9.4-bilan-d-ouverture-du-dossier-apres","b","Mise en place (0/6) du dossier 0719 en « Invitation envoyée » : fiche, vigilance, bilan d'ouverture ; étape « Inviter le client »","RÉÉCRIRE : la mise en place commence à l'acceptation ; étape « Espace PILIQI du client · Inviter le client » ôtée (compteur refait) ; la vigilance faite hors de PILIQI avant l'invitation se dépose ensuite")
add("N17.6-lettre-de-mission-deposer-hors-de-piliqi R17.4-mission-signee-hors-de-piliqi","b","Lettre de mission signée hors de PILIQI, déposée en PDF sur un dossier non lié","RETIRER : la lettre de mission se signe dans PILIQI, tous les clients y étant (critique B1, Q8)")
add("R13.3-dossier-equipe-proposee R13.3-dossier-equipe-validee","b","Dossier 0388 lié, équipe proposée puis validée","GARDER : c'est la naissance du dossier après l'acceptation ; seul le moment de la création change dans les règles")
add("N13.5-invitation-du-cabinet","b","Page de l'invité : établissements « choisis par Cabinet Exemple » et « coordonnées saisies par Cabinet Exemple »","RÉÉCRIRE : ni coordonnées ni dossier du cabinet avant le lien (SIREN et e-mail seulement) ; établissements choisis par le cabinet : point ouvert 1")
add("N13.5-invitation-du-cabinet-votre-abonnement-commence N13.5-invitation-du-cabinet-votre-abonnement-commence-sans-la-complete","b","Page de l'invité : son abonnement commence (le client paie le sien)","GARDER pour le lot cabinet (aucun « 3 mois offerts » ; textes de formules à refaire avec le passage à la carte)")
add("N13.5-invitation-du-cabinet-adresse-deja-utilisee N13.5-invitation-du-cabinet-cabinet-suspendu N13.5-invitation-du-cabinet-lien-plus-valable N13.5-invitation-cabinet-refusee-client-confirmation","b","Page de l'invité : adresse déjà utilisée, cabinet suspendu, lien expiré, refus","GARDER")
add("N24.14-a-faire-cabinet-attend-votre-lien N24.14-mon-cabinet-sarl-boulangerie-quais-avec-lien-ne N24.14-faire-apres-refus-sans-entree-avec-invitation-ca N24.14-refuser-l-invitation-fenetre N24.14-changer-votre-formule-prendre-la-complete","b","Côté société : invitation d'un cabinet en attente, refus, formule à prendre","GARDER (société) ; textes de formules à refaire avec le passage à la carte")
add("VS2-verification-invitation-cabinet","b","Société validée par l'invitation d'un cabinet","GARDER")

# vérification du cabinet : phrases « dossiers non liés »
for f,r in sorted(cur.items()):
    n=f.split("/")[-1]
    if re.search(r"(^|-)VC[0-9]",n) and re.search(r"non liés?",T(r)):
        rows.setdefault(f,("b","Vérification du cabinet : ce qui est permis avant la validation ou pendant une suspension (« vos dossiers non liés »)","RÉÉCRIRE la phrase : avant la vérification, le cabinet prépare son équipe, ses méthodes et ses modèles ; il n'invite, ne lie ni ne travaille aucun client ; aucun dossier"))

# ---------------- (a) dossiers, liste, accueil, à faire, échéances, équipes ----------------
add("R13.3-dossiers-proprietaire","a","Liste des dossiers (propriétaire) : filtres, « Nouveau dossier », 9 dossiers dont 0388 et 0719","RÉÉCRIRE : « Nouveau dossier » remplacé par « Inviter un client » ; filtres « Non liés » et « Invitations envoyées » ôtés ; 0388 et 0719 vers la liste des invitations et demandes ; 9 dossiers deviennent 7 (6 liés, 1 lien terminé)")
add("R13.3-dossiers-vide","a","Liste vide : « Créez le dossier d'un client… puis invitez-le »","RÉÉCRIRE : état vide qui mène à « Inviter un client » (un dossier naît quand le client accepte)")
add("R13.3-dossiers-membre N13.2-page-dossiers-vue-pr-paul-r N13.6-portefeuille-proprietaire N16.1-portefeuille-cabinet-entree-menu","a","Liste ou portefeuille des dossiers avec filtres « Non liés » et lignes non liées","RÉÉCRIRE : filtres « Non liés » et « Invitations envoyées » et lignes 0388/0719 ôtés, compteurs refaits")
add("R13.4-equipes-des-dossiers N13.2-equipe-du-dossier N13.2-equipe-du-dossier-deja-un-signataire N13.2-equipe-du-dossier-qualite-perdue","a","Équipes des dossiers ou d'un dossier, avec les dossiers 0388 et 0719 non liés","RÉÉCRIRE : lignes 0388/0719 ôtées (une équipe ne se compose qu'après l'acceptation)")
add("N13.1-fiche-d-un-membre N13.3-retirer-un-membre N13.1-fiche-membre-qualite-radiee","a","Fiche ou retrait d'un membre, avec son rôle sur le dossier 0388 non lié","RÉÉCRIRE : ligne « 0388 Dr A. K. » ôtée tant que le client n'est pas lié (ou Dr A. K. lié : point ouvert 6)")
add("R16.7-journal-des-dossiers-proprietaire R16.7-journal-des-dossiers-membre","a","Journal des dossiers : « a ouvert le dossier 2027 et préparé l'invitation » (0388)","RÉÉCRIRE : ligne ôtée ou remplacée par l'invitation, sans dossier")
add("R17.1-mon-temps-proprietaire-du-cabinet R17.1-mon-temps-proprietaire-du-cabinet-apres","a","Mon temps : une heure « Identification du client » sur Boulangerie des Quais, non liée","RÉÉCRIRE : ligne ôtée (aucun temps avant l'acceptation), total refait")
add("R13.6-journal-d-audit R25.1-journal-du-cabinet-actes-de-l-editeur","a","Journal d'audit du cabinet : « Invitation d'un client envoyée », « invitation refusée »","GARDER : la trace d'une invitation existe sans dossier")
add("E3.13-echeancier-sans-jour-de-depot F3.15-echeancier-vers-le R17.5-echeancier-dates-2028-a-confirmer R17.5-echeancier-chef-de-mission","a","Échéancier avec les échéances du dossier 0388 non lié (CFE, déclaration 2035)","RÉÉCRIRE : échéances du 0388 ôtées (aucun dossier), compteurs refaits ; ou Dr A. K. lié (point ouvert 6)")
add("R13.1-accueil-proprietaire R13.1-accueil-proprietaire-etapes-depliees R13.2-accueil-chef-de-mission","a","Accueil du cabinet : « Vos clients » avec filtres, étapes et « À faire »","RÉÉCRIRE : « Nouveau dossier » remplacé par « Inviter un client » ; filtres et lignes non liées ôtés ; « Inviter le Dr A. K. » ôtée de « À faire » ; la demande reçue ouvre la liste des demandes")
add("R13.1-accueil-sans-dossier","a","Accueil sans dossier : « Invitez un client depuis son dossier, ou créez d'abord un dossier »","RÉÉCRIRE : « Invitez votre premier client déjà sur PILIQI ou qui s'y inscrit »")
add("R13.1-accueil-cabinet-non-actif","a","Accueil d'un cabinet en attente : « vos membres travaillent vos dossiers non liés », « 9 dossiers non liés »","RÉÉCRIRE : un cabinet non validé n'a ni dossier ni client ; seuls membres, méthodes et modèles")
add("R13.1-accueil-cabinet-suspendu","a","Accueil d'un cabinet suspendu : « vos dossiers non liés restent à vous »","RÉÉCRIRE : phrase ôtée")
add("R15.2-a-faire-du-cabinet","a","« À faire » du cabinet : « 0388 Inviter le Dr A. K. à relier son espace PILIQI (relevés manquants) », échéances 0388 et 0719","RÉÉCRIRE : ligne d'invitation et échéances 0388/0719 ôtées ; la demande reçue et l'expiration d'invitation ouvrent la liste des invitations")
add("R15.2-a-faire-filtre-par-dossier","a","« À faire » filtré : la liste des dossiers propose Dr A. K. (2) et Boulangerie des Quais (1)","RÉÉCRIRE : deux dossiers ôtés du filtre, total refait")
add("R15.2-a-traiter-retire","a","Page de correction : où vont les lignes de l'ancien « À traiter », dont « Inviter le Dr A. K. »","RÉÉCRIRE : ligne devenue sans objet")
add("E3.13-a-traiter-changement-de-reglage-fiscal F3.15-a-traiter-echeance-vers-le R3.5-menu-du-cabinet-version-des-regles","a","« À faire » (ou menu) avec « Inviter le Dr A. K. » et les échéances des dossiers non liés","RÉÉCRIRE : lignes 0388/0719 ôtées du filtre et de la liste, totaux refaits")
add("N13.1-fenetre-noter-date-fin-relation-avec-client-dont N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres N26.22-noter-date-fin-relation-avec-client N26.22-noter-date-fin-relation-avec-client-apres","a","Fenêtre « date de fin de la relation » sur l'accueil (Dr A. K. et Boulangerie au fond)","RÉÉCRIRE le fond (accueil) ; la fenêtre reste")
add("N18.2-revue-annuelle-vigilance-dossier N18.2-revue-annuelle-vigilance-dossier-apres N26.22-revue-annuelle-vigilance-dossier N26.22-revue-annuelle-vigilance-dossier-apres N26.1-revue-annuelle-vigilance-dossier-cabinet","a","Revue annuelle de vigilance, avec l'accueil au fond (dossiers non liés)","RÉÉCRIRE le fond ; la fenêtre reste (bandeau « moyen de paiement » ôté là où il paraît)")
add("R16.2-fiche-chef-de-mission R16.2-fiche-collaboratrice F26.2-fiche-chef-de-mission-atelier-morel F26.2-fiche-collaboratrice-troc-multimedia","a","Fiche d'un dossier : « ceux d'un dossier non lié se saisissent »","RÉÉCRIRE la phrase (plus de dossier non lié) ; le reste de la fiche reste")
add("Q16.2-tuiles-et-graphique-de-la-synthese","a","Question ouverte sur la synthèse : « pour un dossier non lié »","RÉÉCRIRE : la mention « dossier non lié » s'ôte")
add("R16.1-synthese-client-non-lie","a","Synthèse d'un dossier non lié","RETIRER")
add("F16.10-echanges-dossier-non-relie R15.1-echanges-dossier-non-relie","a","Onglet Échanges d'un dossier non lié","RETIRER")
add("N17.3-livrables-client-non-lie","a","Livrables d'un dossier non lié","RETIRER")
add("R17.1-tva-dossier-non-lie N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de","a","TVA d'un dossier non lié (0719), CA3 déposée hors de PILIQI puis notée","RETIRER")
add("R17.1-tva-noter-le-depot","a","Noter le dépôt d'une CA3 sur le 0719 « Invitation envoyée », « Client non lié »","RÉÉCRIRE sur un dossier lié (le geste reste pour un cabinet qui dépose hors de PILIQI) ou RETIRER s'il est déjà dessiné sur un dossier lié")
add("R18.1-conseil-et-is-dossier-non-lie","a","Onglet « Conseil et IS » d'un dossier non lié","RETIRER")
add("R16.4-recettes-et-depenses R17.2-controles-dossier-bnc R17.3-declaration-2035-a-preparer R17.3-declaration-2035-preparee R17.3-declaration-2035-noter-le-depot R17.3-declaration-2035-deposee-et-notee","a","Dossier BNC 0388 non lié : recettes et dépenses, contrôles, déclaration 2035","RÉÉCRIRE : dossier d'un client BNC lié (Dr A. K. après acceptation, ou un autre), en-tête « Client non lié » ôté (point ouvert 6)")

def auto_t(r): return T(r)
# menus et pages d'accueil recopiées : propagation
for f,r in sorted(cur.items()):
    t=T(r)
    if f in rows or r.get("sp")!="cab": continue
    n=f.split("/")[-1]
    if re.search(r"N26\.2-(menu-compte|cloche|palette)",n) and "non lié" in t:
        rows[f]=("a","Menu du compte, cloche ou palette d'un membre, fiche de dossier au fond (« dossier non lié »)","RÉÉCRIRE le fond (phrase de la fiche) ; le menu reste")
    elif "Dr A. K.2" in t or re.search(r"Inviter le Dr A\. K|Non liés ?\d",t):
        banner=" ; bandeau « Ajoutez un moyen de paiement à votre abonnement » et ligne « À faire » ôtés (cabinet gratuit)" if "Ajoutez un moyen de paiement à votre abonnement" in t else ""
        rows[f]=("a","Menu, bandeau ou carte du cabinet posés sur l'accueil (dossiers non liés au fond)","RÉÉCRIRE le fond : accueil sans dossier non lié ni « Nouveau dossier »"+banner)
add("N26.2-palette-ctrl-k-ouverte-vue-claire-proprietaire-c","a","Palette Ctrl K de la propriétaire, avec l'entrée « Nouveau dossier »","RÉÉCRIRE : « Nouveau dossier » ôtée, « Inviter un client » à la place")
add("REF-11-menu-proprietaire-espace-du-cabinet","a","Référence des menus : « Nouveau dossier »","RÉÉCRIRE : « Inviter un client » à la place de « Nouveau dossier »")

# ---------------- (c) honoraires ----------------
add("N17.5-honoraires-a-facturer-liste N17.5-honoraires-emettre-une-facture N17.5-honoraires-lecture-sans-droit-de-vendre N17.5-honoraires-mettre-de-cote","c","Honoraires à facturer : 6 lignes dont « 0388 Dr A. K. 220,00 € » (client non lié)","RÉÉCRIRE : ligne 0388 ôtée (on ne facture qu'un client lié), « 6 » devient 5, « Émettre les 5 factures prêtes » devient 4 ; qui émet : ligne commune avec W29")
add("N17.5-honoraires-facturer-apres-emission-cinq-factures","c","Honoraires : cinq factures émises, dont FAC-CAB-2027-000297 à Dr A. K.","RÉÉCRIRE : quatre factures, numéros refaits sans trou")
add("N26.1-panneau-etablissement-cabinet-ou-il-facture-ses","c","Établissement du cabinet où il facture : « Nouveau devis »","RÉÉCRIRE : un devis ne vise qu'un client lié, ou le bouton s'ôte (point ouvert 5) ; « Nouvelle facture » (W29) n'accepte qu'un client lié")
add("REF-13-menu-proprietaire-panneau-du-cabinet","c","Menu de référence de l'établissement du cabinet (Clients, Devis, Factures ; « a coché Je vends moi-même ici »)","RÉÉCRIRE : « Clients » n'ajoute qu'un client depuis un dossier lié ; la mention de la case « moi-même ici » disparaît (W29)")
add("E4.3-fiche-client-reprendre-l-identite","c","Fiche d'un client du cabinet : « Reprendre l'identité du dossier »","GARDER le bouton (client né d'un dossier lié) ; incohérence de la maquette à corriger : écran posé sur un établissement de société avec un responsable")
add("E17.2-mission-et-honoraires-mandat-temps-passe-et-ordre","c","Mission et honoraires d'un dossier lié","GARDER")

# ---------------- (d) fin du lien ----------------
add("R13.3-dossier-lien-termine","d","Dossier 0731 au lien terminé, en lecture (composer l'équipe, noter la date de fin)","GARDER : modèle du dossier en lecture seule (Q9)")
add("R16.1-synthese-lien-termine N17.1-cloture-lien-termine R15.1-echanges-lien-termine N13.4-comptabilite-lien-termine E16.1-comptabilite-fin-du-lien N13.3-page-0731-cafe-rivoli-vue-ib-ines-b N16.1-dossier-cafe-rivoli-vu-ib-ines-b N15.5-fiche-lien-termine","d","Écrans du dossier 0731 au lien terminé (synthèse, clôture, échanges, comptabilité)","GARDER : déjà en lecture seule")
add("R18.1-onglets-role-sans-acces-juridique-0731-ines-b R18.1-onglets-role-sans-acces-juridique-0731-paul-r R18.1-onglets-role-sans-acces-paie-0731-ines-b R18.1-onglets-role-sans-acces-paie-0731-paul-r","d","Onglets refusés selon le rôle, sur le dossier 0731 au lien terminé","GARDER")
add("R17.1-tva-lien-termine R18.1-onglets-lien-termine R18.1-onglets-lien-termine-paie-0731-claire-d","d","Onglets du dossier 0731 au lien terminé, avec l'en-tête « Client non lié »","RÉÉCRIRE l'en-tête : « Lien terminé » (plus de « client non lié »)")
add("N11.1-lien-termine N17.17-revision-vue-par-la-societe-lien-termine E13.2-fin-du-lien","d","Fin du lien vue par la société","GARDER")

# ---------------- (e) abonnement et gratuité ----------------
add("N24.1-abonnement-cabinet N24.1-abonnement-cabinet-espace-du-cabinet","e","Abonnement du cabinet : « formule Étendue », 86,00 € HT par mois","RÉÉCRIRE en page « PILIQI est gratuit pour les cabinets » : ni formule, ni membres, ni place, ni prix ; commission de 0,20 € HT par paiement de lien Stripe sur ses honoraires, factures de PILIQI de ces commissions")
add("N24.1-fenetre-changer-votre-formule-vos-options-cabine N24.1-fenetre-changer-votre-formule-vos-options-cabine-apres","e","Fenêtre « changer votre formule, vos options » du cabinet","RETIRER (aucune formule ni option à changer)")
add("N24.1-fenetre-passer-annee-cabinet-exemple N24.1-fenetre-passer-annee-cabinet-exemple-apres","e","Fenêtre « passer à l'année » du cabinet","RETIRER (rien à payer à l'année)")
add("N24.1-fenetre-resilier-abonnement-cabinet-exemple N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres","e","Fenêtre de résiliation de l'abonnement du cabinet","RETIRER, ou RÉÉCRIRE en « quitter PILIQI » si la résiliation reste (point ouvert 4)")
add("N24.1-onglet-factures-piliqi-cabinet-exemple","e","Onglet des factures de PILIQI au cabinet","RÉÉCRIRE : factures des seules commissions, état vide sans abonnement")
add("N24.2-fenetre-changer-moyen-paiement-cabinet-exemple","e","Changer le moyen de paiement du cabinet, bandeau « avant le 15/12/2027 » au fond","RETIRER, ou RÉÉCRIRE pour la seule commission selon son mode de prélèvement (point ouvert 4) ; bandeau ôté")
add("R24.2-accueil-du-cabinet-espace-du-cabinet R24.2-accueil-du-cabinet-menu-et-a-faire","e","Accueil du cabinet : « Ajouter un moyen de paiement » dans le menu et « À faire »","RÉÉCRIRE : bandeau et ligne « moyen de paiement » ôtés ; accueil sans dossier non lié")
add("A2-inscription-cabinet","e","Inscription d'un cabinet : lecture du SIREN au répertoire Sirene","RÉÉCRIRE : annoncer que PILIQI est gratuit pour les cabinets ; 6 étapes deviennent 5 (W29 : « Votre vente » ôtée)")
for f in sorted(cur):
    if re.search(r"E24\.9-conditions-generales-abonnement|N24\.9-apercu",f):
        rows.setdefault(f,("e","Conditions générales, partie « Abonnement » (quatre formules et leur prix)","RÉÉCRIRE : clause « gratuit pour les cabinets » et commission de 0,20 € HT ; le reste suit le passage à la carte"))

# lignes communes avec W29
w29=set()
for l in open(BASE+"W29-proprietaire-vend/releve-maquette.tsv"):
    c=l.split("\t")[0]
    if c!="chemin": w29.add(c)
w29b={base(c) for c in w29 if c.endswith(".html")}
communes={f for f in rows if f in w29 or base(f) in w29b}

ext={}
SP17="/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W28-abonnement/page/SP17-abonnement-des-cabinets.html"
ext[SP17]=("f","Page d'abonnement des cabinets : 0 € sous conditions, 3 membres, 20 Go, 1 siège, 20 factures, suppléments, simulateur, « dossiers liés à PILIQI ou non », « 3 mois offerts » au client","RÉÉCRIRE en entier : gratuit, sans condition ni limite de membres ni de place ; travail et honoraires avec les seuls clients sur PILIQI ; 0,20 € HT par paiement de lien Stripe ; FAQ des clients hors de PILIQI et des dossiers non liés retirées")
pub={
 "site-public/SP6-cabinets.html":("Page des cabinets : « vos dossiers, liés à PILIQI ou non », invitation avec établissements choisis, lettre de mission « avec un client sur PILIQI », honoraires","RÉÉCRIRE : « ou non » ôté ; PILIQI gratuit pour les cabinets, sans limite ; un client hors de PILIQI n'est pas géré ; « avec un client sur PILIQI » devient inutile ; établissements à l'invitation : point ouvert 1"),
 "site-public/SP8-abonnements.html":("Abonnements : « Cabinets : vous choisissez votre formule comme toute société »","RÉÉCRIRE : les cabinets ont PILIQI gratuit (lien vers leur page) ; la page suit aussi le passage à la carte"),
 "site-public/SP9-commencer.html":("Commencer : « Votre cabinet vous invite »","GARDER"),
 "site-public/SP13-avec-votre-comptable.html":("Avec votre comptable : lien ou expert-comptable déclaré (côté société)","GARDER"),
 "site-public/SP2-ce-que-fait-piliqi.html":("Ce que fait PILIQI (déclaration de TVA avec ou sans cabinet)","GARDER"),
 "site-public/SP1-accueil.html":("Accueil du site : « Votre expert-comptable »","GARDER"),
}
for k,(m,c) in pub.items(): ext["en-cours/"+k]=("f",m,c)

titres={"a":"(a) Dossiers, liste des dossiers, accueil, à faire et équipes","b":"(b) Invitation et naissance du dossier","c":"(c) Facturation des honoraires","d":"(d) Fin du lien","e":"(e) Abonnement et gratuité du cabinet","f":"(f) Site public"}
tout=[]
for f,(g,m,c) in rows.items():
    if f in communes: c+=" [commun W29]"
    tout.append((g,"en-cours/"+f,m,c))
for k,(g,m,c) in ext.items(): tout.append((g,k,m,c))
tout.sort(key=lambda x:(x[0],x[1]))
assert len({x[1] for x in tout})==len(tout)
M="/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/"
import os
for g,p,m,c in tout:
    assert os.path.exists(p if p.startswith("/") else M+p), p

with open(OUT+"releve-ecrans-cabinet.tsv","w") as o:
    o.write("chemin\tgroupe\tchangement\n")
    for g,p,m,c in tout: o.write(f"{p}\t{g}\t{c}\n")

def verdict(c):
    return "retirer" if c.startswith("RETIRER") else "réécrire" if c.startswith("RÉÉCRIRE") else "garder"
cpt=collections.Counter((g,verdict(c)) for g,p,m,c in tout)
L=[]
L.append("# Écrans touchés par « cabinet gratuit, seulement avec les clients sur PILIQI »\n")
L.append("Source : dernières sections de la décision de l'éditeur du 23/12 ; options a de Claude Q8 à Q11. Relevé seul : rien n'est modifié dans la maquette. Il remplace la partie « cabinet » de releve-ecrans.md, écrite avec l'ancienne condition d'un client abonné.\n")
L.append("Chemins relatifs à `/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/` (SP17 : chemin complet). Seules les versions courantes sont listées (copies remplacées et pages « depart- » écartées). `[commun W29]` : page aussi au relevé de W29. Verdicts « garder » : écrans vérifiés, sans changement dû à cette décision.\n")
L.append(f"**{len(tout)} pages.**\n")
L.append("| Groupe | Retirer | Réécrire | Garder | Total |\n|---|---|---|---|---|")
for g in "abcdef":
    a,b,c=(cpt[(g,v)] for v in ("retirer","réécrire","garder"))
    L.append(f"| {titres[g]} | {a} | {b} | {c} | {a+b+c} |")
for g in "abcdef":
    L.append(f"\n## {titres[g]}\n")
    blocs=collections.OrderedDict()
    for gg,p,m,c in tout:
        if gg==g: blocs.setdefault((m,c),[]).append(p)
    ordre=sorted(blocs.items(),key=lambda kv:({"retirer":0,"réécrire":1,"garder":2}[verdict(kv[0][1])],kv[1][0]))
    for (m,c),ps in ordre:
        L.append(f"- Montre : {m}.\n  Changement : {c}.")
        for p in ps: L.append(f"  - `{p}`")
MANQUE=[
 ("b","Fenêtre « Inviter un client » ouverte depuis la liste, sans dossier (SIREN et e-mail), avec ses refus (SIREN inconnu au répertoire, déjà lié à un autre cabinet sans le dire, plafond du jour). Rien ne lit les sociétés inscrites avant « Inviter »."),
 ("b","Liste « Invitations et demandes » sans dossier : en attente, expirées, refusées ; gestes retirer, renvoyer, accepter, refuser ; vue d'un membre qui n'a pas ce droit."),
 ("b","Invitation ouverte : détail d'une invitation en attente (rien d'autre ne se fait sur ce client)."),
 ("b","Dossier qui vient de naître à l'acceptation d'une invitation envoyée (vide, équipe à composer, établissement d'honoraires à choisir, vigilance à déposer). Seuls existent les écrans après acceptation d'une demande du client."),
 ("b","Dépôt, après l'acceptation, de la vigilance et de l'identification faites hors de PILIQI."),
 ("a","Accueil et liste d'un cabinet sans aucun client lié (état vide qui mène à l'invitation)."),
 ("a","Foyer fiscal rattaché au dossier d'un client lié : création, fiche, lecture seule au lien terminé (les N18.7 et Q18.4 montrent un foyer « sans SIREN, tenu à part des dossiers par SIREN »)."),
 ("c","Refus de facturer un client non lié : dans l'établissement du cabinet, « Nouveau client » n'offre que « Depuis un dossier » (ni saisie libre, ni SIREN), et la sélection du client d'une facture ne propose que les clients liés ; l'écran « Depuis un dossier » n'est pas dessiné."),
 ("d","Facture d'honoraires d'un client au lien terminé : avoir, paiement noté, relance et lien Stripe permis, « Nouvelle facture » refusée avec son alerte."),
 ("d","Dossier au lien terminé en lecture seule pour les onglets sans dessin (Fiche, Pièces, Charges, Banque, Contrôles, Mission, Conseil et IS)."),
 ("d","Client dont la fonction « Votre comptable » est retirée ou la société résiliée : ce que voit le cabinet (mêmes écrans que la fin du lien)."),
 ("e","Page « Abonnement » d'un cabinet gratuit : ce qu'elle montre, et la liste des commissions des paiements par lien de ses honoraires."),
 ("f","Page publique « PILIQI est gratuit pour les cabinets » (la SP17 à refaire), et son entrée depuis SP6 et SP8."),
]
L.append("\n## Écrans qui manquent (à dessiner avant le code)\n")
for g,x in MANQUE: L.append(f"- ({g}) {x}")
L.append("\n## Lignes communes avec W29\n")
L.append("Ces pages sont au relevé des deux lots : les faire en un seul passage.\n")
for f in sorted(communes): L.append(f"- `en-cours/{f}`")
L.append("\nDe plus, hors pages communes : les honoraires (N17.5) reposent sur « qui peut émettre » (W29 : le propriétaire facture d'office) et N26.1 reçoit « Nouvelle facture » par W29 ; « Caisse » s'ôte des pages du cabinet (W28). Côté règles : `cabinets.md` l. 24 et 25, `equipe-du-cabinet.md` l. 63 et 65, `inscription-et-verification.md` l. 71 (voir `critique-du-releve.md`, § 2.8).")
PTS=[
 "`cabinets.md` l. 48 et 50 : le cabinet choisit à l'invitation les établissements et activités du client et saisit des coordonnées « dans son dossier » ; l'option a de Q8 ne laisse que SIREN et e-mail. Garder le choix des établissements dans la fenêtre « Inviter un client », ou le retirer (et alors qui les choisit) ? SP6, N13.5 et R13.3-inviter en dépendent.",
 "« Trois mois offerts » au client invité par son cabinet (question d'argent 8, retrait recommandé) : non tranché ; SP17 l'affiche, aucune page de la maquette ne le montre.",
 "Foyer fiscal (Q10) : où et comment il se crée et se rattache, maintenant que « Nouveau dossier » disparaît ; un foyer pour plusieurs dossiers liés ?",
 "Page « Abonnement » du cabinet : résilier, passer à l'année, changer de formule et moyen de paiement disparaissent-ils tous ? Le moyen de paiement dépend du prélèvement de la commission, non tranché.",
 "Devis dans l'établissement du cabinet : seulement pour un client lié, ou retiré (aucun devis à un prospect hors de PILIQI) ?",
 "Dr A. K. (BNC, non lié dans la maquette) : devient-il lié (2035, recettes et contrôles réécrits sur lui), ou ces écrans passent-ils à un autre dossier BNC lié ?",
 "Numéro de dossier (0388, 0719) : attribué à l'acceptation seulement (recommandé).",
 "Client lié sans la fonction « Comptabilité » : le cabinet ne tient pas ses livres (règle actuelle) ; les écrans BNC et 2035 supposent la fonction.",
]
L.append("\n## Points ouverts\n")
for i,p in enumerate(PTS,1): L.append(f"{i}. {p}")
open(OUT+"releve-ecrans-cabinet.md","w").write("\n".join(L)+"\n")
print("TOTAL",len(tout),"communes",len(communes),dict(cpt))
# contrôle : pages cabinet qui citent le sujet et ne sont pas au relevé
rest=[f for f,r in sorted(cur.items()) if f not in rows and re.search(r"non liés?|Non lié|Nouveau dossier|0388|Invitation envoyée|moyen de paiement à votre abonnement",T(r)) and r.get("sp")=="cab"]
print("RESTE",len(rest),[f.replace("images-module-","m")[:-5] for f in rest])
