"""Modifie construire.py : étapes de la mise en place en parties, onglet « Comptabilité » vers la société."""
P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/cabinet/scripts/construire.py'
s = open(P, encoding='utf-8').read()


def rep(a, b):
    global s
    if s.count(a) != 1:
        raise SystemExit(f'motif trouvé {s.count(a)} fois : {a[:80]}')
    s = s.replace(a, b)


rep("""        if (n == 'R13.3-nouveau-dossier.html' or n.startswith('R9.4-') or n.startswith('F9.4-')
                or n.startswith('R13.3-inviter') or n == 'R24.1-inviter-sur-piliqi-qui-paie.html'):
            return 'cabinet/nouveau-dossier'""",
    """        if n == 'R13.3-nouveau-dossier.html' or n.startswith('F9.4-'):
            return 'cabinet/nouveau-dossier'
        if n.startswith('R9.4-identification-du-client'):
            return 'cabinet/identification-du-client'
        if n.startswith('R9.4-bilan-d-ouverture'):
            return 'cabinet/bilan-d-ouverture'
        if n.startswith('R13.3-inviter') or n == 'R24.1-inviter-sur-piliqi-qui-paie.html':
            return 'cabinet/inviter-le-client'""")
rep("""        return {'Contrôles': 'cabinet/controles', 'Écritures': 'cabinet/ecritures',
                'Comptabilité': 'cabinet/comptes'}[o]""",
    """        return {'Contrôles': 'cabinet/controles', 'Écritures': 'cabinet/ecritures',
                'Comptabilité': 'societe/ecritures'}[o]""")
rep("""        return {'Écritures': 'cabinet/ecritures', 'Comptes': 'cabinet/comptes',
                'Comptabilité': 'cabinet/comptes'}[o]""",
    """        return {'Écritures': 'cabinet/ecritures', 'Comptes': 'cabinet/comptes',
                'Comptabilité': 'societe/ecritures'}[o]""")
rep("""mettre({f'{CA}:44', f'{CA}:96'} | plage(CA, 47, 54), 'cabinet/nouveau-dossier')""",
    """mettre({f'{CA}:44', f'{CA}:96'} | plage(CA, 47, 54), 'cabinet/inviter-le-client')""")

debut = s.index("    dict(id='cabinet/nouveau-dossier'")
fin = s.index("    dict(id='cabinet/membres-et-equipes'")
s = s[:debut] + '''    dict(id='cabinet/nouveau-dossier', titre='Nouveau dossier',
         boutons=[menu('Nouveau dossier', PROPRIO),
                  onglet('Mise en place', 'Propriétaire du cabinet et équipe du dossier pendant sa mise en place, chacun selon son rôle')],
         description="Création d'un dossier par son SIREN (la société, la mission, l'équipe, ce que PILIQI paramètre seul), puis la page « Mise en place » qui suit ses étapes, mandats et accès compris.",
         paths=['app/Filament/Cabinet/Pages/NouveauDossier*', 'app/Filament/Cabinet/**/Dossier/MiseEnPlace*',
                'app/Domain/Cabinets/**/CreerUnDossier*', 'app/Domain/Production/**/MiseEnPlace*',
                'tests/Feature/Cabinets/NouveauDossier*', 'tests/Browser/Cabinet/NouveauDossier*', 'tests/Browser/Cabinet/MiseEnPlace*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, VERSIONS), lots=['L48', 'L53']),
    dict(id='cabinet/identification-du-client', titre='Identification du client',
         boutons=[{'libelle': 'Vérifier l’identité', 'sorte': 'étape', 'comptes': 'Signataire du dossier, responsable du dispositif anti-blanchiment et propriétaire du cabinet ; le chef de mission et le collaborateur comptable y déposent sans lire'}],
         description="Étape 1 de la mise en place : identification du client et de son bénéficiaire effectif, niveau de risque, vigilance anti-blanchiment du dossier, avant d'accepter la mission.",
         paths=['app/Filament/Cabinet/**/Dossier/Vigilance*', 'app/Domain/Cabinets/**/Vigilance*', 'database/migrations/*_vigilances_dossier*.php',
                'tests/Feature/Cabinets/Vigilance*', 'tests/Browser/Cabinet/Vigilance*'],
         communs=communs(EQUIPE, DOSSIERS, REPET), lots=['L47', 'L53']),
    dict(id='cabinet/bilan-d-ouverture', titre='Bilan d’ouverture',
         boutons=[{'libelle': 'Préparer le bilan d’ouverture', 'sorte': 'étape', 'comptes': 'Équipe du dossier selon son rôle ; validation par le chef de mission ou le signataire'}],
         description="Étape 3 de la mise en place : bilan d'ouverture du premier exercice tenu dans PILIQI, importé d'un FEC ou d'une balance, ou saisi, contrôlé puis validé.",
         paths=['app/Filament/Cabinet/**/Dossier/BilanDOuverture*', 'app/Domain/Production/**/BilanDOuverture*',
                'tests/Feature/Production/BilanDOuverture*', 'tests/Browser/Cabinet/BilanDOuverture*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET), lots=['L53']),
    dict(id='cabinet/inviter-le-client', titre='Inviter le client',
         boutons=[{'libelle': 'Inviter le client', 'sorte': 'étape', 'comptes': PROPRIO},
                  {'libelle': 'Inviter sur PILIQI', 'sorte': 'page hors menu', 'comptes': PROPRIO + ', depuis le dossier d’un client non lié'}],
         description="Étape 5 de la mise en place : invitation du client sur PILIQI par son SIREN et une adresse e-mail, établissements et activités choisis, ou demande de rattachement d'une société déjà inscrite, dans la limite de 50 par 24 heures.",
         paths=['app/Domain/Cabinets/**/Inviter*', 'app/Domain/Cabinets/**/Invitation*', 'app/Filament/Cabinet/**/Dossier/Inviter*',
                'app/Http/Controllers/*InvitationDuCabinet*', 'database/migrations/*_invitations_cabinet_table.php',
                'database/migrations/*_invitations_cabinet_etablissements_table.php',
                'tests/Feature/Cabinets/Invitation*', 'tests/Browser/Cabinet/InviterLeClient*'],
         communs=communs(EQUIPE, DOSSIERS, REPET, 'commun/isolation-espace-de-la-societe'), lots=['L48']),
''' + s[fin:]

rep("""         paths=['app/Filament/Cabinet/Pages/Dossiers*', 'app/Filament/Cabinet/Resources/Dossier*', 'app/Domain/Cabinets/**/*Invitation*',
                'app/Domain/Cabinets/**/*Lien*', 'app/Domain/Cabinets/Models/DossierCabinet.php', 'app/Policies/DossierCabinetPolicy.php',
                'database/migrations/*_dossiers_cabinet_table.php', 'database/migrations/*_invitations_cabinet_table.php',
                'database/migrations/*_liens_cabinet_table.php', 'tests/Feature/Cabinets/Dossiers*', 'tests/Browser/Cabinet/Dossiers*'],""",
    """         paths=['app/Filament/Cabinet/Pages/Dossiers*', 'app/Filament/Cabinet/Resources/Dossier*', 'app/Domain/Cabinets/**/RetirerUneInvitation*',
                'app/Domain/Cabinets/**/*Lien*', 'app/Domain/Cabinets/Models/DossierCabinet.php', 'app/Policies/DossierCabinetPolicy.php',
                'database/migrations/*_dossiers_cabinet_table.php', 'database/migrations/*_liens_cabinet_table.php',
                'tests/Feature/Cabinets/Dossiers*', 'tests/Browser/Cabinet/Dossiers*'],""")
rep("""         boutons=[onglet('Comptes', EQUIPE_DOSSIER),
                  onglet('Comptabilité', 'Équipe d’un dossier en « Tenue dans PILIQI », qui tient la comptabilité de la société dans son grand livre')],
         description="Comptes du dossier : grand livre, balance, clients et fournisseurs, lettrage, balance âgée et éditions ; en « Tenue dans PILIQI », l'onglet « Comptabilité » ouvre la comptabilité de la société.",
         paths=['app/Filament/Cabinet/**/Dossier/Comptes*', 'app/Filament/Cabinet/**/Dossier/Comptabilite*', 'app/Domain/Comptabilite/**/GrandLivre*',""",
    """         boutons=[onglet('Comptes', EQUIPE_DOSSIER)],
         description="Comptes du dossier tenu par le cabinet : grand livre, balance, clients et fournisseurs, lettrage, balance âgée et éditions.",
         paths=['app/Filament/Cabinet/**/Dossier/Comptes*', 'app/Domain/Comptabilite/**/GrandLivre*',""")
rep("""                'tests/Feature/Production/Comptes*', 'tests/Browser/Cabinet/Comptes*', 'tests/Browser/Cabinet/Comptabilite*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, VERSIONS), lots=['L54', 'L58', 'L59', 'L102']),""",
    """                'tests/Feature/Production/Comptes*', 'tests/Browser/Cabinet/Comptes*'],
         communs=communs(EQUIPE, DOSSIERS, COMPTA, REPET, VERSIONS), lots=['L54', 'L58', 'L59']),""")

debut = s.index("    {'bouton': 'Sous-onglets de « Comptabilité »")
fin = s.index("    {'bouton': 'Télécharger les documents")
s = s[:debut] + '''    {'bouton': 'Comptabilité (onglet du dossier en « Tenue dans PILIQI », espace du cabinet), et ses sous-onglets', 'partie': 'societe/ecritures',
     'raison': "En « Tenue dans PILIQI », le cabinet tient la comptabilité de la société dans son grand livre (cabinet-hors-des-etablissements.md:40, :44) : l'onglet « Comptabilité » remplace « Écritures » et « Comptes » et ouvre les pages de la société, « Écritures » d'abord, puis Grand livre, Balance, Lettrage, Immobilisations, Travaux d'inventaire, Clôture, Comptes annuels et liasse, Fichier des écritures, chacune partie de la société du même nom. Ses 12 écrans du cabinet (sous-onglet « Écritures » actif, et les états lien insuffisant, lien terminé, double authentification, exercice clos) vont à societe/ecritures, qui décrit la vue du cabinet et ses droits."},
''' + s[fin:]

rep("""for s in ('societe/charges', 'societe/tva'):""", """for s in ('societe/charges', 'societe/tva', 'societe/ecritures'):""")
rep("""    if not p['vient_de']:
        raise SystemExit(f"partie sans origine : {p['id']}")""",
    """    if not p['vient_de']:
        raise SystemExit(f"partie sans origine : {p['id']}")""")
open(P, 'w', encoding='utf-8').write(s)
print('ok')
