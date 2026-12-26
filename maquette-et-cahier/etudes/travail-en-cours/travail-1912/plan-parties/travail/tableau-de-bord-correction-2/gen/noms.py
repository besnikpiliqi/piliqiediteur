S = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties/sortie/etablissement/tableau-de-bord.noms.tsv'
P = 'etablissement/tableau-de-bord'
src = 'etablissement/tableau-de-bord (tableau-de-bord.md, section 4)'
noms = [
 # fournis
 ('TableDeTotaux', 'contrat', "contrat d'une table de totaux d'établissement (ou de la société, vitesse-et-tables-de-totaux.md:18) : table(), cle(), ajouter(cle, montants) dans la transaction du geste par INSERT … ON CONFLICT … DO UPDATE depuis les montants enregistrés, lirePeriode(portee, debut, fin)", P, 'L91', 'fixé', src + ' ; vitesse-et-tables-de-totaux.md:17-19'),
 ('RegistreDesTotaux', 'registre', "liste des classes TableDeTotaux, de leurs documents sources et de la requête qui recompte un jour ; lue par app:verifier-totaux et app:verifier-isolation ; n'écrit rien (l'écriture d'un total est TableDeTotaux::ajouter, appelée par l'action du geste)", P, 'L91', 'fixé', src + ' ; etablissement/factures (son point 17 : écrivain)'),
 ('EtatDesTotaux', 'lecture', "etat(portee, table) : dernière reprise refaite dans les 30 jours (écart, date) et échec en cours, d'après reprises_totaux ou reprises_totaux_societe ; message de 30 jours, « Contrôle échoué » et refus du téléchargement", P, 'L91', 'fixé', src + ' ; vitesse-et-tables-de-totaux.md:19'),
 ('CompteursDesListes', 'composant', "composant de liste : tuiles qui suivent la période, onglet actif, pied « de 1 à 25 sur N », total ; une requête de compte par compteur sur les index de la liste, jamais en chargeant les lignes", P, 'L92', 'fixé', src + ' ; ecrans.md, « Compteurs d’une liste »'),
 ('SourceDeLAFaire', 'contrat', "contrat d'une source de l'« À faire » : entrees(compte, etablissement) rend, lues par l'index de la source dans la portée de la session, l'urgence, la date, le libellé, le nombre, la cible (fiche ou liste filtrée exacte) et le geste ; chaque partie qui tient des données d'une entrée l'implémente", P, 'L29', 'fixé', src + ' ; tableau-de-bord.md:16-24'),
 # pris
 ('TvaDeLaPeriode', 'lecture', "nom à confirmer : TVA collectée moins déductible d'une période, filtrable par établissement (point ouvert 6)", 'societe/tva', 'L35', 'demandé', src + ' ; tableau-de-bord.md:85'),
 ('totaux_ventes_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/factures', 'L21', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:22'),
 ('totaux_ventes_taux_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/factures', 'L21', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:24'),
 ('totaux_produits_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/factures', 'L21', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:27'),
 ('totaux_clients_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/factures', 'L21', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:27'),
 ('totaux_encaissements_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/paiements', 'L22', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:26'),
 ('totaux_a_encaisser', 'table de totaux', "lecture des lignes non soldées par l'index partiel demandé (Index à demander)", 'etablissement/paiements', 'L22', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:34'),
 ('totaux_achats_jour', 'table de totaux', "lecture de période par son lecteur (TableDeTotaux)", 'etablissement/factures-d-achat', 'L17', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:28'),
 ('totaux_stock_jour', 'table de totaux', "dernière ligne au plus tard un jour ; lignes d'une période", 'etablissement/produits', 'L17', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:30'),
 ('totaux_avoirs_ouverts', 'table de totaux', "lecture des bons non soldés par l'index partiel demandé", 'etablissement/avoirs', 'L23', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:35'),
 ('PreferencesDuTableauDeBord', 'action', "nom à confirmer : enregistre en arrière-plan les réglages d'un compte pour un écran ('societe' ou 'etablissement'), valeur inconnue refusée (W1)", 'societe/tableau-de-bord', 'L29', 'demandé', src + ' ; tableau-de-bord.md:88'),
 ('AnonymiserLesFiches', 'action', "nom à confirmer : anonymise les fiches cochées, relues dans l'établissement actif, refus d'une fiche qui a une facture due, un devis en cours ou un brouillon ; jeton unique, journal d'audit (W2)", 'etablissement/clients', '', 'demandé', src + ' ; catalogue.md:33-34'),
 ('FichesAAnonymiser', 'lecture', "nom à confirmer : particuliers inactifs depuis 3 ans, page de 50, avec le nombre de leurs documents (N4.6)", 'etablissement/clients', '', 'demandé', src + ' ; catalogue.md:33'),
 ('DernieresVentes', 'lecture', "nom à confirmer : six derniers documents émis de l'établissement, ou d'un vendeur", 'etablissement/factures', 'L21', 'demandé', src + ' ; tableau-de-bord.md:30'),
 ('FacturesAEncaisser', 'lecture', "nom à confirmer : cinq premières factures à encaisser par échéance, de l'établissement ou d'un vendeur", 'etablissement/factures', 'L22', 'demandé', src + ' ; tableau-de-bord.md:34-36'),
 ('PreuvesEtVisasASuivre', 'lecture', "nom à confirmer : états de preuve à fournir ou incomplets et bordereaux dont le visa approche (N7.5)", 'etablissement/factures', 'L29', 'demandé', src + ' ; territoires-et-ventes-hors-de-france.md:97'),
 ('StockASurveiller', 'lecture', "nom à confirmer : compte sous le seuil et en rupture, cinq produits les plus bas", 'etablissement/produits', 'L17', 'demandé', src + ' ; tableau-de-bord.md:31'),
 ('CaissesOuvertes', 'lecture', "nom à confirmer : pour chaque vendeur affecté, dernier relevé et vente ou encaissement postérieur (point ouvert 9)", 'etablissement/les-caisses', 'L24', 'demandé', src + ' ; caisse-et-clotures.md:84'),
 ('LignesDesAchatsValides', 'lecture', "nom à confirmer : lignes des factures d'achat validées d'une période, lues par leur clé (écart des prix)", 'etablissement/factures-d-achat', 'L17', 'demandé', src + ' ; vitesse-et-tables-de-totaux.md:94'),
 ('QuestionsDesPieces', 'lecture', "nom à confirmer : questions ouvertes des pièces que le compte voit, dans l'établissement (N15.5)", 'cabinet/ventes-et-achats', '', 'demandé', src + ' ; isolation-cabinets.md:82-83'),
 ('GardeDesFonctions', 'garde', "nom à confirmer : garde commune des fonctions prises ce jour-là", 'societe/fonctions-et-options', 'L90', 'demandé', src + ' ; abonnements-formules.md:55'),
]
with open(S, 'w', encoding='utf-8') as f:
    f.write('# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource\n')
    for n in noms:
        assert len(n) == 7 and all('\t' not in x and '\n' not in x for x in n)
        f.write('\t'.join(n) + '\n')
lignes = []
for n in noms:
    lignes.append(f"- `{n[0]}` · {n[1]} · " + ('fourni' if n[3] == P else f'pris à {n[3]}'))
open('/tmp/claude-0/s/776445562285/scratchpad/plan-parties/travail/tableau-de-bord-correction-2/gen/noms-partages.md', 'w').write('\n'.join(lignes) + '\n')
print(len(noms))
