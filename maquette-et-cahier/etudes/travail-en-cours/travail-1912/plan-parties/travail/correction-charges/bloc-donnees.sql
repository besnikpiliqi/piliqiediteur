-- Cabinet D (non vérifié), clients E et F de C ; comptes du cabinet ; dossiers, équipes ; déclaration de A
INSERT INTO societes (type) VALUES ('cabinet'), ('entreprise'), ('entreprise');           -- 4 = cabinet D, 5 = E, 6 = F
UPDATE societes SET validee_le = now() WHERE id <> 4;
INSERT INTO users (societe_id, nom, proprietaire) VALUES (3, 'Assistant C', false), (3, 'Consultation C', false), (3, 'Propriétaire C', true),
  (3, 'Hors équipe C', false), (4, 'Collaborateur D', false);                              -- 6 à 10
INSERT INTO liens_cabinet (societe_id, cabinet_id, etat, tous_les_etablissements) VALUES
  (1, 4, 'actif', true),       -- 5 : D, non vérifié, suit A
  (5, 3, 'actif', true),       -- 6 : C suit E (essais de concurrence)
  (6, 3, 'actif', true);       -- 7 : C suit F, sans la case « Charges »
INSERT INTO autorisations_cabinet VALUES (1, 5, 'charges'), (5, 6, 'charges');
INSERT INTO dossiers_cabinet (societe_id, lien_id, client_id) VALUES (3, 1, 1), (3, 3, 2), (3, 4, 1), (4, 5, 1), (3, 6, 5), (3, 7, 6);  -- 1 à 6
INSERT INTO equipes_dossier VALUES (3, 1, 4, 'collaborateur_comptable'), (3, 1, 6, 'assistant'), (3, 1, 7, 'consultation'),
  (3, 2, 4, 'collaborateur_comptable'), (3, 3, 4, 'collaborateur_comptable'), (4, 4, 10, 'collaborateur_comptable'),
  (3, 5, 4, 'collaborateur_comptable'), (3, 6, 4, 'collaborateur_comptable');
INSERT INTO comptes_expert_comptable VALUES (1, 2, 5);
DO $$ BEGIN PERFORM set_config('essai.l' || l.id, l.uuid::text, false) FROM liens_cabinet l; END $$;
