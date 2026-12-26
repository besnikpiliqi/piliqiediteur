-- Dossier d'un client dans le cabinet (cabinet/dossiers), équipe du dossier (cabinet/membres-et-equipes),
-- compte de l'expert-comptable déclaré (societe/cabinet-comptable) : squelettes de ce que lit la fonction de verrou
CREATE TABLE dossiers_cabinet (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  societe_id bigint NOT NULL REFERENCES societes (id) ON DELETE RESTRICT,
  lien_id bigint NOT NULL,
  client_id bigint NOT NULL,
  CONSTRAINT dossiers_cabinet_societe_id_unique UNIQUE (societe_id, id),
  CONSTRAINT dossiers_cabinet_lien_unique UNIQUE (societe_id, lien_id),
  FOREIGN KEY (societe_id, lien_id, client_id) REFERENCES liens_cabinet (cabinet_id, id, societe_id) ON DELETE RESTRICT
);
CREATE TABLE equipes_dossier (
  societe_id bigint NOT NULL,
  dossier_id bigint NOT NULL,
  user_id bigint NOT NULL,
  role text NOT NULL CHECK (role IN ('signataire', 'chef_de_mission', 'collaborateur_comptable', 'assistant', 'consultation')),
  PRIMARY KEY (dossier_id, user_id),
  FOREIGN KEY (societe_id, dossier_id) REFERENCES dossiers_cabinet (societe_id, id) ON DELETE RESTRICT,
  FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
CREATE TABLE comptes_expert_comptable (
  societe_id bigint NOT NULL,
  lien_id bigint NOT NULL,
  user_id bigint NOT NULL UNIQUE,
  FOREIGN KEY (societe_id, lien_id) REFERENCES liens_cabinet (societe_id, id) ON DELETE RESTRICT,
  FOREIGN KEY (societe_id, user_id) REFERENCES users (societe_id, id) ON DELETE RESTRICT
);
GRANT SELECT ON societes, users, etablissements, liens_cabinet, etablissements_cabinet, autorisations_cabinet, fonctions_societe, fournisseurs, pieces_jointes_fournisseurs,
  dossiers_cabinet, equipes_dossier, comptes_expert_comptable TO piliqi_app, piliqi_controle;
-- Le lien, ses cases et ses établissements, le dossier et son équipe, la déclaration : sécurité au niveau des
-- lignes, comme leurs parties la posent ; le rôle des migrations n'y lit que ce que verrouillent et lisent les
-- fonctions du lien, depuis l'espace du cabinet (le cabinet) ou de la société (sa déclaration)
ALTER TABLE liens_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE liens_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE etablissements_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE autorisations_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet ENABLE ROW LEVEL SECURITY;
ALTER TABLE dossiers_cabinet FORCE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier ENABLE ROW LEVEL SECURITY;
ALTER TABLE equipes_dossier FORCE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable ENABLE ROW LEVEL SECURITY;
ALTER TABLE comptes_expert_comptable FORCE ROW LEVEL SECURITY;
CREATE POLICY liens_cabinet_lecture ON liens_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY etablissements_cabinet_lecture ON etablissements_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY autorisations_cabinet_lecture ON autorisations_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY dossiers_cabinet_lecture ON dossiers_cabinet FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_lecture ON equipes_dossier FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY comptes_expert_comptable_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_app
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY liens_cabinet_verrou_fn_lecture ON liens_cabinet FOR SELECT TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint));
-- FOR UPDATE : seulement pour verrouiller (FOR SHARE) ; aucune modification ne passe
CREATE POLICY liens_cabinet_verrou_fn ON liens_cabinet FOR UPDATE TO piliqi_migrations
  USING (cabinet_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint
    OR (cabinet_id IS NULL AND societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint))
  WITH CHECK (false);
CREATE POLICY etablissements_cabinet_fn_lecture ON etablissements_cabinet FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = etablissements_cabinet.societe_id AND l.id = etablissements_cabinet.lien_id));
CREATE POLICY autorisations_cabinet_fn_lecture ON autorisations_cabinet FOR SELECT TO piliqi_migrations
  USING (EXISTS (SELECT 1 FROM public.liens_cabinet l WHERE l.societe_id = autorisations_cabinet.societe_id AND l.id = autorisations_cabinet.lien_id));
CREATE POLICY dossiers_cabinet_fn_lecture ON dossiers_cabinet FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY equipes_dossier_fn_lecture ON equipes_dossier FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
CREATE POLICY comptes_expert_comptable_fn_lecture ON comptes_expert_comptable FOR SELECT TO piliqi_migrations
  USING (societe_id = NULLIF(current_setting('piliqi.societe_id', true), '')::bigint);
