# Écrit les consignes des lots W24a… depuis plan.md (blocs « Revient », « Reste », « Retiré ») et lots.json (listes fermées).
import json,os,re
ICI=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.join(ICI,'..')
PLAN=open(os.path.join(BASE,'plan.md'),encoding='utf-8').read()
LOTS=json.load(open(os.path.join(ICI,'lots.json'),encoding='utf-8'))
W='/tmp/claude-0/s/776445562285/scratchpad/etude-w20/'
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
MAQ='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette'

def bloc(section):
    m=re.search(r'^## %d\. .*?$(.*?)(?=^## )'%section,PLAN,re.S|re.M)
    t=m.group(1)
    i=t.index('Modèle :'); j=t.index('**Pages')
    return t[i:j].strip()+'\n'

TITRE_SECTION={1:'Ventes et achats',2:'Charges du dossier',3:'TVA du dossier',4:'Fiche du dossier',5:'Mission',6:'Conseil et IS',7:'Paie et DSN',8:'Juridique',9:'Accueil du cabinet',10:'Équipe des dossiers',11:'Télécharger les documents',12:'Journal des dossiers',13:'Fenêtre « Nouveau dossier »'}

GEN="disposition de l’écran du modèle reprise (maquette unique), avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (nouveau-piliqi.md l. 19)"
VA="disposition de l’écran d’origine reprise, avec tout ce que l’écran modernisé y avait ajouté et ce que les règles y changent (cabinet-hors-des-etablissements.md l. 23)"
CH="même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (charges-et-tva.md l. 12)"
TV="même écran que la page de la société, celui de la maquette unique, avec tout ce que l’écran modernisé y avait ajouté ; seuls les gestes suivent les droits du rôle (declaration-de-tva.md l. 22)"
def fondtxt(ref,regle):
    return "le fond suit la disposition de l’écran du modèle, comme la page %s ; la fenêtre, le menu ou le bandeau ouvert dessus ne change pas (%s)"%(ref.replace('`',''),regle)

ONGLET="tout ce qui vient avant le contenu de l’onglet : barre du haut, menu, en-tête et onglets du dossier (`div.bloc-onglets13`), bandeau « Tenue » s’il y en a un, ligne « Votre rôle dans ce dossier »"

SPEC={
'W24a':dict(titre="Ventes et achats : les journaux à la disposition de l’écran d’origine",
  regles="`cabinet-hors-des-etablissements.md` l. 23 à l. 35 (l. 23 jusqu’au bout de la ligne), `societe-et-etablissements.md` (« établissement »), la dernière ligne de `ecrans.md` (compteurs d’une liste)",
  exemple="`EC/images-module-14/R14.1-journal-ventes.html`, refaite en W23b : c’est l’exemple à suivre pour chaque journal (sa capture claire 1280 à côté de `W/travail/W23b/origine-journaux.png`). Son code et l’extrait de l’origine : `W/travail/W23/origine-journaux-et-mois.txt` ; les classes `cpt-card`, `cx-seg`, `cpt-num`… sont déjà dans le `<style id=\"maquette\">` de chaque page.",
  modele="compte `claire`, route `{ v: 'dos', d: '0633', t: 'vach' }`, vue « Journaux » (`[data-a=\"cptm\"][data-v=\"A\"]`)",
  corrige=VA, fondref="`R14.1-journal-achats` ou `R14.1-journal-encaissements` refaite dans ce lot", fondregle="cabinet-hors-des-etablissements.md l. 23",
  marqueur="tout ce qui vient avant le choix « Exercice 2027 » (barre du haut, menu, en-tête et onglets du dossier, ligne du rôle, encadré « Seulement les pièces comptables… », sélecteur « Journaux · Mois par mois · Suivi des pièces »)",
  notes=["Le lot W23e est fini (`W/travail/w23e-a-commiter.txt` existe). Vérifie que les cinq fenêtres 10 à 14 existent ; s’il en manque une, arrête-toi et dis-le, sans la remplacer.",
         "Fais d’abord les pages 1 et 2, puis les fenêtres. W23e a posé chaque fenêtre sur une copie complète de sa page de départ, assombrie : son fond reprend donc, octet pour octet, le contenu de la vue de la page refaite (1 pour 10 à 13, 2 pour 14), sous le voile. Si un fond n’est pas une copie complète, il garde seulement ses blocs, à la disposition de la page refaite. La fenêtre elle-même ne change pas.",
         "Chaque numéro de pièce d’un journal reste un lien, avec le même texte : `W/lots/W23e-liens-pages-corrigees.json` relie ceux de `R14.1-journal-achats`, `R14.1-journal-encaissements` et `R14.1-journal-clotures` à leur fenêtre.",
         "Le tableau d’un journal défile en lui-même dans sa carte (`overflow-x:auto` sur sa boîte, comme `R14.1-journal-ventes`) : à 390, la page ne défile jamais de côté."]),
'W24b':dict(titre="Ventes et achats : « Mois par mois », fenêtres du journal des ventes et espace de l’expert-comptable déclaré",
  regles="`cabinet-hors-des-etablissements.md` l. 23 à l. 35, la dernière ligne de `ecrans.md`",
  exemple="`EC/images-module-14/R14.1-mois-par-mois.html` et `R14.1-journal-ventes.html`, refaites en W23b (captures claires 1280 à côté de `W/travail/W23b/origine-mois.png` et `origine-journaux.png`) ; pour les pages N14.1, `EC/images-module-14/N14.1-ventes-et-achats-suivi-des-pieces.html`, refaite en W23, montre comment l’espace de l’expert-comptable déclaré garde ses choix « Période » et « Établissement ».",
  modele="compte `claire`, route `{ v: 'dos', d: '0633', t: 'vach' }`, vues « Journaux » et « Mois par mois »",
  corrige=VA, fondref="`R14.1-journal-ventes`", fondregle="cabinet-hors-des-etablissements.md l. 23",
  marqueur="tout ce qui vient avant le choix « Exercice 2027 » (pour les pages N14.1 : avant le sélecteur « Journaux · Mois par mois · Suivi des pièces »)",
  notes=["Attends la fin du lot W24a (`W/travail/w24a-a-commiter.txt` existe) : ses journaux refaits servent ici d’exemple.",
         "Page 2 : `cp` de `EC/images-module-14/R14.1-mois-par-mois.html` (déjà refaite en W23b) sur `EC/images-module-26b/F26.22-R14.1-mois-par-mois.html`, puis ses quatre images recapturées. Ne touche jamais `EC/images-module-26b/depart-F26.22-R14.1-mois-par-mois.html`.",
         "Pages 3 et 4 : le fond derrière la fenêtre reprend le contenu de la vue de `R14.1-journal-ventes` refaite, octet pour octet ; la fenêtre ne change pas.",
         "Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté."]),
'W24c':dict(titre="Charges du dossier : même écran que la page de la société",
  regles="`charges-et-tva.md` en entier (l. 12 jusqu’au bout de la ligne, l. 16 à l. 31 surtout), `equipe-du-cabinet.md` l. 36 à l. 41, la dernière ligne de `ecrans.md`",
  exemple="`EC/images-module-14/R14.2-charges-collaboratrice.html`, refaite en W23c : c’est l’exemple à suivre (captures du modèle `W/travail/W23c/modele-charges-cabinet.png` et `modele-charges-societe.png`, avec leur `.html`).",
  modele="compte `paul`, route `{ v: 'dos', d: '0633', t: 'charges' }` ; page de la société : compte `shaddad`, route `{ v: 'fin', t: 'charges' }`",
  corrige=CH, fondref="`R14.2-charges-collaboratrice`", fondregle="charges-et-tva.md l. 12",
  marqueur=ONGLET,
  notes=["Les gestes suivent le rôle de la page : l’assistante (page 1) saisit et ne valide pas ; sans signataire valable (page 3), aucune validation.",
         "Pages 2 et 3 : le lien ouvre plusieurs établissements, la colonne « Établissement » revient dans la liste, comme dans le modèle `{ v: 'dos', d: '0641', t: 'charges' }` (capture `W/travail/audit-modeles/modeles/dos-charges-0641.png`).",
         "Pages 7 et 8 : pages de correction à elles (titre et bande « Correction proposée ») ; leur contenu suit la page d’essai, leur titre et leur bande restent les leurs.",
         "Ne relie aucune case du tableau « Ce qui est déjà saisi » : la fenêtre `R14.2-fenetre-charges-d-une-case` n’est dessinée que pour Lebrun Mobile.",
         "La liste des charges défile en elle-même dans sa carte : à 390, la page ne défile jamais de côté."]),
'W24d':dict(titre="TVA du dossier : le circuit de la CA3, même écran que la page de la société",
  regles="`declaration-de-tva.md` l. 21 à l. 45 (l. 22 jusqu’au bout de la ligne), `equipe-du-cabinet.md` l. 36 à l. 41, la dernière ligne de `ecrans.md`",
  exemple="`EC/images-module-17/R17.1-tva-a-preparer.html`, refaite en W23c : c’est l’exemple à suivre (captures du modèle `W/travail/W23c/modele-tva-cabinet.png`, `modele-tva-cabinet-0633.png`, `modele-tva-societe.png`, avec leur `.html`).",
  modele="compte `paul`, route `{ v: 'dos', d: '0427', t: 'tva' }` ; page de la société : compte `shaddad`, route `{ v: 'fin', t: 'tva' }`",
  corrige=TV, fondref="", fondregle="declaration-de-tva.md l. 22",
  marqueur=ONGLET,
  notes=["La frise des six étapes marque l’étape de l’état de la page (préparée, envoyée pour accord, accord donné, télétransmise, rejetée…) ; les mentions de l’état que la page montre restent, mot pour mot.",
         "Page 15 : `cp` de la page 1 refaite, puis ses quatre images recapturées.",
         "Le tableau de la CA3 défile en lui-même dans sa carte : à 390, la page ne défile jamais de côté."]),
'W24e':dict(titre="TVA du dossier : dossier non lié, liens réduits et blocs de la TVA",
  regles="`declaration-de-tva.md` l. 21 à l. 45 et l. 55, `equipe-du-cabinet.md` l. 72, `cabinet-hors-des-etablissements.md` l. 22, la dernière ligne de `ecrans.md`",
  exemple="`EC/images-module-17/R17.1-tva-a-preparer.html`, refaite en W23c (captures du modèle `W/travail/W23c/modele-tva-cabinet.png`, `modele-tva-cabinet-0633.png`).",
  modele="compte `paul`, route `{ v: 'dos', d: '0427', t: 'tva' }` (et `d: '0633'`) ; page de la société : compte `shaddad`, route `{ v: 'fin', t: 'tva' }`",
  corrige=TV, fondref="`R17.1-tva-dossier-non-lie` refaite dans ce lot", fondregle="declaration-de-tva.md l. 22",
  marqueur=ONGLET,
  notes=["Pages 4, 5 et 7 : une règle réduit la page (lien partiel, lien terminé, société suspendue) ; seuls reviennent la carte et l’allure du modèle autour de ce que la page montre ; aucune tuile, frise ni bouton que la règle retire.",
         "Pages 9 à 12 : la page ne montre qu’un ou deux blocs de l’onglet ; chaque bloc passe dans une carte du modèle (`section.card`, titre `h2`, tableau à l’allure du modèle), sans redessiner le reste de l’onglet ni ajouter de chiffre de la CA3 (question 5 de `W/etude-w24/questions.md`, option a, en attendant la réponse de l’éditeur).",
         "Page 6 : `cp` de la page 5 refaite, puis ses quatre images recapturées.",
         "Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté."]),
'W24f':dict(titre="Fiche du dossier : la grille à deux colonnes du modèle",
  regles="`cabinet-hors-des-etablissements.md` l. 22, `equipe-du-cabinet.md` l. 24, `production-comptable-du-cabinet.md` l. 31, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord, regarde sa capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-fiche.png`, puis fais les autres comme elle.",
  modele="compte `paul`, route `{ v: 'dos', d: '0427', t: 'fiche' }` ; captures du relevé `W/travail/audit-modeles/modeles/dos-fiche.png` et montage `W/travail/audit-modeles/mont/dos-fiche.png`",
  corrige=GEN, fondref="`R16.2-fiche-chef-de-mission` (Paul R.) ou `R16.2-fiche-collaboratrice` (Inès B.) refaite dans ce lot", fondregle="nouveau-piliqi.md l. 19",
  marqueur=ONGLET,
  notes=["Pages 3 à 6 : pages à elles (corrections de la partie 18, pages de la partie 26) : elles gardent leur titre et leur bande ; leur contenu suit la page 1 ou 2, avec ce que leur bande y change. La bande des pages F26.2 s’écrit `<aside aria-label=\"Annotation de maquette\" class=\"annotation\">` : cherche-la ainsi.",
         "Pages 7 à 9 : `cp` de leur source refaite, puis leurs quatre images recapturées.",
         "Pages 10 à 15 : la cloche, le menu du compte ou la palette ne changent pas ; seul le fond (la fiche) suit la page 1 (Paul R.) ou 2 (Inès B.)."]),
'W24g':dict(titre="Mission, Conseil et IS : les grilles à deux colonnes du modèle",
  regles="`equipe-du-cabinet.md` l. 45 et l. 67, `production-comptable-du-cabinet.md` l. 28, `missions-du-cabinet.md` l. 43 à l. 48, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour ces vues : les pages 1 (Mission) et 7 (Conseil et IS) deviennent les exemples ; fais-les d’abord, regarde leur capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-mission.png` et `dos-conseil.png`.",
  modele="compte `paul`, routes `{ v: 'dos', d: '0427', t: 'mission' }` et `{ v: 'dos', d: '0427', t: 'conseil' }`",
  corrige=GEN, fondref="", fondregle="nouveau-piliqi.md l. 19",
  marqueur=ONGLET,
  notes=["Une colonne du modèle que la page n’a pas pour ce rôle (par exemple « Honoraires facturés » pour une collaboratrice qui ne lit que son temps) ne s’ajoute pas : la grille garde ce que la page montre.",
         "Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté."]),
'W24h':dict(titre="Paie et DSN : les états de la page à la disposition du modèle",
  regles="`missions-du-cabinet.md` l. 15 à l. 31, `equipe-du-cabinet.md` l. 25, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord, regarde sa capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-paie.png`.",
  modele="compte `claire`, route `{ v: 'dos', d: '0427', t: 'paie' }`",
  corrige=GEN, fondref="`R18.2-paie-et-dsn-dsn-a-deposer` refaite dans ce lot", fondregle="nouveau-piliqi.md l. 19",
  marqueur=ONGLET,
  notes=["« Bulletins » ne revient pas : PILIQI ne calcule aucun bulletin ; le tableau du modèle porte les « Pièces de paie » de la page.",
         "Pages 6 et 7 : une grille DSN | variables par établissement employeur, dans l’ordre de la page.",
         "Pages 10 et 11 : `cp` de la page 1 refaite, puis leurs quatre images recapturées.",
         "Les tableaux défilent en eux-mêmes dans leur carte : à 390, la page ne défile jamais de côté."]),
'W24i':dict(titre="Paie et DSN : le fond des fenêtres",
  regles="`missions-du-cabinet.md` l. 15 à l. 31, `nouveau-piliqi.md` l. 19",
  exemple="les pages du lot W24h refaites : `R18.2-paie-et-dsn-dsn-a-deposer` (Atelier Morel), `N18.2-dsn-teletransmise-piliqi-option-question-q18-2` et `Q18.2-dsn-qui-depose-option-a` (Troc Multimédia), `R18.2-paie-et-dsn-etablissements-employeurs` (Mobile Express).",
  modele="compte `claire`, route `{ v: 'dos', d: '0427', t: 'paie' }`",
  corrige=GEN, fondref="du lot W24h du même dossier", fondregle="nouveau-piliqi.md l. 19",
  marqueur=ONGLET,
  notes=["Attends la fin du lot W24h (`W/travail/w24h-a-commiter.txt` existe).",
         "Le fond garde exactement les blocs qu’il montre aujourd’hui (souvent la seule carte de la DSN) ; seuls leur place dans la grille et leur allure suivent la page refaite du même dossier. Pour Maison Ferrand (page 7), suis la page 1 avec les chiffres que le fond montre.",
         "Page 4 : `cp` de la page 3 refaite, puis ses quatre images recapturées."]),
'W24j':dict(titre="Juridique : « Vie sociale » à côté de la fiche juridique",
  regles="`missions-du-cabinet.md` l. 32 à l. 36, `equipe-du-cabinet.md` l. 25, `cabinet-hors-des-etablissements.md` l. 22, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord, regarde sa capture claire 1280 à côté de `W/travail/audit-modeles/modeles/dos-juridique.png`.",
  modele="compte `marc`, route `{ v: 'dos', d: '0427', t: 'juridique' }`",
  corrige=GEN, fondref="refaite dans ce lot qui montre le même dossier (1 Atelier Morel, 2 Mobile Express, 3 Troc Multimédia)", fondregle="nouveau-piliqi.md l. 19",
  marqueur=ONGLET,
  notes=["La fiche juridique ne prend que les lignes du modèle dont la page a déjà la donnée ; « Résultat provisoire » ne s’ajoute pas.",
         "Fenêtres 5 à 9 : le fond garde exactement les blocs qu’il montre ; seules leur place dans la grille et leur allure suivent la page refaite du même dossier."]),
}
ACC=dict(regles="`cabinets.md` l. 40, `tableau-de-bord.md` l. 32, `echanges-cabinet-client.md` l. 25, `demonstration.md` l. 18, `ecrans.md` l. 74, l. 79 et l. 100, `production-comptable-du-cabinet.md` l. 31, `nouveau-piliqi.md` l. 19",
  modele="compte `claire`, routes `{ v: 'c', t: 'dash' }` (écran 209) et `{ v: 'home' }` (écran 110) ; captures du relevé `W/travail/audit-modeles/modeles/accueil-c-209.png`, `accueil-portefeuille-110.png`, montage `W/travail/audit-modeles/mont/accueil-c-209.png`",
  corrige=GEN, fondregle="nouveau-piliqi.md l. 19",
  marqueur="tout ce qui vient avant la première carte sous l’en-tête « Accueil » (barre du haut, menu, titre, « Cabinet actif », « Nouveau dossier »), puis les tuiles, « Votre société », « À faire », « Mes signatures », « Échéances à venir » et « Activité récente », qui ne changent pas")
TABLE="Le tableau des dossiers a dix colonnes : il défile en lui-même dans sa carte (`overflow-x:auto` sur sa boîte, comme le `.tw` du modèle) ; à 390, la page ne défile jamais de côté. Garde le titre de la page (« Vos dossiers » pour le propriétaire, « Mes dossiers » pour un membre) tant que l’éditeur n’a pas répondu à la question 3 de `W/etude-w24/questions.md`."
SPEC['W24k']=dict(ACC,titre="Accueil du cabinet : le tableau des dossiers et les cartes du propriétaire",
  exemple="aucune page n’est encore refaite pour cette vue : la page 1 devient l’exemple ; fais-la d’abord et regarde sa capture claire 1280 à côté de `accueil-c-209.png`.",
  fondref="",notes=[TABLE,"Page 4 : la carte « Vérification du cabinet » revient (phrase de l’état du cabinet, SIREN), à la façon de 209 ; sur les autres pages, cabinet actif, elle ne revient pas (cabinets.md l. 40 : tant qu’elle reste).","Page 3 : « Vos étapes » dépliée prend la liste à cocher de 209 (rond vert coché, titre en lien, date dessous).","Page 9 : correction à elle (titre et bande « · correction ») : contenu comme la page 1, titre et bande gardés.","Pages 2, 5, 8, 10, 11, 12 et 14 : `cp` de leur source refaite, puis leurs quatre images recapturées (la 12 après la 11)."])
SPEC['W24l']=dict(ACC,titre="Accueil du cabinet : les membres et les pages « après »",
  exemple="les pages du lot W24k refaites, surtout `EC/images-module-13/R13.1-accueil-proprietaire.html`.",
  fondref="",notes=["Attends la fin du lot W24k (`W/travail/w24k-a-commiter.txt` existe).",TABLE,"« Mes dossiers » d’un membre : ses seuls dossiers, son rôle sur chaque ligne (cabinets.md l. 40).","Pages 6 et 7 : corrections à elles (titre et bande « · correction ») : contenu comme la page 2 ou 3, titre et bande gardés.","Page 1 : `cp` de `EC/images-module-24/R24.2-accueil-du-cabinet-menu-et-a-faire.html` (refaite en W24k) ; page 8 : `cp` de la page 2 refaite ; puis leurs quatre images recapturées."])
SPEC['W24m']=dict(ACC,titre="Accueil du cabinet : le fond des fenêtres et des menus",
  exemple="`EC/images-module-13/R13.1-accueil-proprietaire.html`, refaite en W24k.",
  fondref="`R13.1-accueil-proprietaire` refaite en W24k",
  notes=["Attends la fin du lot W24k (`W/travail/w24k-a-commiter.txt` existe).","Le fond garde exactement les blocs qu’il montre ; seul le tableau des dossiers (et ce qui revient du modèle sur ce fond) suit `R13.1-accueil-proprietaire` refaite. La fenêtre, le menu ou la carte de la cloche ne changent pas.",TABLE,"Pages 8, 10, 12 et 14 : `cp` de leur source refaite, puis leurs quatre images recapturées."])
SPEC['W24n']=dict(ACC,titre="Accueil du cabinet : le fond des bandeaux, du menu du compte et de la cloche",
  exemple="`EC/images-module-13/R13.1-accueil-proprietaire.html`, refaite en W24k.",
  fondref="`R13.1-accueil-proprietaire` refaite en W24k",
  notes=["Attends la fin du lot W24k (`W/travail/w24k-a-commiter.txt` existe).","Le fond garde exactement les blocs qu’il montre ; seul le tableau des dossiers suit `R13.1-accueil-proprietaire` refaite. Le bandeau, le menu ou la carte de la cloche ne changent pas.",TABLE,"Pages 2, 4, 6, 8, 10, 12 et 14 : `cp` de leur source refaite, puis leurs quatre images recapturées."])
SPEC['W24o']=dict(titre="Équipe des dossiers et Télécharger les documents, à la disposition du modèle",
  regles="`equipe-du-cabinet.md` l. 25, l. 36 à l. 43, `ecrans.md` l. 100, `emails-audit-fichiers.md` l. 55 à l. 75, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour ces vues : les pages 1 (équipe) et 7 (téléchargement) deviennent les exemples ; fais-les d’abord.",
  modele="compte `claire`, routes `{ v: 'team' }` (écran 219) et `{ v: 'c', t: 'dl' }` (écran 214) ; captures du relevé `W/travail/audit-modeles/modeles/equipe-droits-219.png`, `telecharger-214.png`, montages dans `W/travail/audit-modeles/mont/`",
  corrige=GEN, fondref="`R13.4-equipes-des-dossiers` refaite dans ce lot", fondregle="nouveau-piliqi.md l. 19",
  marqueur="tout ce qui vient avant le contenu de la page sous son titre (pour l’équipe : jusqu’aux onglets « Membres » / « Équipes des dossiers » et au bandeau « Un dossier est sans signataire », compris)",
  notes=["Le tableau des équipes a une colonne par rôle (sept) : il défile en lui-même dans sa carte ; à 390, la page ne défile jamais de côté. Une case vide dit « — ».","La matrice « Droits par personne » du modèle ne revient pas (equipe-du-cabinet.md l. 25 et l. 36 à l. 41 ; ecrans.md l. 100).","Télécharger : ce qui revient du modèle et que la page n’a pas encore (cases à cocher des documents trouvés, total de la sélection) prend les documents et les chiffres que la page montre ; s’il en faut d’autres, prends-les dans les pages du même client et de la même période (`timeout 60 grep -l`), et note-les à la fin de `EC/donnees-fixes-des-images.md`.","Pages 2, 6 et 9 : `cp` de leur source refaite, puis leurs quatre images recapturées."])
SPEC['W24p']=dict(titre="Journal des dossiers et fenêtre « Nouveau dossier », à la disposition du modèle",
  regles="`equipe-du-cabinet.md` l. 53 et l. 63, `isolation-et-lectures.md` l. 83, `production-comptable-du-cabinet.md` l. 28, `nouveau-piliqi.md` l. 19",
  exemple="aucune page n’est encore refaite pour ces vues : les pages 1 et 7 deviennent les exemples ; fais-les d’abord.",
  modele="compte `claire`, route `{ v: 'audit' }` (écran 221) ; fenêtre « Nouveau client » de l’écran 213 : route `{ v: 'c', t: 'clients' }`, bouton « Nouveau client » ; captures du relevé `W/travail/audit-modeles/modeles/journal-dossiers-221.png`, `fenetre-nouveau-client.png`",
  corrige=GEN, fondref="", fondregle="nouveau-piliqi.md l. 19",
  marqueur="journal : tout ce qui vient avant la liste des actions (titre et filtres « Du / au », « Dossier », « Membre », « Nature » compris) ; fenêtre « Nouveau dossier » : tout ce qui n’est pas la fenêtre (le fond ne change pas)",
  notes=["Page 7 : c’est la fenêtre qui change, pas son fond : les deux étapes du modèle en tête, le panneau « Ce que PILIQI paramètre seul », les champs de la page, le choix de l’« Établissement de facturation » s’il n’y est pas encore (equipe-du-cabinet.md l. 63) ; aucune recherche parmi les sociétés inscrites (isolation-et-lectures.md l. 83 ; question 1 de `W/etude-w24/questions.md`, option a) ; pas d’honoraires (production-comptable-du-cabinet.md l. 28).","Pages 3 et 8 : `cp` de leur source refaite, puis leurs quatre images recapturées."])

SORTE={'principale':'page principale','fond':'page de fond (fenêtre ou menu sur la vue)','copie':'copie','correction':'page de correction à elle','correction-fond':'page de correction à elle, de fond','fenetre':'fenêtre redessinée, fond inchangé'}

def note_plan(page):
    m=re.search(r'^\d+\. `%s`(.*)$'%re.escape(page),PLAN,re.M)
    return (m.group(1).strip(' :') if m else '')

def ecrire(lot):
    sp=SPEC[lot]; L=LOTS[lot]; pages=L['pages']; secs=L['sections']
    x=lot.lower()
    out=[]
    o=out.append
    o('# Lot %s : %s\n'%(lot,sp['titre']))
    o("Lis d’abord en entier `%sconsignes-w20.md` : ses interdits, ses captures (commande `cap-lot.sh`, lot de capture `ECH-%s`) et son aspect valent ici. Lis aussi `%setude-w24/plan.md` en entier, surtout « Les sortes de pages » et la partie %s. Ce lot ne crée aucune page : il corrige en place les %d pages de sa liste, et seulement elles.\n"%(W,lot,W,' et la partie '.join(str(s) for s in secs),len(pages)))
    o("Chemins : `EC` = `%s`, `W` = `%s`, `<maquette>` = `%s`.\n"%(EC,W,MAQ))
    o("Interdits : ne touche à aucune page hors de la liste ci-dessous, ni à aucun fichier `depart-*` (dans `images-module-1d/`, `images-module-26b/` ni ailleurs : ce sont les instantanés des lots passés, ils gardent l’ancienne disposition). Ne touche ni `m01.js`, ni `piliqi-demo.html`, ni rien dans `<maquette>` (lecture seule), ni `/home/user/piliqiediteur` (lecture seule). Ne fais aucun commit ni push. Lance Python avec `python3 -I`, et mets `timeout` devant toute recherche large. N’envoie rien sur Internet. `EC/donnees-fixes-des-images.md` ne s’écrit qu’à la fin, en ajoutant une section à la suite, jamais au milieu.\n")
    o('## Pourquoi\n')
    o("Décision de l’éditeur du 20/12/2026 : un écran modernisé de l’espace du cabinet qui a son modèle dans la maquette unique garde la disposition de ce modèle (cartes, grilles à deux colonnes, onglets avec leur nombre, puces, tuiles, frises, tableaux, blocs), et y ajoute tout ce que l’écran modernisé avait de plus et ce que les règles y changent, sans rien perdre. Une règle passe toujours avant le modèle : ce qu’elle retire ou change le reste.\n")
    o("Lis en entier, dans `/home/user/piliqiediteur/.claude/rules/` : %s. Cite les règles par leur fichier et leur ligne.\n"%sp['regles'])
    o('## Le modèle\n')
    o("Ouvre la démonstration dans le navigateur, en lecture seule, comme `W/travail/W23c/sonde-modele.js` : `const { ouvrir } = require('<maquette>/tests/m1-outils')`, `ouvrir('<maquette>/piliqi-demo.html')`, puis `t.aller(<compte>, <route>)` : %s. Enregistre la capture 1280 de la zone principale et son `outerHTML` dans `W/travail/%s/modele-*.png` et `.html`. Scripts dans `W/travail/%s/`, jamais dans la maquette. Les captures du relevé sont dans `W/travail/audit-modeles/modeles/` et ses montages (modèle à gauche, page à droite) dans `W/travail/audit-modeles/mont/`.\n"%(sp['modele'],lot,lot))
    o("Les classes du modèle (`card`, `grid`, `g2`, `g2w`, `tiles`, `tile`, `steps`, `log`, `tw`, `cpt-*`, `cx-seg`, `piliqi-charges__*`…) sont déjà dans le `<style id=\"maquette\">` de chaque page : sers-t’en telles quelles. N’ajoute du CSS que pour ce que le modèle n’a pas, court, dans un `<style>` ajouté après celui de la page, aux variables de la page, clair et sombre.\n")
    o("Exemple : %s\n"%sp['exemple'])
    for s in secs:
        o('## Ce qui change : %s (plan, partie %d)\n'%(TITRE_SECTION[s],s))
        o(bloc(s))
    o('## Points de ce lot\n')
    for n in sp['notes']: o('- '+n)
    o('')
    o('## La liste fermée (%d pages, chemins sous `EC`)\n'%len(pages))
    for p in pages:
        t='%d. `%s` · %s'%(p['num'],p['page'],SORTE[p['classe']])
        if p['source']: t+=' de `%s`'%p['source']
        n=note_plan(p['page'])
        if n and not p['source']: t+=' · '+n
        o(t)
    o('')
    o('## Chaque sorte de page\n')
    o("- **Page principale** : garde à l’identique, octet pour octet, %s. Puis redessine le contenu de la vue à la disposition du modèle, avec tout ce que la page montrait et ce que les règles y changent (partie du plan ci-dessus). Chiffres : tous ceux que la page montre restent, exactement ; un élément du modèle qui demande un chiffre que la page n’a pas prend ce chiffre dans une page du même dossier et de la même période (`timeout 60 grep -l` dans `EC/images-module-*`), calculé pour tomber juste ; s’il n’y en a pas, l’élément ne s’ajoute pas et tu le dis dans ton compte rendu.\n"%sp['marqueur'])
    if any(p['classe'] in ('fond','correction-fond') for p in pages):
        o("- **Page de fond** : la fenêtre, le menu, la cloche, la palette ou le bandeau ne changent pas, octet pour octet. Derrière eux, le fond garde exactement les blocs qu’il montre ; leur disposition et leur allure suivent la page %s. N’ajoute au fond aucun bloc qu’il n’avait pas.\n"%(sp['fondref'] or 'refaite de ce lot qui montre le même dossier et le même état'))
    if any(p['classe']=='copie' for p in pages):
        o("- **Copie** : copie d’abord l’ancienne copie et ses quatre images dans `W/travail/%s/avant/<dossier>/` ; quand sa source est finie, `cp` de la source sur la copie (octet pour octet, rien à la main), puis recapture des quatre images de la copie dans son propre dossier. Une copie de `images-module-1d/` est celle que lit la maquette cliquable.\n"%lot)
    if any(p['classe'].startswith('correction') for p in pages):
        o("- **Page de correction à elle** : elle garde son `<title>`, sa description et sa bande ; son contenu suit sa page d’origine refaite, avec ce que sa propre bande y change.\n")
    if any(p['classe']=='fenetre' for p in pages):
        o("- **Fenêtre redessinée** : le fond derrière la fenêtre ne change pas ; seule la fenêtre prend la disposition du modèle, avec tout ce qu’elle montrait et ce que les règles y changent.\n")
    o('## Pour chaque page (hors copies)\n')
    o("- Copie d’abord la page et ses quatre images actuelles (`<nom>-clair-1280.webp`, `-sombre-1280`, `-clair-390`, `-sombre-390`) dans `W/travail/%s/avant/<dossier>/`.\n- Change la page par un script Python dans `W/travail/%s/`, jamais à la main.\n- Garde son `<title>` et sa bande `<aside … class=\"annotation\">`. En tête de la liste de la bande, ajoute :\n  - page principale ou de correction : `<li><b>Corrigé le 21/12/2026</b> · %s.</li>`\n  - page de fond : `<li><b>Corrigé le 21/12/2026</b> · %s.</li>`\n  Dans la ligne d’une page de fond, ne nomme que la page refaite qui lui sert de fond (une seule). Une page de correction à elle qui est aussi une page de fond prend la ligne de la page de fond.\n  Change seulement, dans les autres lignes, les mots qui décrivent l’ancienne disposition, sans retirer aucune règle citée.\n- Aucune marque de travail à l’écran, hors de la bande. Jamais « magasin » : « établissement ».\n- Chaque bouton et chaque lien gardent leur texte exact : les liens de la maquette cliquable les trouvent par ce texte (`W/lots/*liens*.json`, et `depart.libelle` des entrées de `W/lots/W*.json`).\n- Recapture ses quatre images : `cd EC && bash /tmp/claude-0/s/776445562285/scratchpad/dessin-1d/outils/cap-lot.sh ECH-%s <dossier> <noms sans .html>` (au plus 12 noms par appel). Aucune alerte « contraste », « TROP HAUTE » ni « texte coupé ». À 390, rien ne déborde et la page ne défile jamais de côté.\n- Regarde toi-même la capture claire 1280 de chaque page principale à côté de la capture du modèle : même disposition, même allure.\n"%(lot,lot,sp['corrige'],fondtxt(sp['fondref'] or 'refaite du même dossier',sp['fondregle']),lot))
    o('## Vérification\n')
    o("`W/travail/%s/verifier.py` lit la liste fermée ci-dessus (la sorte de chaque page et la source de chaque copie) et vérifie, pour chaque page :\n- page principale, de fond ou de correction : `<title>` identique à la copie `avant/` ; HTML avant la vue identique à `avant/`, bande mise à part ; bande : son premier `<li>` commence par `<b>Corrigé le 21/12/2026</b>`, elle a une ligne `<li>` de plus que celle de `avant/`, et chaque règle citée dans les autres lignes de `avant/` (`<fichier> l. <n>`) y est encore citée ; tous les nombres du texte de `avant/` hors de la bande (montants, numéros de pièce, dates, nombres) encore présents ; aucun « magasin » ni marque de travail hors de la bande ;\n- page de fond : l’élément de la fenêtre, du menu, de la cloche, de la palette ou du bandeau (trouvé par `html.parser` dans `avant/`) identique, octet pour octet ;\n- fenêtre redessinée : tout ce qui est hors de la fenêtre identique à `avant/` ;\n- copie : identique, octet pour octet, à sa source (`filecmp.cmp(…, shallow=False)`) ;\n- chaque `libelle` de `W/lots/*liens*.json` dont la `page` est cette page, et chaque `depart.libelle` de `W/lots/W*.json` dont `depart.chemin` est cette page, encore présent dans la page (tel quel ou échappé) ;\n- quatre images présentes, plus récentes que la page.\nIl doit finir par « 0 problème ». Rien d’autre ne passe : ce lot n’a pas de fichier `W/lots/%s.json` et ne passe pas la porte `porte-w20.py`.\n"%(lot,lot))
    o('## Fin du lot\n')
    o("- Si tu as ajouté des chiffres, ajoute à la fin de `EC/donnees-fixes-des-images.md` une section « %s · %s » qui les liste, page par page.\n- Écris la liste des fichiers changés (pages et images, chemins relatifs à `EC`, plus `donnees-fixes-des-images.md` s’il a changé) dans `W/travail/%s-a-commiter.txt`.\n- Dis dans ton compte rendu lesquelles de tes pages sont la page de départ d’une entrée d’un lot passé (`depart.chemin` dans `W/lots/W*.json`) : relancer la porte de ce lot dirait « page de départ changée », c’est attendu.\n"%(lot,sp['titre'],x))
    o('## Compte rendu\n')
    o("Court, en français simple : ce que tu as repris du modèle, ce que tu as gardé de la page modernisée, ce qu’une règle a retiré ou changé, les chiffres ajoutés, le résultat de `verifier.py`, les pages de départ des lots passés, ce que tu n’as pas pu faire.\n")
    open(os.path.join(BASE,'consignes-%s.md'%lot),'w',encoding='utf-8').write('\n'.join(out))
for lot in sorted(SPEC): ecrire(lot)
print('écrit',len(SPEC),'consignes')
