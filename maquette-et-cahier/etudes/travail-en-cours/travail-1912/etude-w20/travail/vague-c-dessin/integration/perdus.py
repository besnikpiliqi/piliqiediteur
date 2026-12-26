"""Version 24 : boutons dont la page visée en version 23 est retirée ou d'un autre compte, et décisions « même bouton »
reprises (Mon expert-comptable, refus d'une demande, versions des conditions générales)."""
import sys
exec(open('/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/vague-c-dessin/integration/retouches.py').read().split('apercu=[p')[0])
MENU='26:N26.2-menu-compte-ouvert-vu-paul-r-membre-cabinet'
RETRAIT='26b:N26.22-retrait-invitation-ou-demande-rattachement-envoy'
def pose_liste(table):
    def choisir(p,e,x,inv):
        d=table.get((p['page'],e['i']))
        if d is None: return None
        lib,cible,raison=d
        assert commun.norm(e['libelle']).startswith(lib),(p['page'],e['i'],e['libelle'],lib)
        return hors(cible,raison) if ':' in cible else page(cible,raison)
    return choisir
poser('1c',pose_liste({
 ('images-module-2b-P10-profil-expert-comptable-v2',14):('Changer le mot de passe','2b:P4-profil-mot-de-passe-v2','la fenêtre du mot de passe'),
 ('images-module-2b-P10-profil-expert-comptable-v2',17):('Télécharger mes données','2b:P16-profil-telecharger-mes-donnees','la fenêtre du téléchargement')}))
poser('24',pose_liste({('R24.1-dossiers-invitations-envoyees-qui-paie',36):('Retirer',RETRAIT,'la fenêtre de retrait')}))
poser('13',pose_liste({
 ('R13.3-inviter-limite-du-jour',34):('Refuser','26b:N16.10-refus-demande-lien-dr-k-apres','la demande est refusée'),
 ('E13.2-inviter-votre-expert-comptable',19):('Remplacer','E13.2-ajouter-une-personne','la fenêtre « Remplacer le comptable »'),
 ('E13.2-inviter-votre-expert-comptable',21):('Suspendre','N13.2-suspension-personne-expert-comptable-declare-con','la fenêtre de suspension'),
 ('E13.2-inviter-votre-expert-comptable',22):('Retirer','N13.2-retrait-personne-expert-comptable-declare-confir','la fenêtre de retrait'),
 ('E13.2-inviter-votre-expert-comptable',23):('Suspendre','N13.2-suspension-personne-expert-comptable-declare-con','la fenêtre de suspension'),
 ('E13.2-inviter-votre-expert-comptable',27):('Suspendre','N13.2-suspension-personne-expert-comptable-declare-con','la fenêtre de suspension'),
 ('E13.2-inviter-votre-expert-comptable',30):('Enregistrer','F13.19-code-avant-enregistrer-et-fin-du-lien','le code précède l’enregistrement')}))
poser('2b',pose_liste({
 ('N11-conditions-generales',20):('Télécharger (PDF)','N24.9-apercu-pdf-version-acceptee-conditions-generales','la version du 01/09/2027'),
 ('N11-conditions-generales',21):('Télécharger (PDF)','N2b-apercu-pdf-version-conditions-generales','l’aperçu d’une version')}))
# menus du compte d'un membre : ceux dont la page visée est retirée
for nn in ('2',):
    poser(nn,lambda p,e,x,inv: hors(MENU,'menu du compte d’un membre du cabinet') if (p['page'],e['i']) in
          {('P10-profil-expert-comptable',3),('D5-2fa-obligatoire',2)} or e['zone']=='entete' and e['libelle'].startswith('LG L. Garnier')
          and x.get('action')=='hors' else None)
# fenêtres retirées sans page du même compte : le geste reste sur place
def sur_place(table):
    def choisir(p,e,x,inv):
        if (p['page'],e['i']) in table:
            assert commun.norm(e['libelle']).startswith(table[(p['page'],e['i'])])
            return {'decision':'affichage','raison':'Vague C : aucune page de ce compte, le geste reste sur place'}
    return choisir
poser('1c',sur_place({('images-module-2b-P10-profil-expert-comptable-v2',14):'Changer le mot de passe',
                      ('images-module-2b-P10-profil-expert-comptable-v2',17):'Télécharger mes données'}))
poser('2',sur_place({('P10-profil-expert-comptable',18):'Changer le mot de passe'}))
poser('24',pose_liste({('N24.14-dossiers-invitation-en-attente',36):('Retirer',RETRAIT,'la fenêtre de retrait')}))
