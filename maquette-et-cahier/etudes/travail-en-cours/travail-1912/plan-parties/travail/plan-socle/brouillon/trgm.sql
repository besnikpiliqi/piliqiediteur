\set ON_ERROR_STOP on
CREATE ROLE m LOGIN; CREATE DATABASE t OWNER m;
\c t m
CREATE EXTENSION pg_trgm; CREATE EXTENSION btree_gin;
CREATE TABLE d (id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, e bigint NOT NULL, n text COLLATE "C" NOT NULL);
CREATE INDEX d_trgm ON d USING gin (e, n gin_trgm_ops);
INSERT INTO d (e, n) SELECT g % 10, md5(g::text) FROM generate_series(1, 20000) g;
ANALYZE d;
ALTER TABLE d ENABLE ROW LEVEL SECURITY; ALTER TABLE d FORCE ROW LEVEL SECURITY;
SELECT set_config('piliqi.etablissement_id', '3', false);
\echo 'politique e = contexte'
CREATE POLICY p1 ON d FOR SELECT TO m USING (e = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint);
SET enable_seqscan = off;
EXPLAIN (COSTS OFF) SELECT id FROM d WHERE e = 3 AND n LIKE '%abc%';
DROP POLICY p1 ON d;
\echo 'politique true'
CREATE POLICY p2 ON d FOR SELECT TO m USING (true);
EXPLAIN (COSTS OFF) SELECT id FROM d WHERE e = 3 AND n LIKE '%abc%';
DROP POLICY p2 ON d;
\echo 'sans FORCE (propriétaire)'
ALTER TABLE d NO FORCE ROW LEVEL SECURITY;
CREATE POLICY p1 ON d FOR SELECT TO m USING (e = NULLIF(current_setting('piliqi.etablissement_id', true), '')::bigint);
EXPLAIN (COSTS OFF) SELECT id FROM d WHERE e = 3 AND n LIKE '%abc%';
\echo 'dblink_exec avec SELECT'
\c t postgres
CREATE EXTENSION dblink;
SELECT current_setting('piliqi.inconnu');
