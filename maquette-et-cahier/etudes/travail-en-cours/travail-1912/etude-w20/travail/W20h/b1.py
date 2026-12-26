import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20h')
from lib import *
DOS='images-module-18'
MD='missions-du-cabinet.md'
def ligne(motif,n=0,f=MD): return lg(f,motif,n)

# ---------- E006 : aperçu du compte rendu d'une DSN
def e006():
    NOM='N18.2-apercu-compte-rendu-dsn-pdf'
    pap=('<article class="w20-papier" aria-label="Compte rendu de la DSN d’octobre 2027">'
     '<div class="ent"><div><b>SAS Atelier Morel</b>Employeur · SIREN 001 122 332</div><div style="text-align:right"><b>DSN d’octobre 2027</b>Compte rendu de dépôt</div></div>'
     '<h2>Compte rendu de la déclaration sociale nominative</h2><p><small>Fichier déposé : compte-rendu-dsn-2027-10.pdf</small></p>'
     '<table><tbody><tr><th>Mois principal déclaré</th><td>octobre 2027</td></tr><tr><th>Nature de la déclaration</th><td>DSN mensuelle</td></tr><tr><th>Date de dépôt</th><td>12/11/2027</td></tr><tr><th>Effectif déclaré</th><td>7 salariés</td></tr><tr><th>État</th><td>Déclaration déposée</td></tr></tbody></table>'
     '<div class="pied">Dépôt fait hors de PILIQI, noté le 12/11/2027 par Sarah V., gestionnaire de paie, au titre du mandat de Claire D., expert-comptable, signataire du dossier.</div></article>')
    fen=fen_lecture(ICO_DOC,'Compte rendu de la DSN d’octobre 2027','SAS Atelier Morel · déposée le 12/11/2027',pap)
    s=nouvelle('images-module-18/R18.2-paie-et-dsn-dsn-a-deposer.html','Compte rendu de DSN · aperçu')
    s=papier(s); s=empile(s,fen)
    l1=ligne('Chaque DSN d\'un mois')
    s=fin(s,[nouveau('Aperçu du compte rendu de DSN','la fenêtre de lecture qui s’ouvre depuis « Ouvrir le compte rendu » de « DSN des mois passés », au-dessus de « Paie et DSN » du dossier 0427 : le compte rendu en PDF de la DSN d’octobre 2027, déposée le 12/11/2027 (%s l. %d).'%(MD,l1)),
      '<b>Ajout</b> · le compte rendu est la pièce d’une DSN « déposée » : sa date de dépôt et son compte rendu en pièce (%s l. %d).'%(MD,l1),
      '<b>Ajout</b> · le dépôt noté « au titre du mandat » du signataire, dont le nom et la qualité s’enregistrent : « Noté le 12/11/2027 par Sarah V. … au titre du mandat de Claire D. » (%s l. %d).'%(MD,ligne('Un dépôt fait hors de PILIQI')),
      '<b>Ajout</b> · aucun numéro de sécurité sociale : PILIQI ne lit, n’extrait ni n’affiche jamais celui d’un salarié dans les pièces déposées (%s l. %d).'%(MD,ligne('ne lit, n\'extrait, n\'affiche'))])
    ecrire(DOS,NOM,s)
    liens(NOM,('Fermer','depart'))
    return NOM
if __name__=='__main__':
    print(e006())
