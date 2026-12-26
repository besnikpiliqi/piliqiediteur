import os,re,json,sys,unicodedata
B='/tmp/claude-0/s/776445562285/scratchpad'
C=B+'/maquette/maquette-et-cahier/cahier'
P=B+'/plan-parties'
OUT=B+'/etude-w20/travail/W29-proprietaire-vend/releve-cahier-et-plan.md'
def norm(s):
    s=unicodedata.normalize('NFC',s)
    for a,b in (('\u00a0',' '),('\u202f',' '),('\u2011','-'),('\u2019',"'")): s=s.replace(a,b)
    return s
cache={}
def lines(p):
    if p not in cache: cache[p]=open(p,encoding='utf-8').read().split('\n')
    return cache[p]
KEY=re.compile(r"moi-même ici|proprietaire_vend|ProprietaireSansVente|propriétaire qui (a coché|vend|ne vend)|propriétaire[^.|]{0,90}(ne vend|sans « Je|sans vendre|où (il a|sa case))|sauf celui de vendre|nom du propriétaire|P\+|sa case|il a coché|avec la case vente|vente au propriétaire",re.I)
def extrait(p,n,w=55):
    s=norm(lines(p)[n-1]).strip()
    m=KEY.search(s)
    if m: a,b=max(0,m.start()-w),min(len(s),m.end()+w)
    else: a,b=0,min(len(s),2*w+20)
    t=s[a:b].replace('|','\\|').replace('\t',' ')
    return ('… ' if a else '')+t+(' …' if b<len(s) else '')
def table(cols,rows):
    o=['| '+' | '.join(cols)+' |','|'+'---|'*len(cols)]
    o+=['| '+' | '.join(str(x) for x in r)+' |' for r in rows]
    return '\n'.join(o)

# ---------------- cahier actif ----------------
c2='2-base-de-donnees/'
c8='8-reprise-du-code-existant/'
A=[]  # (fichier, ligne, changement, lot)
def a(f,n,ch,lot): A.append((f,n,ch,lot))
a('3-realisation.md',178,"Retirer « du propriétaire » de la liste des refus ; restent : compte d'un cabinet chez un client, compte non autorisé à vendre.","L21")
a('4-a-faire-verifier-par-un-professionnel.md',9810,"Retirer « le propriétaire seulement là où il a coché … » : le propriétaire est autorisé d'office (l'API reste refusée).","—")
a('4-a-faire-verifier-par-un-professionnel.md',10257,"Lien de paiement : retirer la condition sur le propriétaire ; « tout compte autorisé à encaisser, le propriétaire compris ».","L82")
f='5-plan-de-construction.md'
a(f,28,"Remplacer « le propriétaire vend lui-même dans les établissements où il coche … » par « le propriétaire vend par défaut dans chaque établissement ; il coche les autorisations des autres membres » (décision de l'éditeur du 22/12).","1.2")
a(f,345,"Retirer `proprietaire_vend` des ajouts à `etablissements` (L12 ne le code plus).","L03, L09, L11, L12")
a(f,461,"Vérification de l'isolation : retirer le contrôle « aucune vente au nom du propriétaire hors d'un établissement coché » ; garder « ni au nom d'un compte d'un cabinet ou d'un expert-comptable chez un client ».","L03")
a(f,476,"Retirer `proprietaire_vend` et sa contrainte de la migration d'`etablissements`.","L03")
a(f,615,"« le propriétaire qui vend s'y connecte à chaque fois » : le propriétaire vend toujours ; écrire « le propriétaire s'y connecte à chaque fois » (la règle « Se souvenir de moi » ne change pas).","L07")
a(f,722,"Dans la liste des écrans de la page du lien, retirer « « Je vends moi-même ici » » (étape « Votre vente » à retirer de l'écran : L2).","L09")
a(f,820,"Supprimer toute la puce : case, mot de passe redemandé, décochage caisse fermée, journaux, ses tests (case cochée par un administrateur, sans mot de passe, caisse ouverte). La remplacer par : le propriétaire vend d'office dans chaque établissement, neuf compris ; sa liste d'étapes reste celle déjà prévue. Tests : voir partie 4.","L12")
a(f,823,"Marque levée « la case … dans 023 et 061 » : la retirer ; l'écran `B-cocher-je-vends` disparaît, 023 et 061 perdent la carte.","L12")
a(f,1145,"Registre signé et journal : retirer le refus de l'inscription au nom du propriétaire ; garder cabinet et expert-comptable chez un client.","L20")
a(f,1179,"Policy : retirer le refus du propriétaire hors des établissements cochés ; garder le refus d'un compte d'un cabinet chez un client et de l'expert-comptable ; les quatre autorisations de vente restent pour les autres membres.","L21 (proposé : L04)")
a(f,1180,"Gardes en base : retirer « aucune vente au nom du propriétaire … pas cochée » ; garder les autres gardes de la puce.","L21")
a(f,1201,"Test « refusée au propriétaire sans la case (permise avec) » : devient « permise au propriétaire, dans chaque établissement, sans aucune autorisation ».","L21")
a(f,1206,"Vérification de l'isolation : le contrôle ne porte plus que sur les comptes d'un cabinet et de l'expert-comptable chez un client.","L21")
a(f,1213,"Test : « le propriétaire vend dans chaque établissement, ses ventes à son nom ; le cabinet facture dans son propre établissement ».","L21")
a(f,1251,"Garde d'encaissement : retirer « au nom du propriétaire sans sa case » ; garder le compte d'un cabinet chez un client.","L22")
a(f,1330,"Le propriétaire a d'office sa caisse personnelle (entreprise), ouverte dans un seul établissement à la fois ; retirer « qui a coché ». Test : il encaisse dans chaque établissement sans rien cocher ; `achats-et-stock.md` : il vend sans stock partout.","L24")
a(f,1563,"Test du tableau de bord : « le propriétaire n'a les ventes qu'à surveiller » devient « le propriétaire a les siennes à faire et celles de l'équipe à surveiller ».","L29")
a(f,1568,"« les ventes du propriétaire qui vend » : « les ventes du propriétaire » comptent au tableau « Vendeurs ».","L29")
a(f,1715,"Société fictive : retirer « dans un établissement où il a coché … et pas dans un autre » ; le propriétaire vend dans tous ; garder un administrateur sans vente et un autorisé.","CT1")
a(f,3088,"Démonstration : « le propriétaire qui vend » : tout propriétaire vend ; aucun écran de la case ; `demonstration.md` à réécrire sans elle.","L88")
a(f,3123,"Tableau de couverture de `CLAUDE.md` § 20 : reprendre le titre de la nouvelle règle.","L04")
a(f,3472,"Couverture de `caisse-et-clotures.md` § 3 : reprendre le nouveau titre (« Le propriétaire a une caisse personnelle … »).","L24")
a(f,5342,"Question close : retirer la subordonnée « quand la base refuse tout encaissement au nom du propriétaire hors … » (ce refus n'existe plus).","L82")
a(f,5353,"« propriétaire qui vend (L07, L12, L20, L21, L22, L24, L29) » : noter que la case est retirée ; L12 n'a plus de case à coder.","—")
a(f,5415,"Titre de l'étude close « … et propriétaire qui vend (Q1) » : garder le titre, ajouter que le choix B est remplacé par la décision du 22/12.","—")
a(f,5420,"« choix B : il coche … » : remplacer par la décision (le propriétaire vend par défaut ; il coche les autorisations des autres).","—")
a(f,5433,"Ligne « Propriétaire qui vend, choix B » : retitrer ; retirer L12 pour la case (il garde l'équipe).","—")
a(c2+'0-controle-verifier-isolation.md',362,"« jamais le propriétaire, un compte d'un cabinet ni un expert-comptable » : le propriétaire passe dans les comptes permis (d'office, tout établissement de sa société) ; les deux autres restent refusés ; retirer « À revoir après l'étude … (le propriétaire qui vend) ».","L21")
a(c2+'0-index.md',5,"Retirer « « Je vends moi-même ici », » de la liste des décisions du 8 décembre.","—")
a(c2+'0-index.md',71,"Ligne `etablissements` : retirer « et « Je vends moi-même ici » » (même texte que `etablissements.md`).","L03")
a(c2+'autorisations_jetons_api.md',47,"Retirer « le propriétaire seulement là où il a coché … » (table retirée par le plan, API refusée : la ligne suit quand même la décision).","—")
a(c2+'etablissements.md',8,"« Ce qui change » : retirer « et « Je vends moi-même ici » ».","L03")
a(c2+'etablissements.md',15,"« État » : même retrait.","L03")
a(c2+'etablissements.md',42,"**Colonne `proprietaire_vend` retirée** (ligne du tableau supprimée).","L03")
a(c2+'etablissements.md',111,"Garde `etablissements_ferme_en_lecture_seule` : retirer l'exception « décocher « Je vends moi-même ici » » (restent `motif_fermeture` à cession, `siret_libere_le`, `updated_at`).","L03")
a(c2+'etablissements.md',121,"Supprimer la puce entière (refus en base, décochage caisse fermée, décochage à la transmission).","L03")
a(c2+'factures.md',90,"`garde_vente_factures` refuse le compte d'un cabinet chez un client et l'expert-comptable déclaré seulement ; supprimer « le propriétaire … à revoir ». Dans l'établissement d'un cabinet, son propriétaire et les membres à qui il coche « Facturer » passent.","L21")
a(c2+'liens_paiement.md',67,"Retirer la parenthèse « le propriétaire seulement là où il a coché … ».","L82")
a(c2+'partie-01-socle.md',9,"Ligne `etablissements` : retirer « et « Je vends moi-même ici » ».","L03")
a(c2+'referentiel_autorisations_etablissement.md',89,"« le propriétaire les exerce seulement où il a coché … » devient « le propriétaire les a d'office dans chaque établissement » ; « jamais précochées pour un administrateur » reste. Dans un cabinet : `facture.create`, `facture.emettre`, `paiement.creer` (« Facturer »), sans `stock.vendre_sans_stock`.","L04")
a(c2+'referentiel_autorisations_etablissement.md',92,"Ancien propriétaire devenu administrateur « sauf celles de vente » : à garder (les autres membres n'ont la vente que cochée) ; voir point P1.","L04, L12")
a(c8+'0-liste-de-reference.txt',0,'','')
a(c8+'app-domain-autres.md',46,"`ControleDesDroits` : L04 retire le refus au propriétaire ; garde le refus des comptes d'un cabinet et de l'expert-comptable dans un établissement d'un client.","L04")
a(c8+'app-domain-caisse-charges-tableau.md',13,"`CodeEvenement` : retirer « et de la case « Je vends moi-même ici » » (aucun code d'événement pour elle).","L20")
a(c8+'app-domain-facturation.md',19,"`EmettreFactureAction` : retirer « refuse l'émission au nom du propriétaire … » (L21 : « rien d'autre »).","L21")
a(c8+'app-domain-facturation.md',23,"`EnregistrerPaiementAction` : retirer « refuse l'encaissement au nom du propriétaire … ».","L22")
a(c8+'app-domain-facturation.md',24,"`EnregistrerVenteCaisseAction` : retirer le refus du propriétaire ; garder cabinet et expert-comptable.","L24")
a(c8+'app-domain-tenancy.md',24,"`CreerEtablissementAction` : retirer `proprietaire_vend` de ce que L11 ajoute.","L11")
a(c8+'app-domain-tenancy.md',96,"`VerificationDeLIsolation` : retirer « contrôle des ventes et encaissements du propriétaire … » ; si contrôle gardé, seulement cabinet et expert-comptable chez un client.","L03, L21")
a(c8+'app-domain-tenancy.md',122,"Modèle `Etablissement` : retirer `proprietaire_vend` (L11, L12).","L11, L12")
a(c8+'app-domain-tenancy.md',200,"`GardesDesTypesDActivite` : retirer « et de `proprietaire_vend` » des gardes de L11.","L11")
a(c8+'app-filament.md',18,"Page « Caisse » : retirer « le propriétaire n'y vend que là où … est cochée » ; il y vend d'office.","L24")
for n,quoi in ((61,"`EquipeDeLEtablissementResource`"),(62,"`EditMembreDeLEtablissement`"),(63,"`ListEquipeDeLEtablissement`")):
    a(c8+'app-filament.md',n,quoi+" : retirer « avec la case « Je vends moi-même ici » (TA, partie 7.1) » ; l'écran 023/061 se code sans la carte.","L12")
for n,quoi in ((170,"`EtablissementResource`"),(171,"`CreerEtablissement`"),(172,"`ListEtablissements`"),(173,"`ModifierEtablissement`")):
    a(c8+'app-filament.md',n,quoi+" : retirer « et « Je vends moi-même ici » » (étape « Votre vente » retirée).","L11")
a(c8+'database.md',37,"Migration d'`etablissements` : retirer « et « Je vends moi-même ici » » (colonne jamais créée).","L03")
a(c8+'tests-feature-1.md',42,"`GestesToujoursRefusesTest` : la description « tous les droits sauf celui de vendre » et le commentaire du test changent ; L04 n'est plus « rien d'autre ».","L01, L04")
a(c8+'tests-feature-1.md',51,"`ProprietaireSansVenteConcurrenceTest` : ne suit plus « même changement » ; voir partie 4 (courses réécrites sur l'ancien propriétaire ; fichier renommé, p. ex. `VenteEtTransmissionConcurrenceTest`).","L12 (proposé : L04)")
a(c8+'tests-feature-1.md',52,"`ProprietaireSansVenteTest` : remplacer « ses refus deviennent ceux d'un établissement non coché » par le tri méthode par méthode de la partie 4 (fichier renommé, p. ex. `VenteDuProprietaireTest`).","L12 (proposé : L04)")
a(c8+'tests-feature-2.md',225,"`VenteSansStockTest` : « le propriétaire, qui ne vend jamais, ne l'y a pas » s'inverse (il l'a d'office) ; la ligne n'est plus « rien d'autre ».","L21")
f='9-site-public/idees-des-pages.md'
a(f,216,"Retirer « ; le propriétaire ne vend que là où il coche … » (contenu 42 du site public).","L110")
a(f,217,"Retirer la citation source de `comptes-et-equipe.md` « ne vend que dans les établissements où il a coché ».","L110")
a('9-site-public/idees-des-pages.json',521,"Même retrait dans « texte ».","L110")
a('9-site-public/idees-des-pages.json',522,"Même retrait dans « source » (régénérer le .json ou le .md, selon celui qui fait foi).","L110")
# liste de reference : sans changement
A=[x for x in A if x[1]!=0]
liste_ref=[(c8+'0-liste-de-reference.txt',1609),(c8+'0-liste-de-reference.txt',1610)]

# ---------------- plan : decoupage et sortie ----------------
S=[]
def s(f,n,ch): S.append((f,n,ch))
acc="Note d'accès : remplacer « propriétaire seulement là où il a coché « Je vends moi-même ici » » par « propriétaire (d'office) » ; le reste inchangé."
for n in (109,406,526,624,1095): s('decoupage/etablissement.json',n,acc)
s('decoupage/etablissement.json',3576,"Retirer l'écran `B-cocher-je-vends.html` de la partie « Équipe de l'établissement ».")
f='sortie/etablissement/factures.md'
s(f,31,"Accès : « le propriétaire (d'office) » ; retirer les deux noms de la case ; dans un cabinet : propriétaire d'office, membre avec « Facturer ».")
s(f,60,"Retirer « (propriétaire : « Je vends moi-même ici ») » des gardes.")
s(f,101,"Colonne P : « oui ».")
s(f,102,"Colonne P : « avec la case vente » devient « oui ».")
s(f,103,"Colonne P : « oui ».")
s(f,105,"Colonne P : « oui ».")
s(f,109,"« facturent le propriétaire (d'office) et le membre à qui il coche « Facturer » ».")
s(f,116,"`EmettreFactureAction` : retirer « refus de l'émission du propriétaire sans … » des adaptations de L21 (au contraire, lever le refus existant).")
s(f,140,"Test cabinet : « propriétaire sans la case refusé » devient « propriétaire permis d'office » ; « membre sans puis avec « Facturer » » reste.")
f='sortie/etablissement/factures.donnees.md'
s(f,38,"`garde_auteur_de_l_etablissement` : ne refuse plus que l'expert-comptable déclaré (et le compte d'un cabinet chez un client) ; retirer le propriétaire sans la case.")
s(f,124,"`factures_garde_emission` : retirer le refus du propriétaire et la parenthèse sur la colonne (elle la place dans `affectations`, `cahier/2` dans `etablissements` : les deux disparaissent).")
s(f,144,"Test SQL : retirer « propriétaire sans « Je vends moi-même ici » » des cas refusés ; l'ajouter aux cas permis.")
f='sortie/etablissement/factures.donnees-3.md'
s(f,34,"Colonnes lues d'`affectations` : retirer « « Je vends moi-même ici » ».")
s(f,187,"Point ouvert : retirer « colonne de la case … d'`affectations` : à nommer » (le reste du point demeure).")
s('sortie/etablissement/factures.ecrans.md',28,"Clé « vente » : « du propriétaire seulement là où … est cochée » devient « du propriétaire d'office ».")
f='sortie/etablissement/tableau-de-bord.md'
s(f,40,"Écrans E11.1 et N9.8 : retirer « propriétaire sans la case » et « propriétaire qui ne vend pas » (N9.8 devient le cas d'un propriétaire qui vend).")
s(f,77,"Ligne « Propriétaire » seule (retirer « avec « Je vends moi-même ici » »).")
s(f,78,"Supprimer la ligne « Propriétaire sans cette case ».")
s(f,84,"Cabinet : « Nouvelle facture » pour le propriétaire (d'office) ou le membre avec « Facturer ».")
s(f,90,"Légende : « P : propriétaire » (P+ et P− disparaissent).")
s(f,92,"En-tête : une seule colonne P ; retirer la colonne P− des lignes 93 à 108.")
s(f,98,"N2 « Caisse » : P = oui.")
s(f,99,"N3 « Nouvelle facture » : P = oui.")
s(f,107,"N13 : P = garde du geste visé (plus de « vente refusée (point ouvert 21) »).")
s(f,128,"Tests : retirer « propriétaire sans la case : ni « Caisse »… » ; ajouter : le propriétaire a ces raccourcis et ces « À faire » sans rien cocher.")
s(f,176,"**Point ouvert 21 clos** par la décision : N9.8 et E11.1 sont justes (« Nouvelle facture », « Émettre », « Facturer » au propriétaire).")
s('sortie/etablissement/tableau-de-bord.donnees.md',20,"Retirer « ni « Caisse » ni « Nouvelle facture » au propriétaire sans la case ».")
s('sortie/etablissement/tableau-de-bord.donnees.md',81,"Colonnes lues : retirer « « Je vends moi-même ici » ».")
f='sortie/etablissement/tableau-de-bord.ecrans.md'
s(f,85,"États d'E11.1 : retirer « sans « Je vends moi-même ici » ».")
s(f,87,"Supprimer l'écart : la page du propriétaire avec « Émettre » et « Facturer » est juste (point ouvert 21 clos).")
s(f,126,"« Qui le voit : propriétaire qui ne vend pas » : « propriétaire » (l'image reste juste si elle ne montre aucune case).")
f='sortie/etablissement/tableau-de-bord.ecrans-2.md'
s(f,328,"N9.8 : « Qui le voit : propriétaire » ; « Caisse » lui est ouverte : image à revoir (dessinée « sans Caisse »).")
s(f,329,"« Nouvelle facture » est juste : retirer la justification par la case ; l'écart ne porte plus que sur « Caisse » à ajouter (point ouvert 21 clos).")

# ---------------- plan : derives ----------------
DER=[]
for fn in ('donnees/lignes-regles.tsv','donnees/regles-par-partie.tsv'):
    for n in (206,481,573,1033,1034,1035,1036,1055,1093,1104,1364,1855,2438,3313,3484,3734,3814,3830,3850):
        col=lines(P+'/'+fn)[n-1].split('\t')
        DER.append((fn,n,col[0]))
for n in (4951,5268,5396,5498,6005): DER.append(('donnees/parties.json',n,"note d'accès copiée de `decoupage/etablissement.json`"))
DER.append(('donnees/ecrans-par-partie.tsv',1496,'écran B-cocher-je-vends'))
for n,w in ((15696,"« ce_qui_change » d'`etablissements`"),(15861,'colonne `proprietaire_vend`'),(15865,'rôle de la colonne')): DER.append(('donnees/tables.json',n,w))
pat=re.compile(r"moi-même ici|je[-_ ]vends|je facture moi|proprietaire_vend",re.I)
jl=[]
for i,l in enumerate(lines(P+'/donnees/donnees-par-ecran.jsonl'),1):
    if pat.search(norm(l)):
        d=json.loads(l); jl.append((i,(d.get('chemin') or d.get('ecran') or '').replace('en-cours/','').replace('.html','')))
ej={}
for fn in ('donnees/parties/acces/inscription.ecrans.json','donnees/parties/etablissement/equipe-de-l-etablissement.ecrans.json','donnees/parties/societe/comptes.ecrans.json','donnees/parties/societe/etablissements.ecrans.json'):
    ej[fn]=[i for i,l in enumerate(lines(P+'/'+fn),1) if pat.search(norm(l))]
n_der=len(DER)+len(jl)+sum(len(v) for v in ej.values())

n_cah=len(A); n_plan=len(S); total=n_cah+n_plan+n_der

# ---------------- comptes rendus (sans changement) ----------------
CR={'sortie/etablissement/factures.relecture.json':[54,56],'sortie/etablissement/factures.relecture.md':[57,101,103,157],'sortie/etablissement/factures.corrections.md':[24],
 'sortie/etablissement/tableau-de-bord.relecture.json':[53,54,56,128,134],'sortie/etablissement/tableau-de-bord.relecture.md':[32,52,97,99,101,155,159],'sortie/etablissement/tableau-de-bord.corrections.md':[23,32]}
n_cr=sum(len(v) for v in CR.values())

# ---------------- geles ----------------
G1=re.compile(r"moi.{1,3}même ici|proprietaire_vend|proprietaire\.vend|je[-_ ](vends|facture)[-_ ]moi|je-vends|ProprietaireSansVente|propriétaire[^.|;]{0,140}(ne vend|ne factur|n'encaisse|sans (la )?vente|sans vendre|ne peut (pas )?(vendre|facturer|encaisser))|sauf celui de vendre|propriétaire qui (ne )?vend",re.I)
gel=[]
for d,_,fs in os.walk(C):
    for x in sorted(fs):
        p=os.path.join(d,x); r=os.path.relpath(p,C)
        if not r.startswith(('6-','7-')): continue
        ls=[i for i,l in enumerate(lines(p),1) if G1.search(norm(l))]
        if ls: gel.append((r,ls))
gel.sort()
n_gel=sum(len(l) for _,l in gel)

o=[]
w=o.append
w("# W29 · Le propriétaire vend par défaut : relevé dans le cahier et le plan\n")
w("Décision relevée : la case « Je vends moi-même ici » / « Je facture moi-même ici » disparaît pour toutes les sociétés ; le propriétaire vend (facture, encaisse) d'office dans chaque établissement de sa société ; c'est lui qui coche les autorisations des autres membres ; un cabinet facture ses honoraires comme le font les experts-comptables. Rien n'est modifié ailleurs que dans ce fichier.\n")
w("Chemins : cahier = `"+C+"/` ; plan = `"+P+"/`.\n")
w("## 0. Comptes\n")
w("Une mention = une ligne d'un fichier.\n")
w(table(['Ensemble','Mentions à traiter'],[['Cahier actif (1, 2, 3, 4, 5, 8, 9)',n_cah],['Plan : découpage et fichiers des parties d\'essai (`sortie/`)',n_plan],['Plan : données dérivées (à régénérer, pas à éditer)',n_der],['**Total**','**%d**'%total]]))
w("\nDans le cahier actif, une ligne est à garder telle quelle (`referentiel_autorisations_etablissement.md:92`, point P1) : elle reste comptée.")
w("\nÀ part, sans changement proposé : cahiers 6 et 7 gelés, %d lignes (partie 7) ; comptes rendus de relecture de `sortie/`, %d lignes ; `%s0-liste-de-reference.txt` lignes 1609 et 1610 (liste des fichiers existants). Le code existant (partie 3) n'est pas compté.\n"%(n_gel,n_cr,c8))
w("Aucune mention dans `1-cahier-des-charges.md` ni dans `CONSIGNES.md`.\n")

w("## 1. Ce qui change partout\n")
w("""- **Colonne retirée** : `etablissements.proprietaire_vend` (jamais créée : le code existant ne l'a pas), sa contrainte et l'exception « décocher » de `etablissements_ferme_en_lecture_seule`.
- **Geste retiré** : case, saisie du mot de passe, décochage caisse fermée, route `equipe/je-vends-moi-meme-ici` et messages `confirmation.etablissement.proprietaire_vend.*` (noms fixés par le cahier 7), entrées des journaux, étape « Votre vente » (page du lien, création et fiche d'un établissement), carte et fenêtre de « Équipe de l'établissement », carte « À faire » après la transmission.
- **Refus retiré** : le propriétaire n'est plus refusé nulle part (droits, actions, gardes `garde_vente_*`, registre signé, vérification de l'isolation). Les gardes restent pour l'expert-comptable déclaré, le compte d'un cabinet chez un client et le membre non autorisé.
- **Autorisations** : aucune n'est retirée. `facture.create`, `facture.emettre`, `paiement.creer`, `stock.vendre_sans_stock` restent à cocher pour les autres membres ; le propriétaire les a d'office. Pas de cinquième clé à créer ni à supprimer.
- **Caisse** : hors cabinet, le propriétaire a d'office sa caisse personnelle, ouverte dans un seul établissement à la fois. La transmission attend toujours la fermeture de ses caisses ; seul le décochage disparaît.
- **Cabinet** : le propriétaire facture d'office (« Facturer »), sans ticket, bon d'avoir, vente sans stock ni caisse ; les membres avec « Facturer » coché.
- **Lot (proposition)** : lever les refus dans un seul lot, L04 (droits), avec la garde en base et ses tests : le code existant refuse le propriétaire à la fois dans les droits et en base ; lever l'un sans l'autre laisse l'application et la base contraires, et la CI rouge. Aujourd'hui le cahier les répartit entre L04, L12, L21, L22 et L24 (colonne « Lot » ci-dessous : lot écrit dans le cahier, au titre du lot pour le cahier 5 et dans la ligne pour le cahier 8 ; pour les autres chapitres, lot qui code la table ou la page, donné en repère).
""")

w("## 2. Cahier actif (%d)\n"%n_cah)
groups={}
for fi,n,ch,lot in A: groups.setdefault(fi,[]).append((n,ch,lot))
for fi,rows in groups.items():
    w("### `%s` (%d)\n"%(fi,len(rows)))
    w(table(['Ligne','Texte','Ce qui doit changer','Lot'],[[n,extrait(C+'/'+fi,n),ch,lot] for n,ch,lot in rows]))
    w("")

w("## 3. Code existant : ce que le cahier 8 ne dit pas encore\n")
w("""Relevé en lecture seule dans `/home/user/piliqiediteur/`. Le code existant refuse **toujours** la vente au propriétaire (la case n'y existe pas) : plusieurs lignes de `cahier/8` notées « rien d'autre : il suit déjà la maquette et les règles » deviennent fausses. Elles ne contiennent aucune des formules cherchées ; elles sont donc en plus des comptes de la partie 0. Recherche par motifs : la CI dira s'il reste un test qui suppose le refus sans l'écrire.
""")
w("### 3.1 Code à changer\n")
code=[
['`app/Domain/Authorization/PermissionRegistry.php` (l. 21-22, 399, 407, 522)','`duProprietaire()` retire `deVente()` : le propriétaire reçoit tout ce que son type ouvre ; `deVente()` reste (cases des membres). Attention : voir point P1','`app-domain-autres.md:49` (L04, « ajoute » seulement)'],
['`app/Models/User.php` (l. 52, 835, 956, 985)','droits du propriétaire et tenue d\'une caisse','`app-http-console-et-autres.md:149` (L04)'],
['`app/Domain/Facturation/Support/GardesDeLaVente.php` (l. 13-14, 51, et `auteurQuiNeVendPas`)','retirer le rôle propriétaire de la garde ; récrire `MESSAGE` ; dans un cabinet, son propriétaire et ses membres avec « Facturer » doivent passer (la garde refuse aujourd\'hui par le seul rôle) ; l\'exception du brouillon d\'un administrateur devenu propriétaire perd son objet','`app-domain-facturation.md:165` (L21, « rien d\'autre »)'],
['`app/Domain/Tenancy/Actions/AccepterLaTransmissionDeLaProprieteAction.php` (l. 63, 165)','écrit les cases de l\'ancien propriétaire avec `duProprietaire()` : écrire explicitement « tout sauf `deVente()` », sinon il garde la vente sans que personne la coche','`app-domain-tenancy.md:7` (L12, « rien d\'autre »)'],
['`app/Filament/Societe/Pages/AccepterLaTransmission.php:72`','retirer « sauf celui de vendre » du texte affiché','`app-filament.md:153` (L12)'],
['`app/Policies/ClotureCaissePersonnellePolicy.php:19`','le propriétaire a une caisse (hors cabinet)','`app-http-console-et-autres.md:155` (L24, « rien d\'autre »)'],
['Commentaires seuls : `ControleDesDroits.php:36`, `RoleSociete.php:12-13`, `EmettreLaFactureRectificativeAction.php:31-33`, `RegulariserUneExonerationNonProuveeAction.php:41`, `ClotureCaissePersonnelle.php:21`, `CocheLesAutorisationsDeMagasin.php:24`, `FicheDuMembre.php:264`, migrations `factures` (l. 12) et `paiements` (l. 22)','réécrire le commentaire là où il dit que le propriétaire ne vend pas (le relire : certains ne font que nommer `deVente()`)','lignes de chaque fichier dans `cahier/8`'],
]
w(table(['Fichier','Ce qui change','Ligne du cahier 8'],code))
w("\n### 3.2 Tests existants à changer (hors les deux fichiers de la partie 4)\n")
T=[
('Refus du propriétaire à inverser ou à retirer (assertions)',[
 'tests/Feature/Authorization/AutorisationsDesRolesTest.php','tests/Feature/Authorization/AutorisationsSelonLeTypeTest.php','tests/Feature/CaisseSecurisee/FonctionsDeGardeTest.php',
 'tests/Feature/Facturation/ExonerationNonProuveeTest.php','tests/Feature/Facturation/RegularisationDUneFactureTest.php','tests/Feature/Facturation/FermerSaCaisseActionTest.php',
 'tests/Feature/Societe/TransfererProprieteTest.php','tests/Feature/Societe/CreerEtablissementActionTest.php','tests/Feature/Stock/VenteSansStockTest.php',
 'tests/Browser/Parcours/RegularisationEtRelancesTest.php','tests/Browser/inventaire-des-actions.php','tests/Unit/matrice-des-decisions.php']),
('Montage ou commentaire « le propriétaire ne vend pas » : à relire (l\'assertion peut rester, un écran du propriétaire montre désormais les gestes de vente)',[
 'tests/Feature/Authorization/ActionsHorsEcranTest.php','tests/Feature/Authorization/ControleDesDroitsTest.php','tests/Feature/Authorization/DevisPolicyTest.php','tests/Feature/Authorization/GestesToujoursRefusesTest.php',
 'tests/Feature/Facturation/BordereauDetaxeTest.php','tests/Feature/Facturation/EmettreEtEncaisserTest.php','tests/Feature/Facturation/FacturePolicyTest.php','tests/Feature/Facturation/PreuvesOperationTest.php','tests/Feature/Facturation/RemisesEtPrixTest.php',
 'tests/Feature/Filament/AFaireDuMagasinTest.php','tests/Feature/Filament/ActionsForgeesTest.php','tests/Feature/Filament/EReportingResourceTest.php','tests/Feature/Filament/EnregistrementFiscalResourceTest.php','tests/Feature/Filament/FacturesAEncaisserTest.php','tests/Feature/Filament/FacturesApercuWidgetTest.php','tests/Feature/Filament/FicheDUneFactureTest.php',
 'tests/Feature/Societe/FacturesAEncaisserDeLaSocieteTest.php','tests/Feature/Societe/FermerEtRouvrirMagasinConcurrenceTest.php','tests/Feature/Societe/MagasinResourceTest.php','tests/Feature/Societe/PorteDeValidationTest.php',
 'tests/Feature/Tenancy/IsolationDesSocietesTest.php','tests/Feature/Tenancy/MagasinEnLectureSeuleTest.php','tests/Feature/Tenancy/TracabiliteDesVentesTest.php',
 'tests/Browser/Parcours/ExonerationNonProuveeTest.php']),
('À garder (la règle ne change pas pour ces comptes) ; vérifier seulement l\'appel à `duProprietaire()` ou le message de la garde',[
 'tests/Feature/Cabinets/AccesDeLExpertComptableTest.php','tests/Feature/Cabinets/AccesDuCollaborateurChezLeClientTest.php','tests/Feature/Cabinets/AutorisationsDuCabinetTest.php','tests/Feature/Charges/DroitsSurLesChargesTest.php',
 'tests/Feature/Societe/AdministrateursTest.php','tests/Feature/Societe/AutorisationsDesMembresTest.php','tests/Feature/Societe/ChangementDeRoleTest.php','tests/Feature/Tenancy/TracabiliteDesVentesConcurrenceTest.php','tests/Browser/TestCaseDuNavigateur.php','tests/Browser/Parcours/EmettreEtEncaisserTest.php','tests/Browser/Parcours/AntillesUnSeulTerritoireTest.php']),
]
rows8={}
import glob
for fp in glob.glob(C+'/'+c8+'*.md'):
    for i,l in enumerate(lines(fp),1):
        m=re.match(r"\| `([^`]+)` \| \w+ \| (L\d+) \|",l)
        if m:
            lots=re.findall(r"· (L\d+) : ([^·|]*)",l)
            rows8[m.group(1)]=(os.path.basename(fp),i,lots[-1] if lots else (m.group(2),''))
for titre,fs in T:
    w("**%s.**\n"%titre)
    r=[]
    for x in fs:
        k=rows8.get(x)
        if k: r.append(['`%s`'%x,'`%s:%d`'%(k[0],k[1]),k[2][0]+(' « rien d\'autre »' if k[2][1].startswith("rien d'autre") else '')])
        else: r.append(['`%s`'%x,'aucune ligne','—'])
    w(table(['Test','Ligne du cahier 8','Lot'],r)); w("")
w("La liste du deuxième et du troisième groupe vient des commentaires et des appels : chaque fichier se relit au lot, sans présumer de ses assertions.\n")

w("## 4. `ProprietaireSansVente*` : tri méthode par méthode (code existant)\n")
w("Ces changements viennent de la décision de l'éditeur, pas d'un test qui échoue : la règle 4 du protocole les permet parce que la règle métier change.\n")
w(table(['Méthode de `tests/Feature/Authorization/ProprietaireSansVenteTest.php`','Sort'],[
['`test_le_proprietaire_n_a_aucune_autorisation_de_vente_dans_aucun_de_ses_magasins`','Inverser : il les a toutes dans chacun (le refus d\'un établissement non vérifié reste celui de l\'établissement)'],
['`…_n_ouvre_pas_la_caisse_et_n_a_pas_de_caisse_personnelle`','Inverser : il ouvre la caisse et a la sienne ; cas cabinet : ni l\'une ni l\'autre'],
['`…_ne_voit_aucun_bouton_de_vente_a_l_ecran`','Inverser, et le geste en navigateur'],
['`…_ne_vend_pas_par_livewire`','Inverser'],
['`…_ne_vend_pas_par_l_action_appelee_directement`','Inverser'],
['`test_une_demande_fabriquee_au_nom_du_proprietaire_est_refusee`','Remplacer par la même demande forgée jouée par un compte sans la vente (administrateur non coché), toujours refusée'],
['`…_garde_la_consultation_la_cloture_du_jour_la_fermeture_d_une_caisse_la_contre_passation_et_l_envoi`','Garder'],
['`…_contre_passe_un_paiement_mais_n_enregistre_pas_le_bon_paiement`','Inverser : il enregistre le bon paiement'],
['`…_n_utilise_pas_un_bon_d_avoir_sur_un_ticket_impaye`','Inverser : il l\'utilise'],
['`…_fait_les_avoirs_et_les_devis`','Garder'],
['`…_note_une_preuve_d_exoneration_et_un_bordereau_de_detaxe`','Garder'],
['`…_coche_les_autorisations_de_vente_d_un_vendeur_et_d_un_administrateur`','Garder (c\'est la seconde moitié de la décision)'],
['`test_la_base_refuse_une_vente_ou_un_encaissement_signe_au_nom_du_proprietaire`','Inverser : la base accepte ; le même refus se teste au nom de l\'expert-comptable et d\'un compte d\'un cabinet chez un client'],
['`test_la_base_refuse_une_facture_ou_un_paiement_au_nom_du_proprietaire_mais_pas_sa_contre_passation_ni_son_avoir`','Inverser, même report des refus'],
['`test_chaque_autorisation_du_registre_est_classee_vente_ou_hors_vente`','Garder le classement ; la dernière égalité devient « toutes sauf `charges.valider` »'],
]))
w("")
w(table(['Méthode de `ProprietaireSansVenteConcurrenceTest.php`','Sort'],[
['`test_une_vente_et_la_transmission_de_la_propriete_au_vendeur_simultanees_ne_signent_jamais_une_vente_du_proprietaire`','La prémisse tombe (le nouveau propriétaire vend). Réécrire la course sur l\'**ancien** propriétaire, qui perd la vente à la transmission : sa vente passe avant, ou est refusée après, jamais pendant'],
['`test_une_vente_ecrite_en_base_pendant_la_transmission_a_son_auteur_l_attend_puis_est_refusee`','La base ne refuse plus le propriétaire et ne garde pas un administrateur non coché : la transmission n\'est plus un cas de refus en base. Le verrou FOR SHARE de la garde reste à tester avec un rôle qu\'elle refuse ; à concevoir au lot'],
]))
w("\nAjouter aussi, à chaque lot concerné (protocole, point 3) : propriétaire vend dans un établissement neuf sans rien cocher ; isolation (jamais dans une autre société) ; une seule caisse ouverte à la fois pour lui ; après transmission, le nouveau vend, l'ancien non tant qu'il n'est pas coché ; cabinet : propriétaire facture, membre sans puis avec « Facturer », jamais chez un client ; en navigateur.\n")

w("## 5. Plan `plan-parties/`\n")
w("### 5.1 Découpage et fichiers des parties d'essai (%d)\n"%n_plan)
g={}
for fi,n,ch in S: g.setdefault(fi,[]).append((n,ch))
for fi,rows in g.items():
    w("#### `%s` (%d)\n"%(fi,len(rows)))
    w(table(['Ligne','Texte','Ce qui doit changer'],[[n,extrait(P+'/'+fi,n),ch] for n,ch in rows])); w("")
w("""`parties/` est l'assemblage de `sortie/` (`outils/assembler.py` y recopie les règles) : ne rien y éditer, réassembler après correction. `donnees/tables-par-partie.tsv`, `decoupage/autres.json`, `societe.json`, `cabinet.json` et `sortie/societe/charges*` : aucune mention. `factures.ecrans.md:35` et les écrans « avec les autorisations de vente » restent justes. Aucun `*.regles.json` de `sortie/` ne cite une ligne de la case.

Rappel : les fichiers de `sortie/` changent vite (passe de corrections en cours) : reprendre les numéros par la recherche avant d'éditer (dernier passage : 22/12, après le partage de `tableau-de-bord.ecrans.md` en deux fichiers).
""")
w("### 5.2 Données dérivées (%d) : corriger la source, puis régénérer\n"%n_der)
w("""| Fichier dérivé | Source à corriger | Outil |
|---|---|---|
| `donnees/lignes-regles.tsv`, `regles-par-partie.tsv` | `.claude/rules/` | `outils/lignes.py`, `outils/appliquer_decoupage.py` |
| `donnees/parties.json`, `ecrans-par-partie.tsv` | `decoupage/etablissement.json` | `outils/appliquer_decoupage.py` |
| `donnees/tables.json` | `cahier/2-base-de-donnees/etablissements.md` | `outils/tables.py` |
| `donnees/donnees-par-ecran.jsonl`, `donnees/parties/*.ecrans.json` | pages de la maquette | `outils/donnees_ecrans.py`, `outils/fiche_ecrans.py` |

Attention : `appliquer_decoupage.py` range chaque ligne par son numéro (`fichier.md:ligne`) : retirer une ligne de règle décale les suivantes, donc les `ids` des découpages et des `*.regles.json`.
""")
w("Lignes des règles copiées (identiques dans `lignes-regles.tsv` et `regles-par-partie.tsv`, 19 lignes chacun) :\n")
r=[[n,'`%s`'%i] for f_,n,i in DER if f_=='donnees/lignes-regles.tsv']
w(table(['Ligne du .tsv','Règle copiée'],r))
w("\nNon comptées, car la règle ne change pas : ligne 1039 (`comptes-et-equipe.md:38`, l'administrateur ne vend que si on le lui coche) et la ligne de `comptes-et-equipe.md:107` (ancien propriétaire, point P1).\n")
w("- `donnees/parties.json` : lignes 4951, 5268, 5396, 5498, 6005 (notes d'accès).\n- `donnees/ecrans-par-partie.tsv` : ligne 1496 (écran `B-cocher-je-vends`, à retirer).\n- `donnees/tables.json` : lignes 15696 (« ce_qui_change »), 15861 et 15865 (colonne `proprietaire_vend`, à retirer).\n")
w("`donnees/donnees-par-ecran.jsonl` (%d lignes, une par page de la maquette) :\n"%len(jl))
w(table(['Ligne','Page'],[[i,'`%s`'%c] for i,c in jl]))
w("")
w("`donnees/parties/*.ecrans.json` (%d lignes) :\n"%sum(len(v) for v in ej.values()))
w(table(['Fichier','Lignes','Écrans'],[['`%s`'%k,', '.join(map(str,v)),e] for (k,v),e in zip(ej.items(),['L2 (page du lien)','B, C1, C2, N1, N1.3','T3 (transmission acceptée : carte « Cochez … »)','A (création, fiche), C3, E24.5, N9.12'])]))
w("""
Écrans de la maquette à retirer (ils n'existent que pour la case, vérifié dans les pages) : `B-cocher-je-vends`, `C1-refus-caisse-ouverte`, `C2-refus-mot-de-passe` (`images-module-1/`). Les autres pages de la liste restent, sans la carte ou l'étape. Le dessin de la maquette est hors de ce relevé.

Copies de travail et étude précédente, non comptées : `donnees/parties-etude/`, `decoupage/avant-critique/`, `decoupage/societe-travail/`, `outils-autres/essai/`, `travail*/` (dont les essais SQL `essai-factures.sql`, qui posent `etablissements.proprietaire_vend` : à ne pas reprendre dans la phase des tables).
""")
w("### 5.3 Comptes rendus de relecture (sans changement, %d)\n"%n_cr)
w(table(['Fichier','Lignes'],[['`%s`'%k,', '.join(map(str,v))] for k,v in CR.items()]))
w("\nDeux d'entre eux ont fixé le texte actuel des parties (R07 du tableau de bord, F07 des factures) : la passe de corrections en cours ne doit pas le remettre.\n")

w("## 6. Cahiers 6 et 7, gelés (%d lignes, relevées sans proposition de changement)\n"%n_gel)
w(table(['Fichier','Nombre','Lignes'],[['`%s`'%f_,len(l),', '.join(map(str,l))] for f_,l in gel]))

w("\n## 7. Facturation du cabinet : où le cahier et le plan la décrivent (information, non comptée)\n")
w("""Ces textes ne nomment pas la case ; ils servent à l'étude « comme les experts-comptables ». Les lignes des parties d'essai qui la nomment pour le cabinet sont comptées en 5.1.

- `1-cahier-des-charges.md:1015` et `:1025` (E-M17-03, EF-M17-05) : forfait, abonnement mensuel, temps passé, proposés depuis la lettre de mission signée dans « Honoraires à facturer » ; facture ordinaire de l'établissement de facturation.
- `5-plan-de-construction.md:2604-2615` (L69), `:2613`, `:349`, `:4571` ; `:2135` (L46).
- `2-base-de-donnees/` : `honoraires_a_facturer.md`, `honoraires_dossier.md:41`, `lettres_mission.md`, `temps_passes.md`, `dossiers_cabinet.md:41`, `etablissements.md:122`, `0-index.md:363`.
""")
w("## 8. Points à soumettre ou à surveiller\n")
w("""- **P1. Ancien propriétaire après une transmission.** Aujourd'hui : administrateur avec tout sauf la vente (`referentiel_autorisations_etablissement.md:92`, `comptes-et-equipe.md:38` et `:107`). La décision n'en dit rien ; la lecture cohérente est de le garder : il est alors un « autre membre », et le nouveau propriétaire coche. Piège dans le code : l'action de transmission écrit ses cases avec `duProprietaire()`, qui contiendrait désormais la vente.
- **P2. Qui coche.** La décision dit « lui coche les autorisations pour les autres membres » : lue comme confirmant le rôle du propriétaire, sans retirer les délégations existantes (responsable ou administrateur autorisé qui cochent, jamais au-delà des leurs). Rien n'a été relevé à changer là.
- **P3. Cabinet et garde en base.** La garde existante refuse le rôle propriétaire et le rôle de membre du cabinet : elle doit les laisser facturer dans l'établissement de **leur** cabinet, jamais chez un client (L46, L47, L69). Ni `factures.md:90` ni les fichiers d'essai ne disent encore la seconde condition pour un membre.
- **P4. Caisse d'office.** Tout propriétaire d'entreprise a désormais une caisse personnelle dès qu'il encaisse : les rappels « une caisse à la fois », clôture du jour et transmission s'appliquent à lui.
- **P5. Point ouvert 21 du tableau de bord** : clos par la décision (N9.8, E11.1 justes pour « Nouvelle facture »).
- **P6. Tableaux de couverture du cahier 5** (§ 4.1) : les rangs « § » des sections de `comptes-et-equipe.md`, `caisse-et-clotures.md` et `CLAUDE.md` bougent quand les règles changent ; à relever de nouveau.
""")
w("## 9. Lignes trouvées par la recherche et écartées (faux positifs)\n")
w("""- « autorisations de vente » ou « hors vente » sans lien avec la case : `4-…:1090`, `:1215`, `:2123` ; `5-…:4550` ; `users.md:23`, `:31` ; `notifications.md:49` ; `paiements.md:50`, `:54` ; `enregistrements_fiscaux.md:51` et `factures.md:89` (noms de gardes, qui restent) ; `9-…/idees-des-pages.md:614`, `.json:1728`.
- « propriétaire » proche de « vendre » ou de « facture » sans la règle : `0-index.md:54` (nom d'une étude close) ; `4-…:10451` ; `5-…:539`, `:817`, `:2135`, `:2753` ; `app-domain-tenancy.md:82` ; `tests-feature-1.md:25` ; `tests-feature-2.md:109`, `:250` ; `9-…/pages-legales.md:306`.
- Listes de comptes (« propriétaire, administrateur, responsable, vendeur… ») : `decoupage/autres.json` ; `decoupage/etablissement.json:12`, `:65`, `:354`, `:689`, `:1190`, `:1260`, `:1528` ; `societe.json:612` ; `CONSIGNES.md:77` ; `sortie/societe/charges*` ; `sortie/etablissement/tableau-de-bord.md:21`, `:83` ; `factures.donnees.md:113` ; `sortie/etablissement/factures.md:96` (légende du tableau) ; `tableau-de-bord.relecture.md:57` ; `tableau-de-bord.donnees.md:123` ; `tableau-de-bord.ecrans-2.md:266`.
- Code existant : « ne vend pas » d'un établissement ou d'une société (`MessagesDuCreditDeTva`, `ContexteDeVente`, `RouvrirMagasinAction`, `Magasin`, migration `magasins`, `EReportingDesParticuliersTest`, `EcransSelonLeTypeTest`, `UnProduitUneLigneTest`, `TerritoireDuMagasinTest`, `FermerEtRouvrirMagasinTest`), `FactureNeSePasSupprimeTest` (nom de test), semis retiré par L01.
""")
open(OUT,'w',encoding='utf-8').write('\n'.join(o))
print(OUT,'cahier',n_cah,'plan',n_plan,'derives',n_der,'total',total,'gel',n_gel,'cr',n_cr,len(jl),{k:len(v) for k,v in ej.items()})
# controle de couverture
sys.path.insert(0,B+'/etude-w20/travail/W29-proprietaire-vend')
sys.dont_write_bytecode=True
from cherche import scan
got={(x[0],x[1]) for x in A}
for d,_,fs in os.walk(C):
    for x in fs:
        p=os.path.join(d,x); r=os.path.relpath(p,C)
        if r.startswith(('6-','7-')): continue
        miss=[i for i,ks,*_ in scan(p) if (r,i) not in got]
        if miss: print('NON RETENU cahier',r,miss)
got={(x[0],x[1]) for x in S}|{(k,n) for k,v in CR.items() for n in v}
for x in ['CONSIGNES.md']+['decoupage/%s.json'%y for y in ('autres','cabinet','etablissement','societe')]+[os.path.relpath(os.path.join(d,f_),P) for d,_,fs in os.walk(P+'/sortie') for f_ in fs]:
    miss=[i for i,ks,*_ in scan(P+'/'+x) if (x,i) not in got]
    if miss and not x.endswith('autres.json'): print('NON RETENU plan',x,miss)
