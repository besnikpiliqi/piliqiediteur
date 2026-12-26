"""Écrit sortie/etablissement/factures.noms.tsv : noms de la section « Noms partagés » absents du registre."""
import re

P = '/tmp/claude-0/s/776445562285/scratchpad/plan-parties'
registre = {l.split('\t')[0] for l in open(f'{P}/donnees/noms-partages.tsv', encoding='utf-8') if l.strip() and not l.startswith('#')}
principal = open(f'{P}/travail/factures-correction-2/nouveau/factures.md', encoding='utf-8').read()
section = re.search(r'^### Noms partagés\n(.*?)(?=^#{2,3} )', principal, re.M | re.S).group(1)
lignes = re.findall(r'^- `([^`]+)` · ([^·]+) · (fourni|pris à ([a-z-]+/[a-z0-9-]+))\s*$', section, re.M)

S = {
    'EmettreFactureAction': ('(brouillon de facture ou de ticket, jeton) : émet dans une seule transaction (gardes, numéro, calcul unique, totaux, compte des factures, journal d\'audit) ; appelée par la caisse, les devis, l\'hébergement et la location', 'L21', 'factures.md, section 3, « Émission »'),
    'CreerFactureAction': ('(saisie du formulaire, d\'un modèle répété, d\'un contrat ou d\'une réservation) : enregistre un brouillon sans numéro, sans montant de ligne ni total', 'L21', 'documents-de-vente.md:25, :121'),
    'PrendreUnNumero': ('(établissement, série, année) : verrouille la ligne de sequences_documents et rend le numéro suivant, sans trou, dans la transaction de l\'émission', 'L21', 'factures.donnees.md, sequences_documents'),
    'CalculerVente': ('(lignes saisies, client, territoire, date) : calcule une seule fois, ligne par ligne, en centimes entiers, les montants d\'un ticket, d\'une facture, d\'un avoir ou d\'un devis', 'L21', 'documents-de-vente.md:121 ; prix-et-tva.md'),
    'ReporterReglement': ('(facture, payé, crédité, retenue payée ou créditée) : écrit total_paye, total_credite, restant_du, retenue_payee, retenue_creditee et statut, dans la transaction du paiement, de la contre-passation ou de l\'avoir', 'L22', 'factures.donnees.md, factures'),
    'NoterTransmission': ('(facture, état) : écrit factures.etat_transmission dans la transaction de la plateforme', 'L39', 'factures.donnees.md, factures'),
    'AjouterAuxTotauxDesVentes': ('(document émis, avoir ou événement de la répartition des encaissements) : ajoute aux quatre tables de totaux des ventes par INSERT … ON CONFLICT … DO UPDATE, dans la transaction du geste ; écriture du contrat TableDeTotaux, inscrite au RegistreDesTotaux', 'L21', 'vitesse-et-tables-de-totaux.md:22 à :27'),
    'LireLesTotauxDesVentes': ('(table, période, vendeur facultatif) : lit une période d\'une des quatre tables de totaux des ventes, dans la portée de la session ; lecture du contrat TableDeTotaux', 'L21', 'vitesse-et-tables-de-totaux.md:94'),
    'FactureEmise': ('(facture) : levé après la validation de la transaction d\'émission (PDF, envoi à la plateforme)', 'L21', 'factures.md, « Émission », étape 10'),
    'factures_ventes_et_achats_du_cabinet': ('(p_dossier uuid, p_debut date, p_fin date) : pièces émises d\'une société liée, SECURITY DEFINER, appelée après verrouiller_lien_du_cabinet', 'L21', 'isolation-cabinets.md:23'),
    'factures_tenue_par_mon_cabinet': ('(p_dossier uuid, p_debut date, p_fin date) : les mêmes pièces, pour les seuls rôles comptables du dossier', 'L21', 'isolation-cabinets.md:31'),
    'lignes_facture_ventes_et_achats_du_cabinet': ('(p_dossier uuid, p_facture uuid) : lignes d\'une pièce émise d\'une société liée', 'L21', 'isolation-cabinets.md:23, :31'),
    'factures_honoraires_de_la_mission': ('(p_dossier uuid) : factures émises du cabinet au client du dossier (onglet « Mission »)', 'L21', 'isolation-cabinets.md:40'),
    'statistiques_documents_par_jour': ('(date, date) : nombres de documents par jour pour l\'espace de l\'éditeur, 366 jours au plus, sans montant', 'L21', 'vitesse-et-tables-de-totaux.md:96'),
    'GardeDesFonctions': ('(société, fonction, jour) : oui ou non, lu dans la transaction du geste ; seule garde de chaque route, action et tâche d\'une fonction, aussi depuis un établissement', 'L90', 'abonnements-formules.md:31, :55'),
    'EnregistrerPaiementAction': ('(document, mode, montant, jeton) : encaisse un document (« Encaisser »)', 'L22', 'factures.ecrans.md, famille R1'),
    'EncaisserEnPlusieursModesAction': ('(document, modes et montants, jeton) : encaisse un document en plusieurs modes', 'L22', 'factures.ecrans.md, famille R1'),
    'ContrePasserPaiementAction': ('(paiement, motif, jeton) : contre-passe un paiement (« Contre-passer »)', 'L22', 'factures.ecrans.md, famille R2'),
    'RembourserLaDetaxe': ('(bordereau, mode, jeton) : rend au voyageur la TVA du bordereau visé, opération de caisse à part, signée et chaînée', '', 'paiements-et-avoirs.md:66 ; territoires-et-ventes-hors-de-france.md:107'),
    'TableDeTotaux': ('contrat d\'une table de totaux : écriture INSERT … ON CONFLICT … DO UPDATE dans la transaction du geste, lecture d\'une période', 'L91', 'vitesse-et-tables-de-totaux.md:18 ; tableau-de-bord (section 8, L91)'),
    'EmettreAvoirAction': ('(facture, lignes, motif, jeton) : émet un avoir, dont l\'avoir interne de « Annuler et refaire » et de la régularisation', '', 'factures.ecrans.md, familles R5, E4, Y2'),
    'ImputerAvoirSurSesFacturesAction': ('(avoir) : impute un avoir sur ses factures, par ReporterReglement', '', 'factures.donnees-3.md, « Tables écrites »'),
    'EnvoyerDocumentAction': ('(document, destinataires, pièces jointes, jeton) : envoie un document par e-mail', 'L27', 'factures.ecrans.md, famille R3'),
    'Relancer': ('(facture, jeton) : relance le client d\'une facture due', 'L27', 'factures.ecrans.md, famille R3'),
    'CreerLien': ('(facture, jeton) : crée le lien de paiement d\'une facture', 'L82', 'factures.ecrans.md, famille K1'),
    'RetirerLien': ('(lien, jeton) : retire un lien de paiement', 'L82', 'factures.ecrans.md, famille K1'),
    'Transmettre': ('(facture) : transmet une facture émise à la plateforme agréée, ou l\'inscrit à l\'e-reporting', 'L39', 'factures.md, « Émission », étape 8'),
    'Redeposer': ('(transmission, code de routage, jeton) : redépose une facture refusée par la conversion', 'L39', 'factures.ecrans.md, famille E2'),
    'RelancerLaTransmissionAction': ('(transmission, jeton) : retransmet une facture refusée pour une erreur de routage', 'L39', 'factures.ecrans.md, famille E3'),
    'InscrireEvenement': ('(établissement, événement) : inscrit l\'émission d\'un ticket ou d\'une facture et la transformation dans la chaîne signée de la caisse', 'L24', 'factures.donnees-3.md, « Tables écrites »'),
    'SortirDuStock': ('(ligne émise d\'un article suivi) : écrit le mouvement de sortie dans la transaction de l\'émission', '', 'factures.donnees-3.md, « Tables écrites »'),
    'GenererEcriture': ('(document ou événement) : écrit l\'écriture générée, validée, dans la transaction du document (fonction « Comptabilité »)', '', 'comptabilite.md:26'),
    'EnregistrerJeton': ('(jeton, contenu de la demande) : inscrit le jeton dans actions_traitees, ou rend la réponse déjà donnée', '', 'demandes-repetees.md'),
    'InscrireAuJournal': ('(société, geste, détail) : ligne au journal d\'audit de la société', '', 'emails-audit-fichiers.md:38'),
    'garde_ajout_seul': ('() RETURNS trigger : refuse UPDATE, DELETE et TRUNCATE sauf pour piliqi_migrations', '', 'factures.donnees.md, règles communes'),
    'garde_auteur_de_l_etablissement': ('(colonne) RETURNS trigger : refuse un auteur expert-comptable déclaré, et un propriétaire sans « Je vends moi-même ici » quand le geste vend', '', 'factures.donnees.md, règles communes'),
    'jour_de_l_etablissement': ('(etablissement_id bigint) RETURNS date : jour au calendrier du territoire de l\'établissement', '', 'factures.donnees.md, règles communes'),
    'sans_casse_ni_accents': ('(text) RETURNS text IMMUTABLE : texte de recherche sans casse ni accents', '', 'factures.donnees.md, règles communes'),
}
sortie = ['# nom\tsorte\tsignature\tpartie\tlot\tetat\tsource']
for nom, sorte, origine, partie in lignes:
    if nom in registre:
        continue
    sig, lot, src = S[nom]
    if origine == 'fourni':
        sortie.append('\t'.join([nom, sorte.strip(), sig, 'etablissement/factures', lot, 'fixé', src]))
    else:
        sortie.append('\t'.join([nom, sorte.strip(), sig, partie, lot, 'demandé', 'etablissement/factures ; ' + src]))
open(f'{P}/sortie/etablissement/factures.noms.tsv', 'w', encoding='utf-8').write('\n'.join(sortie) + '\n')
print(len(lignes), 'noms dans la section ;', len(sortie) - 1, 'dans factures.noms.tsv ;',
      sum(1 for l in sortie[1:] if l.split('\t')[5] == 'fixé'), 'fixés,', sum(1 for l in sortie[1:] if l.split('\t')[5] == 'demandé'), 'demandés')
manque = [n for n, *_ in lignes if n not in registre and n not in S]
assert not manque, manque
