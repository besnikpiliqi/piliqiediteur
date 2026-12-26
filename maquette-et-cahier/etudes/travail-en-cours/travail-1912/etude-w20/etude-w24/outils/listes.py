# Listes des pages de W24 par vue, avec leur classe ; vérifie l'existence, les copies 1d et les copies F*.
import os,json,re,filecmp,sys
EC='/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/en-cours/'
P='p'   # état principal
B='b'   # fenêtre ou menu, vue visible derrière : fond redessiné
L={
'va':[('14/R14.1-journal-achats',P),('14/R14.1-journal-clotures',P),('14/R14.1-journal-encaissements',P),
      ('23/R23.1-ventes-et-achats-clotures-paiement-en-ligne',P),('23/R23.1-ventes-et-achats-encaissements-paiement-en-ligne',P),
      ('14/R14.1-case-close',P),('14/R14.1-huit-cases-fermees',P),('14/R14.1-cabinet-non-verifie',P),('14/R14.1-societe-suspendue',P),
      ('14/R14.1-mois-par-mois-exercice',P),('26b/F26.22-R14.1-mois-par-mois',P),
      ('14/N14.1-ventes-et-achats-journaux',P),('14/N14.1-ventes-et-achats-mois-par-mois',P),('14/N14.1-ventes-et-achats-case-fermee',P),
      ('14/R14.1-export',B),('14/R14.1-zip-du-mois',B)],
'charges':[('14/R14.2-charges-assistante',P),('14/R14.2-charges-sans-report-du-credit',P),('14/R14.2-charges-sans-signataire',P),
      ('17/N17.12-modification-charge-formulaire-edition-apres',P),('14/R14.2-renvoyer-une-charge',B),('17/N17.12-modification-charge-formulaire-edition',B),
      ('17/F17.12-R14.2-charges-collaboratrice',P),('17/F17.12-R14.2-renvoyer-une-charge',B)],
'tva':[('17/R17.1-tva-preparee',P),('17/R17.1-tva-collaboratrice-prepare-sans-valider',P),('17/R17.1-tva-envoyee-pour-accord',P),('17/R17.1-tva-relance-envoyee',P),
      ('17/R17.1-tva-accord-donne',P),('17/R17.1-tva-teletransmise',P),('17/R17.1-tva-rejetee',P),('17/R17.1-tva-rejetee-apres-l-echeance',P),
      ('17/R17.1-tva-remplace-un-depot',P),('17/R17.1-tva-rectificative-a-la-baisse',P),('17/R17.1-tva-rectificative-apres-la-date-limite',P),
      ('17/R17.1-tva-sans-chef-de-mission',P),('17/R17.1-tva-sans-signataire',P),('17/R17.1-tva-lettre-de-mission-non-signee',P),('26b/F14.11a-R17.1-tva-preparee',P),
      ('17/R17.1-tva-dossier-non-lie',P),('17/R17.1-tva-noter-le-depot',B),('17/N17.1-tva-dossier-non-lie-apres-note-depot-ca3-etat-de',P),
      ('17/R17.1-tva-lien-partiel',P),('17/R17.1-tva-lien-termine',P),('26b/F26.22-R17.1-tva-lien-termine',P),('17/R17.1-tva-societe-suspendue',P),
      ('17/R17.1-tva-trimestrielle-marge-et-ventes-dans-l-union',P),('14/N14.4-tva-sur-la-marge-cabinet',P),('14/N14.4-ventes-dans-l-union-et-e-reporting-cabinet',P),
      ('14/N14.4-lien-sans-tous-les-etablissements',P),('14/N14.5-guichet-unique-oss-cabinet',P)],
'fiche':[('16/R16.2-fiche-chef-de-mission',P),('16/R16.2-fiche-collaboratrice',P),('18/F18.2-R16.2-fiche-chef-de-mission',P),('18/F18.2-R16.2-fiche-collaboratrice',P),
      ('26/F26.2-fiche-chef-de-mission-atelier-morel',P),('26/F26.2-fiche-collaboratrice-troc-multimedia',P),('26b/F14.11a-F26.2-fiche-chef-de-mission-atelier-morel',P),
      ('26b/F26.22-F26.2-fiche-collaboratrice-troc-multimedia',P),('26b/F26.22-R16.2-fiche-chef-de-mission',P),
      ('26/N26.2-cloche-ouverte-avec-sa-carte-vue-ines-b-membre-c',B),('26/N26.2-cloche-ouverte-avec-sa-carte-vue-paul-r-membre-c',B),
      ('26/N26.2-menu-compte-ouvert-vu-ines-b-membre-cabinet',B),('26/N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet',B),
      ('26/N26.2-palette-ctrl-k-ouverte-vue-ines-b-membre-cabinet',B),('26/N26.2-palette-ctrl-k-ouverte-vue-paul-r-membre-cabinet',B)],
'mission':[('17/R17.4-mission-chef-de-mission',P),('17/R17.4-mission-collaboratrice-son-temps',P),('17/R17.4-mission-lettre-non-signee',P),
      ('17/R17.4-mission-signataire-lettre-a-signer',P),('17/R17.4-mission-signee-hors-de-piliqi',P),('17/R17.4-mission-temps-au-dela-du-budget',P)],
'conseil':[('18/R18.1-conseil-et-is-estimation-preparee',P),('18/R18.1-conseil-et-is-estimation-remise',P),('18/R18.1-conseil-et-is-dispense-du-4e-acompte',P),
      ('18/R18.1-conseil-et-is-taux-normal-conditions-non-cochees',P),('18/R18.1-conseil-et-is-hotel-des-tilleuls-collaboratrice',P),('18/R18.1-conseil-et-is-dossier-non-lie',P),
      ('18/R18.1-onglets-societe-suspendue',P),('18/N18.1-notes-conseil-cours-modification',P),('18/N18.1-notes-conseil-cours-modification-apres',P)],
'paie':[('18/R18.2-paie-et-dsn-dsn-a-deposer',P),('18/R18.2-paie-et-dsn-dsn-deposee',P),('18/R18.2-paie-et-dsn-dsn-rejetee',P),('18/R18.2-paie-et-dsn-aucune-paie',P),
      ('18/R18.2-paie-et-dsn-proprietaire-sans-role',P),('18/R18.2-paie-et-dsn-etablissements-employeurs',P),('18/N18.2-dsn-teletransmise-piliqi-option-question-q18-2',P),
      ('18/Q18.2-dsn-qui-depose-option-a',P),('26b/F14.11a-R18.2-paie-et-dsn-dsn-a-deposer',P),('26b/F18.19-R18.2-paie-et-dsn-dsn-a-deposer',P),
      ('21/R21.2-222-paie-et-dsn-pieces-d-un-salarie',P),
      ('18/R18.2-paie-et-dsn-depot-remplace',B),('18/N18.2-apercu-compte-rendu-dsn-pdf',B),('18/N18.1-cabinet-deposer-les-pieces-de-paie',B),
      ('18/N18.1-cabinet-ecart-entre-le-brut-et-le-net',B),('18/N18.1-cabinet-le-depot-remplace-le-precedent',B),('26b/F26.22-N18.1-cabinet-le-depot-remplace-le-precedent',B),
      ('18/N18.2-cabinet-noter-le-depot-de-la-dsn',B),('18/N18.2-cabinet-dsn-rejetee',B),('18/N18.2-cabinet-dossier-sans-signataire',B),('18/N18.4-cabinet-demander-les-variables-du-mois',B),
      ('21/R21.2-222-paie-et-dsn-pieces-d-un-salarie-pret',B),('21/N21.11-pieces-d-un-salarie-expire-cabinet',B),('21/N21.11-pieces-d-un-salarie-inconnu-cabinet',B),
      ('21/N21.11-pieces-d-un-salarie-preparation-cabinet',B),('21/N21.11-pieces-d-un-salarie-saisie-cabinet',B)],
'juridique':[('18/R18.3-juridique-comptes-approuves',P),('18/R18.3-juridique-comptes-a-approuver',P),('18/R18.3-juridique-associe-unique-dirigeant',P),('18/R18.3-juridique-delai-passe',P),
      ('18/R18.3-juridique-fenetre-formalite',B),('18/R18.3-juridique-fenetre-programmer',B),('18/N18.3-apercu-document-juridique-depose-recepisse-depot',B),
      ('18/N18.3-cabinet-deposer-une-decision-et-noter-une-distribution',B),('18/N18.3-cabinet-noter-le-paiement-et-la-2777',B)],
'accueil':[('13/R13.1-accueil-proprietaire',P),('13/R13.1-accueil-proprietaire-etapes-depliees',P),('13/R13.1-accueil-cabinet-non-actif',P),('13/R13.1-accueil-cabinet-suspendu',P),
      ('13/R13.1-accueil-sans-dossier',P),('13/R13.2-accueil-chef-de-mission',P),('13/R13.2-accueil-assistante-paie',P),('13/R13.2-accueil-membre-sans-role',P),
      ('13/N13.3-page-accueil-vue-ib-ines-b',P),('15/R15.2-a-faire-du-cabinet',P),('24/R24.2-accueil-du-cabinet-espace-du-cabinet',P),('24/R24.2-accueil-du-cabinet-menu-et-a-faire',P),
      ('18/F18.2-R13.1-accueil-proprietaire',P),('18/F18.2-R13.2-accueil-chef-de-mission',P),('18/F18.2-R13.2-accueil-assistante-paie',P),('18/F18.2-R15.2-a-faire-du-cabinet',P),
      ('26b/F26.22-R13.1-accueil-proprietaire',P),('26b/F26.22-R13.2-accueil-chef-de-mission',P),
      ('13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont-apres',P),('18/N18.2-revue-annuelle-vigilance-dossier-apres',P),('26b/N26.22-noter-date-fin-relation-avec-client-apres',P),
      ('26b/N26.22-revue-annuelle-vigilance-dossier-apres',P),
      ('13/N13.1-fenetre-noter-date-fin-relation-avec-client-dont',B),('18/N18.2-revue-annuelle-vigilance-dossier',B),('26/N26.1-revue-annuelle-vigilance-dossier-cabinet',B),
      ('26b/N26.22-noter-date-fin-relation-avec-client',B),('26b/N26.22-revue-annuelle-vigilance-dossier',B),('24/N24.2-fenetre-changer-moyen-paiement-cabinet-exemple',B),
      ('21/R21.1-menu-du-cabinet-donnees-personnelles',B),('22/R22.1-menu-du-cabinet-api-et-webhooks',B),('25/R25.2-menu-du-cabinet-assistance-de-piliqi',B),
      ('26/N26.2-maintenance-bandeau-cabinet',B),('26/N26.3-trop-de-demandes-cabinet',B),('26/N26.4-connexion-cabinet-perdue',B),
      ('26/R26.1-menu-du-compte-du-cabinet-informations-legales',B),('26/R26.1-menu-du-compte-du-cabinet-ouvert',B),
      ('26/R26.2-carte-de-notification-cabinet-ouverture-de-session',B),('26/R26.2-carte-de-notification-cabinet-trois-cartes',B),('26/R26.2-carte-de-notification-cabinet-une-carte',B)],
'equipe':[('13/R13.4-equipes-des-dossiers',P),('26b/F26.22-R13.4-equipes-des-dossiers',P),('13/N13.2-equipe-du-dossier',B),('13/N13.2-equipe-du-dossier-deja-un-signataire',B),
      ('13/N13.2-equipe-du-dossier-qualite-perdue',B),('26b/F26.22-N13.2-equipe-du-dossier',B)],
'telecharger':[('14/R14.4-telecharger-les-documents',P),('14/R14.4-clients-du-membre',P),('14/R14.4-aucun-dossier',P),('14/R14.4-telechargement-pret-et-expire',P),('26b/F26.22-R14.4-clients-du-membre',P)],
'journal':[('16/R16.7-journal-des-dossiers-proprietaire',P),('16/R16.7-journal-des-dossiers-membre',P),('16/R16.7-journal-des-dossiers-periode-vide',P),
      ('16/N16.1-journal-dossiers-vu-ib-ines-b',P),('16/N16.3-journal-dossiers-vu-sv-sarah-v',P),('26b/F26.22-R16.7-journal-des-dossiers-membre',P)],
'nouveau':[('13/R13.3-nouveau-dossier',P)],
}
def chemin(x):
    d,n=x.split('/',1); return f'images-module-{d}/{n}.html'
def copie1d(x):
    d,n=x.split('/',1); return f'images-module-1d/images-module-{d}-{n}.html'
def original(x):
    d,n=x.split('/',1)
    m=re.match(r'^(F[0-9.]+[a-z]?)-(.*)$',n)
    if not m: return None
    rest=m.group(2)
    for dd in os.listdir(EC):
        if dd.startswith('images-module-') and os.path.exists(EC+dd+'/'+rest+'.html') and dd!='images-module-1d' and dd!='images-module-'+d:
            return dd+'/'+rest+'.html'
    return None
if __name__=='__main__':
    tot=0; res={}
    for v,lst in L.items():
        print('##',v,len(lst))
        res[v]=[]
        for x,c in lst:
            p=chemin(x); e=os.path.exists(EC+p)
            c1=copie1d(x); e1=os.path.exists(EC+c1)
            id1=e1 and filecmp.cmp(EC+p,EC+c1,shallow=False)
            o=original(x); ido=bool(o) and filecmp.cmp(EC+p,EC+o,shallow=False)
            res[v].append(dict(page=p,classe=c,existe=e,copie1d=c1 if e1 else None,copie1d_identique=id1,original=o,identique_original=ido))
            if not e or e1 or o: print('  ',p,'existe' if e else 'ABSENTE', ('1d '+('identique' if id1 else 'DIFFÉRENTE')) if e1 else '', ('orig '+o+(' identique' if ido else ' différente')) if o else '')
            tot+=1+(1 if e1 else 0)
    json.dump(res,open(os.path.dirname(os.path.abspath(__file__))+'/listes.json','w'),ensure_ascii=False,indent=1)
    print('total pages avec copies 1d',tot)
