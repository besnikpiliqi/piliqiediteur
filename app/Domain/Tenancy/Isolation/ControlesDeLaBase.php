<?php

namespace App\Domain\Tenancy\Isolation;

use App\Domain\Cabinets\Support\GardesDesCabinets;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Enums\RoleSociete;
use App\Domain\Tenancy\Enums\TypeDActivite;
use App\Domain\Tenancy\Support\ValeursLues;
use App\Models\User;
use Illuminate\Database\ConnectionInterface;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\Relation;

/**
 * Les contrôles de l'isolation par la base (couche « SQL » de
 * VerificationDeLIsolation) : des requêtes SQL directes, sans modèle ni scope,
 * écrites depuis le schéma réel (voir SchemaDeLaBase) et depuis les
 * références composées déclarées (voir ReglesDIsolation::REFERENCES_COMPOSEES),
 * qui se contrôlent même quand leur clé manque au schéma, qui comparent la
 * société et le magasin de chaque ligne à ceux des lignes qu'elle
 * référence, et le catalogue de PostgreSQL, qui dit si la base porte bien
 * ses protections. Chaque requête ne rend que l'identifiant interne des
 * lignes fautives et des identifiants de sociétés ou de magasins, jamais un
 * nom, une adresse ni un montant ; aucune n'écrit.
 *
 * @phpstan-type CleEtrangere array{nom: string, table: string, colonnes: list<string>, visee: string, colonnes_visees: list<string>}
 * @phpstan-type ReferenceComposee array{table: string, colonne: string, visee: string, portee: string, portee_visee: string}
 */
final class ControlesDeLaBase
{
    public const COUCHE = 'SQL';

    /**
     * Pour chaque table de GardesDesCabinets::MAGASIN_DE_L_AUTEUR, le modèle
     * que vise l'entrée du journal d'audit d'une écriture de la ligne, et,
     * pour chaque colonne qui nomme un compte, l'instant que la ligne garde
     * de l'écriture qu'elle retient et les actions dont l'une, au journal
     * de la société, au nom de ce compte, la prouve : la création d'une
     * fiche de fournisseur, et sa dernière écriture, création,
     * modification, archivage ou restauration (voir
     * GererLesFournisseursDeLaSocieteAction et
     * fichesEcritesHorsDUnMagasin()).
     */
    private const ENTREES_DES_ECRITURES_HORS_D_UN_MAGASIN = [
        'fournisseurs' => [
            'modele' => Fournisseur::class,
            'colonnes' => [
                'cree_par' => ['instant' => 'created_at', 'actions' => [ActionAuditee::FournisseurCree]],
                'modifie_par' => ['instant' => 'updated_at', 'actions' => [ActionAuditee::FournisseurCree, ActionAuditee::FournisseurModifie, ActionAuditee::FournisseurArchive, ActionAuditee::FournisseurRestaure]],
            ],
        ],
    ];

    /**
     * Pour chaque colonne qui nomme un compte dans une table qui retient un
     * magasin, les colonnes de l'instant que la ligne garde de l'écriture
     * qui a posé ce compte (le plus tardif quand il y en a plusieurs : une
     * facture brouillon du propriétaire devient, à son émission, celle de
     * qui l'émet, voir EmettreFactureAction) : sa création pour une colonne
     * posée à la naissance de la ligne, l'instant du geste pour une colonne
     * posée ensuite (validation, renvoi, retrait, confirmation d'un écart,
     * fermeture), la dernière modification quand la colonne peut changer à
     * chaque écriture. Aucune colonne : le compte se contrôle toujours (son
     * affectation et son identifiant sont ceux de son magasin de membre,
     * quel que soit l'instant). Une colonne absente de cette liste se lit à
     * la dernière modification de la ligne, sinon à sa création : un
     * instant qui ne précède jamais l'écriture, si bien qu'une écriture
     * faite depuis que le compte est membre n'échappe jamais au contrôle
     * (voir comptesCites()).
     *
     * @var array<string, array<string, list<string>>>
     */
    private const INSTANTS_DES_COMPTES_CITES = [
        'actions_traitees' => ['user_id' => ['created_at']],
        'affectations' => ['nomme_par' => ['updated_at'], 'user_id' => []],
        'avoirs' => ['cree_par' => ['created_at']],
        'avoirs_fournisseur' => ['cree_par' => ['created_at']],
        'bordereaux_detaxe' => ['note_par' => ['created_at']],
        'charges' => ['deposee_par' => ['created_at'], 'renvoyee_par' => ['renvoyee_le'], 'validee_par_compte' => ['validee_le']],
        'clotures_caisse' => ['cree_par' => ['created_at']],
        'clotures_caisse_personnelles' => ['fermee_par' => ['created_at'], 'vendeur_id' => ['created_at']],
        'consultations_vies' => ['consultee_par' => ['consultee_le']],
        'ecarts_sirene' => ['verifie_par' => ['verifie_le']],
        'enregistrements_fiscaux' => ['operateur_id' => ['created_at']],
        'envois_documents' => ['envoye_par' => ['updated_at']],
        'factures' => ['cree_par' => ['created_at', 'date_emission']],
        'factures_achat' => ['cree_par' => ['created_at']],
        'fournisseurs' => ['cree_par' => ['created_at'], 'modifie_par' => ['updated_at']],
        'identifiants' => ['user_id' => []],
        'inventaires_ouverture' => ['cree_par' => ['created_at'], 'valide_par' => ['date_validation']],
        'journal_audit' => ['auteur_id' => ['created_at']],
        'liens_des_devis' => ['retire_par' => ['retire_le']],
        'mandats_pdp' => ['accorde_par' => ['consentement_a']],
        'mouvements_stock' => ['cree_par' => ['created_at']],
        'paiements' => ['cree_par' => ['created_at']],
        'paniers_caisse' => ['user_id' => ['created_at']],
        'periodes_activite' => ['fermee_par' => ['fin'], 'ouverte_par' => ['created_at']],
        'pieces_fournisseur' => ['ajoutee_par' => ['created_at']],
        'postes_reconnus' => ['reconnu_par' => ['created_at'], 'retire_par' => ['retire_le']],
        'preuves_operation' => ['note_par' => ['created_at']],
        'recus_paiement' => ['cree_par' => ['created_at']],
        'taux_avoirs_fournisseur' => ['ecart_confirme_par' => ['ecart_confirme_le']],
        'taux_factures_achat' => ['ecart_confirme_par' => ['ecart_confirme_le']],
        'verifications_societe' => ['auteur_id' => ['created_at']],
        'visas_detaxe' => ['note_par' => ['created_at']],
    ];

    public function __construct(
        private readonly ConnectionInterface $base,
        private readonly SchemaDeLaBase $schema,
    ) {}

    /**
     * @return list<ResultatDUnControle>
     */
    public function tous(): array
    {
        return [
            $this->tablesConnues(),
            $this->magasinsDansLeurSociete(),
            $this->referencesEntreLignes(),
            $this->comptesCites(),
            $this->referencesPolymorphes(),
            $this->ventesEtEncaissements(),
            $this->fichesEcritesHorsDUnMagasin(),
            $this->chaines(),
            $this->clesComposees(),
            $this->declencheurs(),
        ];
    }

    /**
     * Chaque table du schéma a sa règle (voir ReglesDIsolation::portees()), et
     * ses colonnes de portée sont celles de sa règle : magasin_id pour une
     * table d'un magasin, societe_id pour une table d'une société, ni l'une
     * ni l'autre pour une table dérivée, globale ou technique.
     */
    public function tablesConnues(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Tables connues', self::COUCHE);

        foreach ($this->schema->tables() as $table) {
            $resultat->compter(1);
            $portee = ReglesDIsolation::porteeDe($table);

            if ($portee === null) {
                $resultat->signaler($table, '—', '—', 'une règle d\'isolation', 'aucune règle', ReglesDIsolation::REGLE_TABLES);

                continue;
            }

            $magasin = $this->schema->aLaColonne($table, 'magasin_id');
            $societe = $this->schema->aLaColonne($table, 'societe_id');
            $attendu = match ($portee) {
                ReglesDIsolation::MAGASIN => $magasin,
                ReglesDIsolation::SOCIETE => $societe,
                ReglesDIsolation::RACINE => $table === 'societes',
                default => ! $magasin && ! $societe,
            };

            if (! $attendu) {
                $resultat->signaler($table, '—', $portee === ReglesDIsolation::MAGASIN ? 'magasin_id' : 'societe_id', "les colonnes d'une table de portée « {$portee} »", ($societe ? 'societe_id ' : '').($magasin ? 'magasin_id' : '') ?: 'aucune colonne de portée', ReglesDIsolation::REGLE_TABLES);
            }
        }

        foreach (array_keys(ReglesDIsolation::portees()) as $table) {
            if (! in_array($table, $this->schema->tables(), true)) {
                $resultat->signaler($table, '—', '—', 'une table du schéma', 'une règle pour une table absente', ReglesDIsolation::REGLE_TABLES);
            }
        }

        return $resultat;
    }

    /**
     * Une ligne qui porte sa société et vise un magasin (sa colonne
     * magasin_id, ou le magasin d'une écriture d'une fiche de société, voir
     * GardesDesCabinets::MAGASIN_DE_L_AUTEUR) vise un magasin de sa société.
     * Les colonnes contrôlées sont la colonne magasin_id de toute table qui
     * porte societe_id, de société comme de magasin, même sans clé
     * étrangère, toute référence composée déclarée qui vise magasins (voir
     * ReglesDIsolation::REFERENCES_COMPOSEES), même quand sa clé manque au
     * schéma, et toute colonne qui vise magasins (id) par une clé étrangère
     * depuis une table qui porte societe_id : chacune n'est comptée et
     * signalée qu'une fois, même quand une clé simple, une clé composée et
     * sa déclaration la visent ensemble.
     */
    public function magasinsDansLeurSociete(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Magasin dans la société de la ligne', self::COUCHE);
        $colonnes = [];

        foreach ($this->schema->tables() as $table) {
            if ($table !== 'magasins' && $this->schema->aLaColonne($table, 'societe_id') && $this->schema->aLaColonne($table, 'magasin_id')) {
                $colonnes["{$table}.magasin_id"] = [$table, 'magasin_id'];
            }
        }

        foreach (array_filter($this->referencesComposeesPresentes(), self::estUnMagasinDeSaSociete(...)) as $reference => ['table' => $table, 'colonne' => $colonne]) {
            $colonnes[$reference] = [$table, $colonne];
        }

        foreach ($this->schema->clesEtrangeres() as $cle) {
            $table = $cle['table'];
            $colonne = self::colonneVersLIdentifiant($cle);

            if ($cle['visee'] === 'magasins' && $table !== 'magasins' && $colonne !== null && $this->schema->aLaColonne($table, 'societe_id')) {
                $colonnes["{$table}.{$colonne}"] = [$table, $colonne];
            }
        }

        foreach ($colonnes as [$table, $colonne]) {
            $identifiant = $this->identifiant($table, 't');
            $resultat->compter($this->compter("select count(*) as nombre from {$table} t where t.{$colonne} is not null"));

            foreach ($this->base->select("select {$identifiant} as identifiant, t.societe_id as attendu, m.societe_id as trouve from {$table} t join magasins m on m.id = t.{$colonne} where m.societe_id <> t.societe_id") as $ligne) {
                $champs = SchemaDeLaBase::champsDe($ligne);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), $colonne, 'un magasin de la société n° '.self::texteDe($champs, 'attendu'), 'un magasin de la société n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_SOCIETES);
            }
        }

        return $resultat;
    }

    /**
     * Toute référence d'une ligne vers une autre ligne (clé étrangère, ou
     * référence composée déclarée, voir ReglesDIsolation::REFERENCES_COMPOSEES,
     * même quand sa clé manque au schéma) porte la même société, et le même
     * magasin quand les deux lignes sont d'un magasin, sauf les références
     * voulues vers une autre société (le cabinet d'un lien, le lien d'un
     * client confié, que son cabinet porte) ; les comptes cités se
     * contrôlent à part (voir comptesCites()). Une référence déclarée se
     * contrôle une seule fois, par l'id de la ligne visée seul (la jointure
     * par sa clé composée la rendrait juste d'avance), et aucune clé
     * étrangère qui la porte ne se contrôle une seconde fois ; une
     * référence déclarée vers un magasin de la société de sa ligne se
     * contrôle dans magasinsDansLeurSociete(), jamais ici : un défaut, un
     * signalement.
     */
    public function referencesEntreLignes(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Références entre lignes', self::COUCHE);
        $declarees = $this->referencesComposeesPresentes();

        foreach ($this->schema->clesEtrangeres() as $cle) {
            $table = $cle['table'];
            $visee = $cle['visee'];

            if (! self::estUneReferenceEntreLignes($table, $visee) || self::referenceComposeeDe($cle, $declarees) !== null) {
                continue;
            }

            $jointure = implode(' and ', array_map(static fn (string $colonne, string $visee): string => "r.{$visee} = t.{$colonne}", $cle['colonnes'], $cle['colonnes_visees']));

            if ($visee === 'societes') {
                $this->compterLesReferences($resultat, $table, $cle['colonnes']);
                $this->controlerLaSocieteVisee($resultat, $table, $cle['colonnes'], $jointure);

                continue;
            }

            $this->controlerUneReference($resultat, $table, $cle['colonnes'], $visee, $jointure, $this->societeDe($visee, 'r'));
        }

        foreach ($declarees as $reference) {
            ['table' => $table, 'colonne' => $colonne, 'visee' => $visee, 'portee' => $portee, 'portee_visee' => $porteeVisee] = $reference;

            if (self::estUneReferenceEntreLignes($table, $visee) && ! self::estUnMagasinDeSaSociete($reference)) {
                $this->controlerUneReference($resultat, $table, [$portee, $colonne], $visee, "r.id = t.{$colonne}", $porteeVisee === $portee ? $this->societeDe($visee, 'r') : "r.{$porteeVisee}");
            }
        }

        return $resultat;
    }

    /**
     * Chaque compte cité par une ligne (auteur, créateur, destinataire…) est
     * un compte de la société de la ligne, ou un compte d'un cabinet lié à
     * cette société (ou, dans une ligne d'un cabinet, un compte d'un de ses
     * clients) ; dans une ligne d'un magasin, un compte de membre (responsable,
     * vendeur, observateur) n'est jamais celui d'un autre magasin ; dans une
     * fiche de société qui retient le magasin de chaque écriture, son auteur
     * membre est un membre de ce magasin. Un compte cité par une référence
     * composée déclarée (voir ReglesDIsolation::REFERENCES_COMPOSEES) est
     * toujours un compte de la société de la ligne, comme sa clé composée
     * l'exige, et se contrôle même quand cette clé manque au schéma ;
     * chaque colonne ne se contrôle qu'une fois.
     *
     * Un compte n'est membre que depuis la naissance de son affectation de
     * membre : un administrateur qui devient membre perd toutes ses
     * affectations, puis reçoit celle de son magasin (voir
     * ChangerLeRoleDeSocieteAction::versMembre()), et ses écritures d'avant,
     * faites comme administrateur dans les magasins de sa portée, restent
     * permises. Seule se contrôle donc une écriture postérieure à cette
     * naissance, strictement après sa seconde (les instants se gardent à la
     * seconde, et une écriture de la même seconde a pu précéder le
     * changement de rôle), à l'instant que la ligne garde de l'écriture qui
     * a posé le compte (voir INSTANTS_DES_COMPTES_CITES). Les deux instants
     * se lisent dans les lignes elles-mêmes, que rien ne purge, jamais au
     * journal d'audit, dont les entrées de la gestion des accès s'effacent
     * après 5 ans (voir PurgerJournalAudit) : un changement de rôle ancien
     * ne fait jamais signaler les écritures d'avant. Un instant inconnu
     * (colonne nulle, affectation sans date) fait contrôler la ligne.
     */
    public function comptesCites(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Comptes cités', self::COUCHE);
        $declarees = $this->referencesComposeesPresentes();
        $colonnes = [];

        foreach ($this->schema->clesEtrangeres() as $cle) {
            $colonne = self::colonneVersLIdentifiant($cle);

            if ($cle['visee'] === 'users' && $colonne !== null) {
                $colonnes["{$cle['table']}.{$colonne}"] = [$cle['table'], $colonne];
            }
        }

        foreach ($declarees as $reference => ['table' => $table, 'colonne' => $colonne, 'visee' => $visee]) {
            if ($visee === 'users') {
                $colonnes[$reference] = [$table, $colonne];
            }
        }

        foreach ($colonnes as $reference => [$table, $colonne]) {
            if (! in_array(ReglesDIsolation::porteeDe($table), [ReglesDIsolation::MAGASIN, ReglesDIsolation::SOCIETE], true)) {
                continue;
            }

            $deSaSociete = ($declarees[$reference]['visee'] ?? null) === 'users';
            $societe = $this->societeDe($table, 't');
            $colonneDuMagasin = GardesDesCabinets::MAGASIN_DE_L_AUTEUR[$table][$colonne] ?? null;
            $magasin = $colonneDuMagasin !== null ? "t.{$colonneDuMagasin}" : $this->magasinDe($table, 't');
            $identifiant = $this->identifiant($table, 't');
            $resultat->compter($this->compter("select count(*) as nombre from {$table} t where t.{$colonne} is not null"));
            $horsDUnCabinetLie = $deSaSociete ? '' : " and not exists (select 1 from liens_cabinet l where (l.cabinet_id = u.societe_id and l.societe_id = ({$societe})) or (l.societe_id = u.societe_id and l.cabinet_id = ({$societe})))";

            foreach ($this->base->select("select {$identifiant} as identifiant, ({$societe})::text as attendu, u.societe_id::text as trouve from {$table} t join users u on u.id = t.{$colonne} where u.societe_id is distinct from ({$societe}){$horsDUnCabinetLie}") as $ligne) {
                $champs = SchemaDeLaBase::champsDe($ligne);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), $colonne, 'un compte de la société n° '.self::texteDe($champs, 'attendu').($deSaSociete ? '' : ' ou d\'un cabinet lié'), 'un compte de la société n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_COMPTES);
            }

            if ($magasin === null) {
                continue;
            }

            $instant = $this->instantDeLEcriture($table, $colonne);
            $depuisQuIlEstMembre = $instant === null ? '' : " and (a.created_at is null or ({$instant}) is null or ({$instant}) > a.created_at)";

            foreach ($this->base->select("select {$identifiant} as identifiant, ({$magasin})::text as attendu, a.magasin_id::text as trouve from {$table} t join affectations a on a.user_id = t.{$colonne} and a.role is not null where ({$magasin}) is not null and a.magasin_id <> ({$magasin}){$depuisQuIlEstMembre}") as $ligne) {
                $champs = SchemaDeLaBase::champsDe($ligne);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), $colonne, 'un membre du magasin n° '.self::texteDe($champs, 'attendu'), 'un membre du magasin n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_COMPTES);
            }
        }

        return $resultat;
    }

    /**
     * Les références sans clé étrangère, qui visent une ligne par son type
     * et son identifiant (documents des enregistrements fiscaux, des envois,
     * des transmissions et du grand livre, résultats des demandes répétées,
     * cibles du journal d'audit, dernier mouvement d'un produit), portent le
     * même magasin, ou la même société (une cible du journal d'audit peut
     * être d'un cabinet lié) ; chaque notification est d'une société de son
     * compte, ou d'un client de son cabinet, et chaque magasin d'un
     * téléchargement est de la société du téléchargement.
     */
    public function referencesPolymorphes(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Références polymorphes', self::COUCHE);

        foreach ([
            ['actions_traitees', 'resultat_type', 'resultat_id', false],
            ['actions_traitees_de_la_societe', 'resultat_type', 'resultat_id', false],
            ['enregistrements_fiscaux', 'document_type', 'document_id', false],
            ['envois_documents', 'document_type', 'document_id', false],
            ['mouvements_stock', 'source_type', 'source_id', false],
            ['transmissions_pdp', 'transmissible_type', 'transmissible_id', false],
            ['journal_audit', 'cible_type', 'cible_id', true],
        ] as [$table, $colonneDuType, $colonneDeLId, $lienPermis]) {
            $this->controlerUneReferencePolymorphe($resultat, $table, $colonneDuType, $colonneDeLId, $lienPermis);
        }

        $resultat->compter($this->compter('select count(*) as nombre from produits t where t.dernier_mouvement_stock_id is not null'));

        foreach ($this->base->select('select t.id::text as identifiant, t.magasin_id::text as attendu, coalesce(m.magasin_id::text, \'aucun\') as trouve from produits t left join mouvements_stock m on m.id = t.dernier_mouvement_stock_id where t.dernier_mouvement_stock_id is not null and m.magasin_id is distinct from t.magasin_id') as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('produits', self::texteDe($champs, 'identifiant'), 'dernier_mouvement_stock_id', 'un mouvement du magasin n° '.self::texteDe($champs, 'attendu'), 'un mouvement du magasin n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_MAGASINS);
        }

        $utilisateur = $this->nomPolymorphe(User::class);
        $resultat->compter($this->compter('select count(*) as nombre from notifications'));

        foreach ($this->base->select(<<<'SQL'
            select n.id::text as identifiant, coalesce(u.societe_id::text, 'aucun compte') as attendu,
                   coalesce(n.data::jsonb ->> 'societe_id', 'aucune') as trouve, n.notifiable_type as type
              from notifications n
              left join users u on u.id = n.notifiable_id and n.notifiable_type = ?
             where u.id is null
                or ((n.data::jsonb ->> 'societe_id') is not null
                    and (n.data::jsonb ->> 'societe_id')::bigint <> u.societe_id
                    and not exists (select 1 from liens_cabinet l where l.cabinet_id = u.societe_id and l.societe_id = (n.data::jsonb ->> 'societe_id')::bigint))
                or ((n.data::jsonb ->> 'magasin_id') is not null
                    and not exists (select 1 from magasins m where m.id = (n.data::jsonb ->> 'magasin_id')::bigint
                                       and m.societe_id = coalesce((n.data::jsonb ->> 'societe_id')::bigint, u.societe_id)))
            SQL, [$utilisateur]) as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('notifications', self::texteDe($champs, 'identifiant'), 'data.societe_id, data.magasin_id', 'la société n° '.self::texteDe($champs, 'attendu').' de son compte, ou un client lié', 'la société n° '.self::texteDe($champs, 'trouve').' (ou un magasin d\'une autre société)', ReglesDIsolation::REGLE_SOCIETES);
        }

        $resultat->compter($this->compter('select count(*) as nombre from telechargements_documents'));

        foreach ($this->base->select(<<<'SQL'
            select t.id::text as identifiant, t.societe_id::text as attendu, coalesce(m.societe_id::text, 'aucune') as trouve, e.valeur as magasin
              from telechargements_documents t
              cross join lateral jsonb_array_elements_text(t.magasins::jsonb) as e(valeur)
              left join magasins m on m.id = e.valeur::bigint
             where m.societe_id is distinct from t.societe_id
            SQL) as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('telechargements_documents', self::texteDe($champs, 'identifiant'), 'magasins', 'un magasin de la société n° '.self::texteDe($champs, 'attendu'), 'le magasin n° '.self::texteDe($champs, 'magasin').' de la société n° '.self::texteDe($champs, 'trouve'), ReglesDIsolation::REGLE_SOCIETES);
        }

        return $resultat;
    }

    /**
     * Chaque vente émise (ticket ou facture) et chaque encaissement (paiement
     * qui n'est pas une contre-passation) est au nom d'un compte de la
     * société du magasin qui y vend : jamais le propriétaire, jamais un
     * compte d'un cabinet ni un expert-comptable de la société ; un membre
     * l'est de ce magasin (son affectation, ou le magasin de son
     * identifiant, que garde un compte retiré, qui a perdu ses
     * affectations), un administrateur l'a dans sa portée.
     */
    public function ventesEtEncaissements(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Ventes et encaissements au nom d\'un compte autorisé', self::COUCHE);
        $administrateur = RoleSociete::Administrateur->value;
        $membre = RoleSociete::Membre->value;
        $permis = <<<SQL
            u.societe_id = m.societe_id
            and (
                (u.role_societe = '{$membre}' and (exists (select 1 from affectations a where a.user_id = u.id and a.role is not null and a.magasin_id = m.id)
                                                       or exists (select 1 from identifiants i where i.user_id = u.id and i.magasin_id = m.id)))
                or (u.role_societe = '{$administrateur}' and exists (select 1 from affectations a where a.user_id = u.id and a.role is null and (a.magasin_id is null or a.magasin_id = m.id)))
            )
            SQL;

        foreach ([
            ['factures', 't.numero is not null'],
            ['paiements', 't.contre_passe_paiement_id is null'],
        ] as [$table, $condition]) {
            $resultat->compter($this->compter("select count(*) as nombre from {$table} t where {$condition}"));

            foreach ($this->base->select("select t.id::text as identifiant, m.id::text as attendu, coalesce(u.role_societe, 'aucun compte') as trouve from {$table} t join magasins m on m.id = t.magasin_id left join users u on u.id = t.cree_par where {$condition} and (u.id is null or not ({$permis}))") as $ligne) {
                $champs = SchemaDeLaBase::champsDe($ligne);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), 'cree_par', 'un compte autorisé à vendre dans le magasin n° '.self::texteDe($champs, 'attendu'), 'un compte de rôle « '.self::texteDe($champs, 'trouve').' »', ReglesDIsolation::REGLE_VENTES);
            }
        }

        return $resultat;
    }

    /**
     * Une fiche de société dont le magasin d'écriture est nul (écrite dans
     * l'espace de la société : un fournisseur) est au nom d'un compte de sa
     * société, qui n'est pas un cabinet d'expertise comptable, et ce compte
     * n'est pas un expert-comptable de la société : ce qui ne change jamais
     * (un compte ne change jamais de société, le type d'une société ne
     * change jamais, aucun compte ne prend ni ne quitte le rôle
     * d'expert-comptable de la société, voir GardesDesCabinets). Le rôle et
     * les cases que ce compte avait au moment de l'écriture ne se relisent
     * pas la nuit : un administrateur décoché, suspendu, retiré ou changé de
     * rôle après coup reste l'auteur permis de ce qu'il a écrit, et la
     * garde de la base contrôle son droit au moment de chaque écriture (voir
     * GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN).
     *
     * Chaque écriture hors d'un magasin a aussi son entrée au journal
     * d'audit de la société (chaîne de la société, hors magasin), qui vise
     * la fiche, au nom de ce compte, et qui n'est pas plus ancienne que
     * l'écriture (son instant sur la ligne, que l'entrée suit dans la même
     * transaction, toutes deux à la seconde) : la création pour le compte
     * qui l'a créée, l'une des actions de ses écritures pour le compte de
     * la dernière (voir ENTREES_DES_ECRITURES_HORS_D_UN_MAGASIN et
     * GererLesFournisseursDeLaSocieteAction, qui n'écrit rien sans entrée).
     * Une écriture que la base a acceptée sans passer par l'action (ses
     * déclencheurs levés, une requête de son propriétaire, un archivage
     * sans les événements du modèle dans un magasin, qui n'écrit que ses
     * dates) n'en a pas, et se signale. Le journal s'efface par le début
     * de chaque chaîne, une fois la durée de conservation de ses entrées
     * passée (voir PurgerJournalAudit) : une entrée manquante n'est exigée
     * que si la chaîne de la société n'a jamais été effacée, ou si
     * l'écriture est postérieure à la plus ancienne entrée que la chaîne
     * garde ; une écriture plus ancienne a pu perdre son entrée à
     * l'expiration.
     *
     * Une seule faute par fiche et par colonne : celle du compte d'abord,
     * sinon l'entrée manquante.
     */
    public function fichesEcritesHorsDUnMagasin(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Fiches de société écrites hors d\'un magasin, par un compte de leur société, au journal d\'audit', self::COUCHE);
        $cabinet = TypeDActivite::Cabinet->value;
        $expertComptable = RoleSociete::ExpertComptable->value;

        foreach (GardesDesCabinets::MAGASIN_DE_L_AUTEUR as $table => $colonnes) {
            $identifiant = $this->identifiant($table, 't');
            $entrees = self::ENTREES_DES_ECRITURES_HORS_D_UN_MAGASIN[$table];
            $cible = $this->nomPolymorphe($entrees['modele']);

            foreach ($colonnes as $colonneDuCompte => $colonneDuMagasin) {
                $ecriture = $entrees['colonnes'][$colonneDuCompte];
                $actions = self::liste(array_map(static fn (ActionAuditee $action): string => $action->value, $ecriture['actions']));
                $categories = self::liste(array_values(array_unique(array_map(static fn (ActionAuditee $action): string => $action->categorie()->value, $ecriture['actions']))));
                $instant = $ecriture['instant'];
                $resultat->compter($this->compter("select count(*) as nombre from {$table} t where t.{$colonneDuMagasin} is null"));

                foreach ($this->base->select(<<<SQL
                    select {$identifiant} as identifiant, t.societe_id::text as attendu,
                           case when u.id is null then 'aucun compte'
                                when u.societe_id <> t.societe_id then 'un compte d''une autre société'
                                when s.type_activite = '{$cabinet}' then 'un compte d''un cabinet d''expertise comptable'
                                when u.role_societe = '{$expertComptable}' then 'un expert-comptable de la société'
                                else '' end as compte
                      from {$table} t
                      left join users u on u.id = t.{$colonneDuCompte}
                      left join societes s on s.id = u.societe_id
                     where t.{$colonneDuMagasin} is null
                       and (u.id is null or u.societe_id <> t.societe_id or s.type_activite = '{$cabinet}' or u.role_societe = '{$expertComptable}'
                            or (not exists (select 1 from journal_audit j
                                             where j.societe_id = t.societe_id and j.magasin_id is null and j.categorie in ({$categories})
                                               and j.action in ({$actions}) and j.cible_type = '{$cible}' and j.cible_id = t.id
                                               and j.auteur_id = t.{$colonneDuCompte} and j.created_at >= t.{$instant})
                                and (not exists (select 1 from tetes_journal_audit h
                                                  where h.societe_id = t.societe_id and h.magasin_id is null and h.categorie in ({$categories})
                                                    and h.reprise_sequence is not null)
                                     or t.{$instant} > (select min(r.created_at) from journal_audit r
                                                         where r.societe_id = t.societe_id and r.magasin_id is null and r.categorie in ({$categories})))))
                    SQL) as $ligne) {
                    $champs = SchemaDeLaBase::champsDe($ligne);
                    $compte = self::texteDe($champs, 'compte');
                    $resultat->signaler(
                        $table,
                        self::texteDe($champs, 'identifiant'),
                        $colonneDuCompte,
                        'un compte de la société n° '.self::texteDe($champs, 'attendu').', ni d\'un cabinet ni expert-comptable de la société, avec son entrée au journal d\'audit de la société',
                        $compte === '' ? 'aucune entrée de cette écriture au journal d\'audit de la société, à son nom' : $compte,
                        $compte === '' ? ReglesDIsolation::REGLE_JOURNAL_DES_FICHES : ReglesDIsolation::REGLE_COMPTES,
                    );
                }
            }
        }

        return $resultat;
    }

    /**
     * Chaque maillon du registre fiscal et du journal des événements suit le
     * maillon précédent de sa chaîne dans son magasin, signé du même magasin ;
     * chaque tête du registre et du journal d'audit désigne le dernier maillon
     * de sa chaîne, dans son magasin ou sa société.
     */
    public function chaines(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Chaînes du registre et des journaux', self::COUCHE);
        $resultat->compter($this->compter('select count(*) as nombre from enregistrements_fiscaux'));

        foreach ($this->base->select(<<<'SQL'
            select e.id::text as identifiant, e.magasin_id::text as magasin, e.chaine as chaine
              from enregistrements_fiscaux e
             where e.sequence > (select min(f.sequence) from enregistrements_fiscaux f where f.magasin_id = e.magasin_id and f.chaine = e.chaine)
               and not exists (select 1 from enregistrements_fiscaux p
                                where p.magasin_id = e.magasin_id and p.chaine = e.chaine
                                  and p.sequence = e.sequence - 1 and p.signature = e.signature_precedente)
            SQL) as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('enregistrements_fiscaux', self::texteDe($champs, 'identifiant'), 'signature_precedente', 'la signature du maillon précédent de la chaîne « '.self::texteDe($champs, 'chaine').' » du magasin n° '.self::texteDe($champs, 'magasin'), 'aucun maillon précédent de ce magasin', ReglesDIsolation::REGLE_CHAINES);
        }

        $resultat->compter($this->compter('select count(*) as nombre from tetes_registre_fiscal'));

        foreach ($this->base->select(<<<'SQL'
            select t.id::text as identifiant, t.magasin_id::text as magasin, c.key as chaine
              from tetes_registre_fiscal t
              cross join lateral jsonb_each(coalesce(t.chaines::jsonb, '{}'::jsonb)) as c(key, value)
             where (c.value ->> 'sequence')::bigint > 0
               and not exists (select 1 from enregistrements_fiscaux e
                                where e.magasin_id = t.magasin_id and e.chaine = c.key
                                  and e.sequence = (c.value ->> 'sequence')::bigint and e.signature = c.value ->> 'signature')
            SQL) as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('tetes_registre_fiscal', self::texteDe($champs, 'identifiant'), 'chaines', 'le dernier maillon de la chaîne « '.self::texteDe($champs, 'chaine').' » du magasin n° '.self::texteDe($champs, 'magasin'), 'aucun maillon de ce magasin', ReglesDIsolation::REGLE_CHAINES);
        }

        $resultat->compter($this->compter('select count(*) as nombre from tetes_journal_audit'));

        foreach ($this->base->select(<<<'SQL'
            select t.id::text as identifiant, t.societe_id::text as societe, coalesce(t.magasin_id::text, 'la société') as magasin, t.categorie as categorie
              from tetes_journal_audit t
             where not (t.reprise_sequence is not distinct from t.sequence and t.reprise_empreinte is not distinct from t.empreinte)
               and not exists (select 1 from journal_audit j
                                where j.societe_id = t.societe_id and j.magasin_id is not distinct from t.magasin_id
                                  and j.categorie = t.categorie and j.sequence = t.sequence and j.empreinte = t.empreinte)
            SQL) as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler('tetes_journal_audit', self::texteDe($champs, 'identifiant'), 'sequence, empreinte', 'la dernière entrée « '.self::texteDe($champs, 'categorie').' » de la société n° '.self::texteDe($champs, 'societe').' ('.self::texteDe($champs, 'magasin').')', 'aucune entrée de cette chaîne', ReglesDIsolation::REGLE_CHAINES);
        }

        return $resultat;
    }

    /**
     * Chaque référence composée déclarée (voir
     * ReglesDIsolation::REFERENCES_COMPOSEES) a sa clé composée dans le
     * schéma, (portée, colonne) vers (portée visée, id), et aucune autre :
     * chaque autre clé étrangère qui porte sa colonne vers la même table est
     * signalée, que sa clé composée soit là ou non (seule la clé simple
     * magasin_id vers magasins (id) d'une table d'un magasin, que porte
     * toute table d'un magasin, peut accompagner la clé composée
     * (societe_id, magasin_id)) ; sans aucune clé, l'absence de sa clé est
     * signalée, et une référence dont une colonne manque au schéma l'est
     * aussi. La règle citée est celle des clés (magasin_id, …) entre tables
     * d'un magasin, ou celle des clés (societe_id, …) vers une ligne de la
     * société. Toute autre clé étrangère, qu'aucune déclaration ne couvre,
     * suit les mêmes règles : d'une table d'un magasin vers une autre table
     * d'un magasin, une clé composée (magasin_id, …) vers (magasin_id, id) ;
     * d'une table d'une société vers un magasin, (societe_id, colonne du
     * magasin) vers (societe_id, id) ; d'une table d'un magasin vers une
     * fiche de sa société, (societe_id, …) vers (societe_id, id).
     */
    public function clesComposees(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Clés composées', self::COUCHE);
        $declarees = self::referencesComposees();

        foreach ($declarees as $reference) {
            ['table' => $table, 'colonne' => $colonne, 'visee' => $visee, 'portee' => $portee, 'portee_visee' => $porteeVisee] = $reference;
            $resultat->compter(1);
            $attendu = "({$portee}, {$colonne}) vers {$visee} ({$porteeVisee}, id)";
            $regle = $portee === 'magasin_id' ? ReglesDIsolation::REGLE_CLES_COMPOSEES : ReglesDIsolation::REGLE_CLES_DE_SOCIETE;

            if (! $this->estPresente($reference)) {
                $resultat->signaler($table, '—', "{$portee}, {$colonne}", $attendu, 'une colonne absente du schéma', $regle);

                continue;
            }

            $cles = array_values(array_filter($this->schema->clesEtrangeres(), static fn (array $cle): bool => $cle['table'] === $table && $cle['visee'] === $visee && self::colonneVersLIdentifiant($cle) === $colonne));
            $aSaCle = array_filter($cles, static fn (array $cle): bool => self::estSaCleComposee($cle, $reference)) !== [];

            if ($cles === []) {
                $resultat->signaler($table, '—', "{$portee}, {$colonne}", $attendu, 'aucune clé étrangère', $regle);
            }

            foreach ($cles as $cle) {
                if (! self::estSaCleComposee($cle, $reference) && ! ($aSaCle && self::estLaCleSimpleDeSonMagasin($cle))) {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), $attendu, self::forme($cle), $regle);
                }
            }
        }

        foreach ($this->schema->clesEtrangeres() as $cle) {
            $table = $cle['table'];
            $visee = $cle['visee'];
            $portee = ReglesDIsolation::porteeDe($table);
            $associees = array_combine($cle['colonnes'], $cle['colonnes_visees']);

            if (self::referenceComposeeDe($cle, $declarees) !== null) {
                continue;
            }

            if ($portee === ReglesDIsolation::MAGASIN && ReglesDIsolation::porteeDe($visee) === ReglesDIsolation::MAGASIN) {
                $resultat->compter(1);

                if (($associees['magasin_id'] ?? null) !== 'magasin_id') {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), "(magasin_id, …) vers {$visee} (magasin_id, id)", self::forme($cle), ReglesDIsolation::REGLE_CLES_COMPOSEES);
                }
            }

            if ($portee === ReglesDIsolation::SOCIETE && $visee === 'magasins' && $table !== 'magasins') {
                $resultat->compter(1);

                if (! self::estUneCleDeSaSociete($associees)) {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), '(societe_id, magasin) vers magasins (societe_id, id)', self::forme($cle), ReglesDIsolation::REGLE_CLES_DE_SOCIETE);
                }
            }

            if ($portee === ReglesDIsolation::MAGASIN && ReglesDIsolation::porteeDe($visee) === ReglesDIsolation::SOCIETE && ! in_array($visee, ['users', 'magasins'], true)) {
                $resultat->compter(1);

                if (! self::estUneCleDeSaSociete($associees)) {
                    $resultat->signaler($table, $cle['nom'], implode(', ', $cle['colonnes']), "(societe_id, …) vers {$visee} (societe_id, id)", self::forme($cle), ReglesDIsolation::REGLE_CLES_DE_SOCIETE);
                }
            }
        }

        return $resultat;
    }

    /**
     * La forme d'une clé étrangère, telle qu'un signalement l'écrit :
     * « (colonnes) vers table visée (colonnes visées) ».
     *
     * @param  CleEtrangere  $cle
     */
    private static function forme(array $cle): string
    {
        return '('.implode(', ', $cle['colonnes']).") vers {$cle['visee']} (".implode(', ', $cle['colonnes_visees']).')';
    }

    /**
     * Les références composées déclarées (voir
     * ReglesDIsolation::REFERENCES_COMPOSEES), par « table.colonne », avec
     * leur table et leur colonne.
     *
     * @return array<string, ReferenceComposee>
     */
    private static function referencesComposees(): array
    {
        $references = [];

        foreach (ReglesDIsolation::REFERENCES_COMPOSEES as $reference => $declaree) {
            [$table, $colonne] = explode('.', $reference, 2);
            $references[$reference] = ['table' => $table, 'colonne' => $colonne, 'visee' => $declaree['visee'], 'portee' => $declaree['portee'], 'portee_visee' => $declaree['portee_visee']];
        }

        return $references;
    }

    /**
     * Les références composées déclarées que le schéma permet de contrôler
     * ligne à ligne, par « table.colonne » (voir estPresente()) : une
     * référence dont une colonne manque ne se contrôle pas, et
     * clesComposees() la signale.
     *
     * @return array<string, ReferenceComposee>
     */
    private function referencesComposeesPresentes(): array
    {
        return array_filter(self::referencesComposees(), $this->estPresente(...));
    }

    /**
     * La table de cette référence porte sa colonne de portée et sa colonne,
     * et la table qu'elle vise sa colonne de portée et son id.
     *
     * @param  ReferenceComposee  $reference
     */
    private function estPresente(array $reference): bool
    {
        return $this->schema->aLaColonne($reference['table'], $reference['portee'])
            && $this->schema->aLaColonne($reference['table'], $reference['colonne'])
            && $this->schema->aLaColonne($reference['visee'], $reference['portee_visee'])
            && $this->schema->aLaColonne($reference['visee'], 'id');
    }

    /**
     * La référence composée de ces références que porte cette clé
     * étrangère (même table, même colonne vers l'id, même table visée),
     * quelle que soit sa forme, ou null.
     *
     * @param  CleEtrangere  $cle
     * @param  array<string, ReferenceComposee>  $references
     * @return ReferenceComposee|null
     */
    private static function referenceComposeeDe(array $cle, array $references): ?array
    {
        $colonne = self::colonneVersLIdentifiant($cle);
        $reference = $colonne === null ? null : ($references["{$cle['table']}.{$colonne}"] ?? null);

        return $reference !== null && $reference['visee'] === $cle['visee'] ? $reference : null;
    }

    /**
     * Cette clé étrangère est-elle la clé composée de cette référence
     * déclarée : sa colonne de portée vers la colonne de portée visée, et
     * sa colonne vers l'id, rien d'autre, dans un ordre ou dans l'autre ?
     *
     * @param  CleEtrangere  $cle
     * @param  ReferenceComposee  $reference
     */
    private static function estSaCleComposee(array $cle, array $reference): bool
    {
        $associees = array_combine($cle['colonnes'], $cle['colonnes_visees']);

        return $cle['table'] === $reference['table']
            && $cle['visee'] === $reference['visee']
            && count($associees) === 2
            && ($associees[$reference['portee']] ?? null) === $reference['portee_visee']
            && ($associees[$reference['colonne']] ?? null) === 'id';
    }

    /**
     * Cette clé étrangère est-elle la clé simple magasin_id vers magasins
     * (id) d'une table d'un magasin (BelongsToMagasin), que la clé composée
     * (societe_id, magasin_id) d'un produit ou d'un achat accompagne sans
     * qu'elle soit en trop ?
     *
     * @param  CleEtrangere  $cle
     */
    private static function estLaCleSimpleDeSonMagasin(array $cle): bool
    {
        return $cle['colonnes'] === ['magasin_id']
            && $cle['visee'] === 'magasins'
            && ReglesDIsolation::porteeDe($cle['table']) === ReglesDIsolation::MAGASIN;
    }

    /**
     * Cette référence déclarée vise-t-elle un magasin de la société de sa
     * ligne, (societe_id, colonne) vers magasins (societe_id, id) ? Elle se
     * contrôle alors dans magasinsDansLeurSociete().
     *
     * @param  ReferenceComposee  $reference
     */
    private static function estUnMagasinDeSaSociete(array $reference): bool
    {
        return $reference['visee'] === 'magasins' && $reference['portee'] === 'societe_id';
    }

    /**
     * La colonne de cette clé étrangère qui vise l'id de sa table visée, ou
     * null quand elle n'en vise pas (une clé vers un référentiel).
     *
     * @param  CleEtrangere  $cle
     */
    private static function colonneVersLIdentifiant(array $cle): ?string
    {
        $rang = array_search('id', $cle['colonnes_visees'], true);

        return $rang === false ? null : ($cle['colonnes'][$rang] ?? null);
    }

    /**
     * Une référence de cette table vers cette table visée est-elle de
     * celles que referencesEntreLignes() contrôle : d'une ligne d'un
     * magasin ou d'une société vers une ligne d'un magasin, d'une société
     * ou vers une société, hors des comptes (voir comptesCites()) ?
     */
    private static function estUneReferenceEntreLignes(string $table, string $visee): bool
    {
        return in_array(ReglesDIsolation::porteeDe($table), [ReglesDIsolation::MAGASIN, ReglesDIsolation::SOCIETE], true)
            && $visee !== 'users'
            && in_array(ReglesDIsolation::porteeDe($visee), [ReglesDIsolation::MAGASIN, ReglesDIsolation::SOCIETE, ReglesDIsolation::RACINE], true);
    }

    /**
     * Une clé (societe_id, x) vers (societe_id, id) : la ligne visée est de
     * la société de la ligne qui la vise.
     *
     * @param  array<string, string>  $associees  colonne de la ligne => colonne visée
     */
    private static function estUneCleDeSaSociete(array $associees): bool
    {
        return count($associees) === 2 && ($associees['societe_id'] ?? null) === 'societe_id' && in_array('id', $associees, true);
    }

    /**
     * La base porte chacun de ses déclencheurs de protection, actif, et
     * aucun autre, chacun avec une fonction au search_path fixé.
     */
    public function declencheurs(): ResultatDUnControle
    {
        $resultat = new ResultatDUnControle('Déclencheurs et gardes', self::COUCHE);
        $presents = [];

        foreach ($this->schema->declencheurs() as $declencheur) {
            $resultat->compter(1);
            $table = $declencheur['table'];
            $presents[$table][] = $declencheur['nom'];

            if (! in_array($declencheur['nom'], ReglesDIsolation::DECLENCHEURS[$table] ?? [], true)) {
                $resultat->signaler($table, $declencheur['nom'], '—', 'un déclencheur de la liste attendue', 'un déclencheur inconnu', ReglesDIsolation::REGLE_PROTECTIONS);
            }

            if (! $declencheur['actif']) {
                $resultat->signaler($table, $declencheur['nom'], '—', 'un déclencheur actif', 'un déclencheur désactivé', ReglesDIsolation::REGLE_PROTECTIONS);
            }

            if ($declencheur['reglages'] !== ReglesDIsolation::CHEMIN_DE_RECHERCHE) {
                $resultat->signaler($table, $declencheur['nom'], $declencheur['fonction'], ReglesDIsolation::CHEMIN_DE_RECHERCHE, $declencheur['reglages'] === '' ? 'aucun search_path fixé' : $declencheur['reglages'], ReglesDIsolation::REGLE_PROTECTIONS);
            }
        }

        foreach (ReglesDIsolation::DECLENCHEURS as $table => $noms) {
            foreach (array_diff($noms, $presents[$table] ?? []) as $nom) {
                $resultat->signaler($table, $nom, '—', 'un déclencheur présent', 'aucun déclencheur', ReglesDIsolation::REGLE_PROTECTIONS);
            }
        }

        return $resultat;
    }

    /**
     * Chaque ligne de cette table jointe par cette jointure à la ligne de la
     * table visée (alias r) porte la société que donne cette expression sur
     * la ligne visée, et, quand les deux lignes sont d'un magasin, le même
     * magasin ; chaque ligne fautive se signale avec les colonnes de la
     * référence, dans l'ordre de sa clé.
     *
     * @param  list<string>  $colonnes
     */
    private function controlerUneReference(ResultatDUnControle $resultat, string $table, array $colonnes, string $visee, string $jointure, string $societeVisee): void
    {
        $this->compterLesReferences($resultat, $table, $colonnes);
        $societeDeLaLigne = $this->societeDe($table, 't');
        $magasinDeLaLigne = $this->magasinDe($table, 't');
        $magasinVise = $this->magasinDe($visee, 'r');
        $difference = "({$societeDeLaLigne}) is distinct from ({$societeVisee})";

        if ($magasinDeLaLigne !== null && $magasinVise !== null) {
            $difference .= " or (({$magasinDeLaLigne}) is not null and ({$magasinVise}) is not null and ({$magasinDeLaLigne}) <> ({$magasinVise}))";
        }

        $identifiant = $this->identifiant($table, 't');
        $magasins = $magasinDeLaLigne !== null && $magasinVise !== null ? ", ({$magasinDeLaLigne})::text as magasin_attendu, ({$magasinVise})::text as magasin_trouve" : ', null as magasin_attendu, null as magasin_trouve';

        foreach ($this->base->select("select {$identifiant} as identifiant, ({$societeDeLaLigne})::text as attendu, ({$societeVisee})::text as trouve{$magasins} from {$table} t join {$visee} r on {$jointure} where {$difference}") as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler(
                $table,
                self::texteDe($champs, 'identifiant'),
                implode(', ', $colonnes),
                self::portee($champs, 'attendu', 'magasin_attendu'),
                self::portee($champs, 'trouve', 'magasin_trouve')." (ligne de {$visee})",
                ReglesDIsolation::porteeDe($visee) === ReglesDIsolation::MAGASIN ? ReglesDIsolation::REGLE_MAGASINS : ReglesDIsolation::REGLE_SOCIETES,
            );
        }
    }

    /**
     * Compte les lignes de cette table dont toutes ces colonnes de la
     * référence sont renseignées.
     *
     * @param  list<string>  $colonnes
     */
    private function compterLesReferences(ResultatDUnControle $resultat, string $table, array $colonnes): void
    {
        $nonNulles = implode(' and ', array_map(static fn (string $colonne): string => "t.{$colonne} is not null", $colonnes));
        $resultat->compter($this->compter("select count(*) as nombre from {$table} t where {$nonNulles}"));
    }

    /**
     * La société n° qu'une colonne qui n'est pas la société de sa ligne vise
     * doit être ce que la règle dit (le cabinet d'un lien est un cabinet) ;
     * une telle colonne sans règle est un problème.
     *
     * @param  list<string>  $colonnes
     */
    private function controlerLaSocieteVisee(ResultatDUnControle $resultat, string $table, array $colonnes, string $jointure): void
    {
        if ($colonnes === ['societe_id']) {
            return;
        }

        $colonne = implode(',', $colonnes);

        if (! array_key_exists("{$table}.{$colonne}", ReglesDIsolation::SOCIETES_VISEES)) {
            $resultat->signaler($table, '—', $colonne, 'la société de la ligne, ou une société visée selon une règle', 'une autre société, sans règle', ReglesDIsolation::REGLE_SOCIETES);

            return;
        }

        $identifiant = $this->identifiant($table, 't');
        $cabinet = TypeDActivite::Cabinet->value;

        foreach ($this->base->select("select {$identifiant} as identifiant, r.type_activite as trouve from {$table} t join societes r on {$jointure} where r.type_activite <> '{$cabinet}'") as $ligne) {
            $champs = SchemaDeLaBase::champsDe($ligne);
            $resultat->signaler($table, self::texteDe($champs, 'identifiant'), $colonne, ReglesDIsolation::SOCIETES_VISEES["{$table}.{$colonne}"], 'une société de type « '.self::texteDe($champs, 'trouve').' »', ReglesDIsolation::REGLE_CABINETS);
        }
    }

    private function controlerUneReferencePolymorphe(ResultatDUnControle $resultat, string $table, string $colonneDuType, string $colonneDeLId, bool $lienPermis): void
    {
        $resultat->compter($this->compter("select count(*) as nombre from {$table} t where t.{$colonneDeLId} is not null"));

        foreach ($this->base->select("select distinct t.{$colonneDuType} as type from {$table} t where t.{$colonneDuType} is not null") as $ligne) {
            $type = self::texteDe(SchemaDeLaBase::champsDe($ligne), 'type');
            $visee = self::tableDuType($type);

            if ($visee === null || ! in_array(ReglesDIsolation::porteeDe($visee), [ReglesDIsolation::MAGASIN, ReglesDIsolation::SOCIETE, ReglesDIsolation::RACINE], true)) {
                $resultat->signaler($table, '—', $colonneDuType, 'un type de ligne connu, d\'un magasin ou d\'une société', "le type « {$type} »", ReglesDIsolation::REGLE_TABLES);

                continue;
            }

            $societe = $this->societeDe($table, 't');
            $societeVisee = $this->societeDe($visee, 'r');
            $magasin = $this->magasinDe($table, 't');
            $magasinVise = $this->magasinDe($visee, 'r');
            $difference = $magasin !== null && $magasinVise !== null && ReglesDIsolation::porteeDe($table) === ReglesDIsolation::MAGASIN
                ? "r.id is null or ({$magasinVise}) is distinct from ({$magasin})"
                : "r.id is null or (({$societeVisee}) is distinct from ({$societe})".($lienPermis ? " and not exists (select 1 from liens_cabinet l where (l.cabinet_id = ({$societeVisee}) and l.societe_id = ({$societe})) or (l.societe_id = ({$societeVisee}) and l.cabinet_id = ({$societe})))" : '').')';
            $identifiant = $this->identifiant($table, 't');

            foreach ($this->base->select("select {$identifiant} as identifiant, ({$societe})::text as attendu, coalesce(({$societeVisee})::text, 'aucune ligne') as trouve from {$table} t left join {$visee} r on r.id = t.{$colonneDeLId} where t.{$colonneDuType} = ? and t.{$colonneDeLId} is not null and ({$difference})", [$type]) as $ligneFautive) {
                $champs = SchemaDeLaBase::champsDe($ligneFautive);
                $resultat->signaler($table, self::texteDe($champs, 'identifiant'), "{$colonneDuType}, {$colonneDeLId}", 'une ligne de '.$visee.' de la société n° '.self::texteDe($champs, 'attendu').($magasin !== null ? ', du même magasin' : ''), 'une ligne de la société n° '.self::texteDe($champs, 'trouve'), $magasin !== null ? ReglesDIsolation::REGLE_MAGASINS : ReglesDIsolation::REGLE_SOCIETES);
            }
        }
    }

    /**
     * Le nom polymorphe d'un modèle, tel que la base l'enregistre (voir
     * NomsPolymorphes).
     *
     * @param  class-string<Model>  $classe
     */
    private function nomPolymorphe(string $classe): string
    {
        return (new $classe)->getMorphClass();
    }

    /**
     * La table du modèle que désigne ce nom polymorphe, ou null quand il
     * n'en désigne aucun.
     */
    private static function tableDuType(string $type): ?string
    {
        $classe = Relation::getMorphedModel($type) ?? $type;

        return class_exists($classe) && is_subclass_of($classe, Model::class) ? (new $classe)->getTable() : null;
    }

    /**
     * L'expression SQL de la société d'une ligne de cette table, sous cet alias.
     */
    private function societeDe(string $table, string $alias): string
    {
        return match (true) {
            $table === 'societes' => "{$alias}.id",
            $this->schema->aLaColonne($table, 'societe_id') => "{$alias}.societe_id",
            $this->schema->aLaColonne($table, 'magasin_id') => "(select ms.societe_id from magasins ms where ms.id = {$alias}.magasin_id)",
            default => 'null::bigint',
        };
    }

    /**
     * L'expression SQL de l'instant que la ligne de cette table garde de
     * l'écriture qui a posé ce compte (voir INSTANTS_DES_COMPTES_CITES) : le
     * plus tardif de ses colonnes, ou null quand le compte se contrôle
     * toujours, ou quand l'une de ses colonnes manque à la table.
     */
    private function instantDeLEcriture(string $table, string $colonne): ?string
    {
        $instants = self::INSTANTS_DES_COMPTES_CITES[$table][$colonne] ?? [$this->schema->aLaColonne($table, 'updated_at') ? 'updated_at' : 'created_at'];

        foreach ($instants as $instant) {
            if (! $this->schema->aLaColonne($table, $instant)) {
                return null;
            }
        }

        return match (count($instants)) {
            0 => null,
            1 => "t.{$instants[0]}",
            default => 'greatest('.implode(', ', array_map(static fn (string $instant): string => "t.{$instant}", $instants)).')',
        };
    }

    /**
     * L'expression SQL du magasin d'une ligne de cette table, ou null quand
     * la table n'a pas de magasin.
     */
    private function magasinDe(string $table, string $alias): ?string
    {
        return match (true) {
            $table === 'magasins' => "{$alias}.id",
            $this->schema->aLaColonne($table, 'magasin_id') => "{$alias}.magasin_id",
            default => null,
        };
    }

    /**
     * L'identifiant interne d'une ligne de cette table, en texte : son id, ou,
     * pour une table de liaison sans id, ses colonnes *_id.
     */
    private function identifiant(string $table, string $alias): string
    {
        if ($this->schema->aLaColonne($table, 'id')) {
            return "{$alias}.id::text";
        }

        $colonnes = array_values(array_filter($this->schema->colonnes()[$table] ?? [], static fn (string $colonne): bool => str_ends_with($colonne, '_id') || $colonne === 'autorisation'));

        return implode(" || ', ' || ", array_map(static fn (string $colonne): string => "'{$colonne}=' || coalesce({$alias}.{$colonne}::text, '')", $colonnes));
    }

    /**
     * Ces valeurs, connues du code, en liste SQL.
     *
     * @param  list<string>  $valeurs
     */
    private static function liste(array $valeurs): string
    {
        return implode(', ', array_map(static fn (string $valeur): string => "'{$valeur}'", $valeurs));
    }

    private function compter(string $requete): int
    {
        $ligne = $this->base->selectOne($requete);

        return ValeursLues::entier(ValeursLues::champ(SchemaDeLaBase::champsDe($ligne), 'nombre'));
    }

    /**
     * @param  array<string, mixed>  $champs
     */
    private static function texteDe(array $champs, string $champ): string
    {
        $valeur = ValeursLues::champ($champs, $champ);

        return is_scalar($valeur) ? (string) $valeur : '—';
    }

    /**
     * « société n° 3, magasin n° 7 » d'une ligne lue.
     *
     * @param  array<string, mixed>  $champs
     */
    private static function portee(array $champs, string $societe, string $magasin): string
    {
        $texte = 'société n° '.self::texteDe($champs, $societe);

        return ValeursLues::champ($champs, $magasin) === null ? $texte : $texte.', magasin n° '.self::texteDe($champs, $magasin);
    }
}
