"""Version 24 : boutons décidés à la main, pour les seuls éléments « à décider ». (motif, (cible, raison)) ; cible :
« nn:page », « affichage » ou « a_dessiner » (le second champ est alors l'écran manquant)."""
import re


def m(page=None, lib=None, zone=None, partie=None):
    def motif(k, p, e):
        t = ' '.join((e['libelle'] or '').split())
        return ((partie is None or k[0] == partie) and (page is None or re.search(page, k[1])) and
                (lib is None or re.fullmatch(lib, t)) and (zone is None or e['zone'] == zone))
    return motif


AFF = 'affichage'
MON = r'^(E13\.2-ajouter-une-personne|E13\.2-cabinet-comptable|N13\.2-(reintegration|reactivation|suspension|fenetre-corriger|nouveau-lien|retrait))|^E9\.14-liaison'
FAC_CAB = ('a_dessiner', 'Fiche d’une facture d’honoraires du cabinet')
ME = 'Vague C : geste sur place'
A_LA_MAIN = []


def r(motif, cible, raison):
    A_LA_MAIN.append((motif, (cible, raison)))


# « Mon expert-comptable »
r(m(r'^E13\.2-ajouter-une-personne', 'Remplacer', 'contenu'), AFF, 'la fenêtre est ouverte')
r(m(r'^E13\.2-ajouter-une-personne', 'Remplacer', 'fenetre'), '13:E13.2-cabinet-comptable-expert-comptable-declare', 'le comptable est remplacé : la page')
r(m(MON, 'Remplacer'), '13:E13.2-ajouter-une-personne', 'la fenêtre « Remplacer le comptable »')
r(m(r'^N13\.2-suspension.*con$', 'Suspendre', 'contenu'), AFF, 'la fenêtre est ouverte')
r(m(MON, 'Suspendre'), '13:N13.2-suspension-personne-expert-comptable-declare-con', 'la fenêtre de suspension')
r(m(r'^N13\.2-retrait.*confir$', 'Retirer', 'contenu'), AFF, 'la fenêtre est ouverte')
r(m(MON, 'Retirer'), '13:N13.2-retrait-personne-expert-comptable-declare-confir', 'la fenêtre de retrait')
r(m(r'^N13\.2-retrait', r'Retirer Yann G\.'), '13:N13.2-retrait-personne-expert-comptable-declare-confir-apres', 'le membre est retiré')
r(m(MON, 'Enregistrer'), '13:F13.19-code-avant-enregistrer-et-fin-du-lien', 'le code de double authentification précède l’enregistrement')
r(m(MON, 'Déclarer un autre expert-comptable'), '13:E13.2-declarer-un-autre-expert-comptable', 'la fenêtre de déclaration')
r(m(MON, 'Mettre fin au lien'), '13:E13.2-fin-du-lien', 'la fenêtre de fin du lien')
r(m(MON, 'L’inviter à créer son espace'), '13:E13.2-inviter-votre-expert-comptable', 'la fenêtre d’invitation')
r(m(r'^N16\.10-refus-demande', 'Retirer'), '26b:N26.22-retrait-invitation-ou-demande-rattachement-envoy', 'la fenêtre de retrait')
r(m(r'^N26\.22-noter-date-fin', 'Enregistrer', 'fenetre'), AFF, ME)
# établissement du cabinet
r(m(r'^(WC1-|N26\.1-panneau-etablissement-cabinet)', r'Nouvelle facture( N)?'), 'a_dessiner', 'Nouvelle facture d’honoraires du cabinet')
r(m(r'^WC1-', r'Voir FAC-CAB-.*'), *FAC_CAB)
r(m(r'^WC2-', r'(Nom|Identifiant|Autorisations|Fermer|Annuler|Enregistrer)'), AFF, ME)
r(m(r'^WC3-', r'(Voir|Modifier) .*|(SAS|SARL) .*', 'contenu'), '04:E4.3-fiche-client-reprendre-l-identite', 'la fiche d’un client du cabinet')
r(m(r'^WC3-', r'⋯|Nouveau client N|Colonnes|Client ↑|.* ↕|Tous \d+|Particuliers \d+|Professionnels \d+'), AFF, ME)
r(m(r'^WC3-', r'Fermer|Annuler|Créer la fiche', 'fenetre'), '04:E4.3-fiche-client-reprendre-l-identite', 'la fiche du client du cabinet')
r(m(r'^WC4-', r'Factures|Supprimer'), AFF, ME)
r(m(r'^WC9-', 'Factures'), '26:WC1-etablissement-du-cabinet-vu-par-un-membre-qui-facture', 'la liste des factures du cabinet')
r(m(r'^WC9-', 'Avoir'), 'a_dessiner', 'Avoir d’une facture d’honoraires du cabinet')
r(m(r'^WC9-', r'Répartir la provision|Envoyer par e-mail|Fermer|Annuler|Noter la répartition'), AFF, ME)
# honoraires
r(m(r'^N17\.5-honoraires-emettre', 'Préciser et émettre', 'contenu'), AFF, 'la fenêtre est ouverte')
r(m(r'^N17\.5-honoraires-emettre', 'Préciser et émettre', 'fenetre'), '17:N17.5-honoraires-facturer-apres-emission-cinq-factures', 'la facture est émise : la liste')
r(m(r'^(WC|N17\.5)', 'Préciser et émettre'), '17:N17.5-honoraires-emettre-une-facture', 'la fenêtre « Préciser et émettre »')
r(m(r'^WC7-', 'Ajouter des honoraires'), AFF, 'la fenêtre est ouverte')
r(m(r'^(WC8|N17\.5)', 'Ajouter des honoraires'), '17:WC7-ajouter-des-honoraires', 'la fenêtre « Ajouter des honoraires »')
r(m(r'^WC7-', 'Ajouter les honoraires'), '17:N17.5-honoraires-a-facturer-liste', 'les honoraires sont ajoutés : la liste')
# fiche du dossier, foyer
r(m(r'^(WC5|WC6|N11\.1)', 'Dossiers', 'contenu'), '26b:F26.22-R13.3-dossiers-proprietaire', 'fil d’Ariane : « Dossiers »')
r(m(r'^WC5-', 'Refuser la mission'), AFF, 'la fenêtre est ouverte, puis le refus reste sur la fiche')
r(m(r'^WC5-', r'Fermer|Annuler', 'fenetre'), AFF, 'la fenêtre se ferme sur la fiche')
r(m(r'^WC6-', 'Rattacher à un autre dossier'), AFF, 'la fenêtre est ouverte')
r(m(r'^N18\.7-', 'Rattacher à un autre dossier'), '18:WC6-foyer-fiscal-changer-le-dossier-de-rattachement', 'la fenêtre de rattachement')
r(m(r'^WC6-', 'Échéances'), '18:N18.7-foyer-fiscal-echeances-et-notes', 'onglet « Échéances » du foyer')
r(m(r'^R18\.1-onglets-lien-termine', 'Noter la fin de la relation'), '26b:N26.22-noter-date-fin-relation-avec-client', 'la fenêtre qui note la date')
# départ du cabinet
r(m(r'^WC12-'), AFF, 'la page montre cinq extraits d’autres écrans')
r(m(r'^WC13-', 'Voir les factures de PILIQI'), '24:N24.1-onglet-factures-piliqi-cabinet-exemple', 'les factures de PILIQI')
r(m(r'^WC13-', r'Télécharger le PDF|Fermer|Réactiver l’abonnement'), AFF, ME)
r(m(r'^N24\.1-fenetre-resilier-abonnement-cabinet-exemple-apres', 'Annuler le départ'), '24:N24.1-abonnement-cabinet-espace-du-cabinet', 'le départ est annulé : l’abonnement')
r(m(r'^N24\.1-fenetre-resilier-abonnement-cabinet-exemple$', 'Quitter PILIQI', 'fenetre'), '24:N24.1-fenetre-resilier-abonnement-cabinet-exemple-apres', 'le départ est confirmé')
r(m(r'^N24\.1-fenetre-resilier-abonnement-cabinet-exemple$', 'Quitter PILIQI', 'contenu'), AFF, 'la fenêtre est ouverte')
r(m(r'^N24\.1-abonnement-cabinet-espace', 'Quitter PILIQI'), '24:N24.1-fenetre-resilier-abonnement-cabinet-exemple', 'la fenêtre du départ')
r(m(r'^VC6-cabinet-resilie', 'Réactiver'), '24:WC13-reactivation-refusee-depart-en-cours', 'réactivation demandée pendant le départ')
r(m(r'^VC6-cabinet-resilie', 'Enregistrer mon choix'), AFF, ME)
r(m(r'^R24\.1-dossiers', 'Accepter', 'fenetre'), '13:R13.3-dossier-equipe-proposee', 'la demande est acceptée : l’équipe proposée')
# divers
r(m(lib=r'Invitations et demandes', zone='contenu'), '24:N24.14-dossiers-invitation-en-attente', 'la page « Invitations et demandes »')
r(m(lib=r'Faire vérifier votre inscription à l’Ordre'), '2d:VC4-ordre-a-declarer', 'la vérification du cabinet')
r(m(r'^E5\.9-prix-de-vente$', 'Essayer le barème'), '05:E5.9-essai-arrondi-au-dessus', 'le résultat de l’essai')
r(m(r'^(E5\.9|F5\.6|N6\.10-prix)', r'Essayer le barème|Ajouter un palier|Retirer le palier.*'), AFF, ME)
r(m(r'^R16\.4-recettes', r'Choisir la catégorie|Toutes les opérations de 2027'), AFF, ME)
r(m(r'^E14\.4-identite', 'Mon dossier'), AFF, ME)
r(m(r'^E15\.7-075-administrateur', 'Ouvrir « Échanges »'), '15:E15.3-090-messages', 'la page « Échanges »')
r(m(r'N17\.7-lettre-de-mission-lecture|E17\.2-mission-et-honoraires-lettre-signee', 'Lire la lettre'), '17:N17.7-lecture-pdf-lettre-mission-version-2', 'la lecture du PDF de la lettre')
r(m(r'^N17\.6-lettre-de-mission-deposer', 'Déposer une ancienne lettre papier'), AFF, 'la fenêtre est ouverte')
r(m(r'^R9\.4-identification', 'Reprendre l’identité légale', 'fenetre'), AFF, ME)
r(m(r'^N14\.3-bonjour', 'Noter la CA3'), AFF, ME)
r(m(partie='23', page=r'^N23\.4-retour-refuse', lib='Revenir à la facture'), '23:N23.3-page-publique-a-payer', 'la facture reste à payer')
r(m(lib=r'Télécharger( .*)?', zone='contenu'), AFF, 'téléchargement d’un fichier')
