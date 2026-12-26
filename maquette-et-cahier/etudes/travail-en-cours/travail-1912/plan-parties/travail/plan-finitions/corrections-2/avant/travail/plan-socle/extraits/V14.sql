colonnes d'auteur de deux sociétés : contraintes <table>_un_auteur et <table>_cabinet_exige ou <table>_client_exige
SELECT c.relname || ' : ' || x.faute FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
CROSS JOIN LATERAL (
  SELECT 'contrainte ' || k.nom || ' absente' AS faute
  FROM (VALUES ('auteur_cabinet_id', '_un_auteur'), ('auteur_cabinet_id', '_cabinet_exige'), ('auteur_client_id', '_un_auteur'), ('auteur_client_id', '_client_exige')) AS k(colonne, nom)
  WHERE EXISTS (SELECT 1 FROM pg_attribute a WHERE a.attrelid = c.oid AND a.attname = k.colonne AND NOT a.attisdropped)
    AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conrelid = c.oid AND con.contype = 'c' AND con.conname = c.relname || k.nom)
) x
WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
