import sys
sys.path.insert(0,'/tmp/claude-0/s/776445562285/scratchpad/etude-w20/travail/W20a')
from lib import *
DEP='images-module-1d/images-module-15-E15.2-089-a-faire.html'
DOS='images-module-15'
NOM='N15.2-signature-lettre-mission-proprietaire-client-lec'
N17=lire('images-module-17/N17.7-lettre-de-mission-signature-du-client.html')
i=N17.find('<div class="fenetre__corps">'); a=N17.find('<div class="champ"><label class="champ__libelle" for="sig-nom">',i)
b=N17.find('</div><div class="fenetre__pied">',a)
FORM=N17[a:b]   # nom, qualité, case, code
ICO_PLUME='m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10'
PAPIER=('<article class="w20-papier" aria-label="Lettre de mission 2028">'
 '<div class="ent"><div><b>Cabinet Exemple</b>Expert-comptable · SIREN 009 900 119<br>Tableau de l’Ordre de Lyon</div><div style="text-align:right"><b>Lettre de mission 2028</b>Version 2</div></div>'
 '<h3>Le client</h3><p>SAS Atelier Morel · SIREN 001 122 332</p>'
 '<h3>Missions et ce qu’elles comprennent</h3><ul><li>Présentation des comptes annuels</li><li>Paie et DSN (7 bulletins)</li><li>Juridique annuel</li></ul>'
 '<h3>Droits et obligations de chacun</h3><p>Le client dépose ses pièces dans PILIQI et répond aux demandes du cabinet avant la date attendue ; le cabinet les traite et prévient le client de ce qui lui manque.</p>'
 '<h3>Règles professionnelles</h3><p>La mission s’exerce selon les règles professionnelles de l’Ordre des experts-comptables.</p>'
 '<h3>Mandat</h3><p>Le cabinet télétransmet les CA3 du client par le partenaire EDI de PILIQI, après l’accord du client pour chacune, avec le télérèglement que le client choisit. Les déclarations que le cabinet dépose hors de PILIQI y sont nommées.</p>'
 '<h3>Durée et renouvellement</h3><p>Année 2028, renouvelée par la présente lettre.</p>'
 '<h3>Honoraires</h3><p>Forfait de 890,00 € HT par mois (comptabilité, paie, juridique).</p>'
 '<h3>Paie</h3><p>Pour la paie, le cabinet agit comme sous-traitant du client, selon les clauses de l’article 28 du RGPD.</p>'
 '<div class="pied">Signée par le cabinet le 02/12/2027 à 16:20 par Claire D., expert-comptable, tableau de l’Ordre de Lyon, n° 14-0042871.</div></article>')
FEN=('<section class="fenetre fenetre--large w20-lecture" role="dialog" aria-modal="true" aria-labelledby="titre-fenetre">'
 '<div class="fenetre__tete"><span class="fenetre__icone">'+svg(ICO_PLUME,22)+'</span><div class="fenetre__titres"><h2 class="fenetre__titre" id="titre-fenetre">Lire et signer la lettre de mission 2028</h2><p class="fenetre__sous-titre">Cabinet Exemple · SIREN 009 900 119</p></div>'
 '<button type="button" class="bouton-fermer" aria-label="Fermer">'+svg(ICO_X,20)+'</button></div>'
 '<div class="fenetre__corps">'+PAPIER+FORM+'</div>'
 '<div class="fenetre__pied"><a class="bouton bouton--secondaire" href="#">'+svg(ICO_X,18)[:0]+'Poser une question au cabinet</a><a class="bouton bouton--secondaire" href="#">Annuler</a><a class="bouton bouton--principal" href="#">'+svg(ICO_PLUME,18)+'Signer la lettre</a></div></section>')
def faire():
    s=nouvelle(DEP,'À faire de Mon cabinet · signer la lettre de mission'); s=nettoie(s); s=marques(s); s=papier(s)
    s=bande(s,[nouveau('Signer la lettre de mission','la fenêtre qui s’ouvre depuis « Lire et signer » de « À faire » de « Mon cabinet », vue par J. Morel, propriétaire : la lettre se lit puis se signe, avec la double authentification (equipe-du-cabinet.md l. 69 ; comptes-et-equipe.md l. 98)')+'.',
      '<b>Ajout</b> · la lettre de mission lue dans la fenêtre : le cabinet, le client, chaque mission, les droits et obligations, les règles professionnelles de l’Ordre, le mandat, la durée, les honoraires et, pour la paie, les clauses de l’article 28 du RGPD (equipe-du-cabinet.md l. 67).',
      '<b>Ajout</b> · le propriétaire de la société la signe seul, dans « Mon cabinet », avec son nom et sa qualité tapés et le code de la double authentification (equipe-du-cabinet.md l. 69 ; connexion-et-securite.md l. 41).',
      '<b>Ajout</b> · la signature du cabinet est rappelée avec sa qualité : la lettre se signe d’abord pour le cabinet (equipe-du-cabinet.md l. 69).'])
    return empile(s,FEN)
if __name__=='__main__':
    print(ecrire(DOS,NOM,faire()))
    liens(NOM,('Fermer','depart'),('Annuler','depart'),('Poser une question au cabinet','17:F17.22-F15.6-098-poser-une-question'),('Signer la lettre','17:E17.2-mission-et-honoraires-lettre-signee-par-les-deux-cotes'),('J’ai lu la lettre de mission et je l’accepte au nom de SAS Atelier Morel.','affichage'))
