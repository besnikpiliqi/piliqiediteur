"""Génère parties/2d/decisions.json."""
import json
CD='CD Claire D. Propriétaire du cabinet'; PRm='PR Paul R. Membre du cabinet'
regles=[
 {"cle":f"menu|{CD}|ca cabinet exemple siren","decision":"hors","cible_hors":"13:R13.5-identite-du-cabinet","raison":"nom du cabinet en tête du menu : l'identité du cabinet, partie 13 (même choix qu'en partie 03)"},
 {"cle":f"menu|{CD}|portefeuille","decision":"hors","cible_hors":"16:R16.7-journal-des-dossiers-proprietaire","raison":"portefeuille du cabinet : dessiné en partie 16 (même choix qu'en partie 03)"},
 {"cle":f"menu|{CD}|nouveau dossier","decision":"hors","cible_hors":"13:R13.3-nouveau-dossier","raison":"fenêtre « Nouveau dossier », partie 13"},
 {"cle":f"menu|{CD}|assistance de piliqi","decision":"hors","cible_hors":"25:R25.2-menu-du-cabinet-assistance-de-piliqi","raison":"menu du cabinet « Assistance de PILIQI », partie 25"},
 {"cle":f"menu|{CD}|règles fiscales veille et mises à jour","decision":"hors","cible_hors":"03:E3.4-veille-du-cabinet-versions","raison":"veille et mises à jour du cabinet, partie 03 (même compte)"},
 {"cle":f"menu|{PRm}|ca cabinet exemple siren","decision":"hors","cible_hors":"13:R13.5-identite-du-cabinet-membre","raison":"nom du cabinet : identité du cabinet vue par un membre, partie 13"},
 {"cle":f"menu|{PRm}|portefeuille","decision":"hors","cible_hors":"16:R16.7-journal-des-dossiers-membre","raison":"portefeuille du cabinet vu par un membre, partie 16"},
 {"cle":f"menu|{PRm}|règles fiscales veille et mises à jour","decision":"hors","cible_hors":"03:E3.4-veille-du-cabinet-aucune-version-a-venir","raison":"veille et mises à jour du cabinet, partie 03"},
 {"cle":"contenu|valider|","decision":"page","cible":"VC2-verification-cabinet-verifiee","raison":"saisie du code reçu par courrier : le cabinet est vérifié (même compte)"},
 {"cle":"contenu|déclarer l’inscription|","decision":"page","cible":"VC4-declarer","raison":"« Déclarer l'inscription » : la fenêtre « Déclarer l'inscription à l'Ordre »"},
 {"cle":"fenetre|déclarer|","decision":"page","cible":"VC4-ordre-en-attente","raison":"« Déclarer » : l'inscription est déclarée, en attente de l'éditeur"},
 {"cle":"contenu|demander un nouveau courrier|","decision":"page","cible":"VC3-nouveau-courrier","raison":"« Demander un nouveau courrier » : sa fenêtre de confirmation"},
 {"cle":"fenetre|envoyer un nouveau courrier|","decision":"page","cible":"VC3-courrier-epuise","raison":"nouveau courrier envoyé : l'état « courrier épuisé », où « Demander un nouveau courrier » dit « Déjà demandé »"},
 {"cle":"contenu|déposer des pièces pour l’éditeur|","decision":"page","cible":"VC3-depot-de-pieces","raison":"« Déposer des pièces pour l'éditeur » : la fenêtre de dépôt"},
 {"cle":"fenetre|déposer la pièce|","decision":"page","cible":"VC3-piece-deposee","raison":"pièce déposée : l'état « pièce déposée »"},
 {"cle":"contenu|modifier|","decision":"page","cible":"VC4-modifier","raison":"« Modifier » la déclaration d'inscription : sa fenêtre"},
 {"cle":"fenetre|enregistrer|","decision":"page","cible":"VC4-ordre-en-attente","raison":"déclaration modifiée : l'inscription reste en attente de l'éditeur"},
 {"cle":"contenu|corriger|","decision":"page","cible":"VC4-modifier","raison":"« Corriger » la déclaration refusée : la fenêtre de modification (au plus proche : elle est dessinée pour l'état « en attente »)","au_plus_proche":True},
 {"cle":"contenu|déposer l’attestation|","decision":"page","cible":"VC4-attestation","raison":"« Déposer l'attestation » : sa fenêtre"},
 {"cle":"fenetre|déposer l’attestation|","decision":"page","cible":"VC4-ordre-en-attente","raison":"attestation déposée : l'inscription est en attente de l'éditeur"},
]
json.dump({"partie":"2d","commencer":"VC3-code-expire-bientot","regles":regles,"elements":[]},open('parties/2d/decisions.json','w'),ensure_ascii=False,indent=1)
print(len(regles))
