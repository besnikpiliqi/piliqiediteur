<?php

namespace App\Domain\Contacts\Models;

use App\Domain\Contacts\Actions\ArchiverUneFicheAction;
use App\Domain\Contacts\Concerns\Proposable;
use App\Domain\Facturation\Casts\NumeroTvaNormalise;
use App\Domain\Tenancy\Concerns\BelongsToSociete;
use App\Domain\Tenancy\Concerns\FigeLeNomDeSesAuteurs;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Models\User;
use Database\Factories\FournisseurFactory;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\SoftDeletes;
use LogicException;

/**
 * Un fournisseur de la société : il facture la société, qui fait livrer
 * l'achat à l'un de ses magasins, et se propose de lui-même dans chacun
 * d'eux (BelongsToSociete, jamais BelongsToMagasin). Les produits, leur
 * stock, leur coût moyen et leurs achats restent ceux de chaque magasin,
 * qui le visent par une clé composée (societe_id, fournisseur_id) : la base
 * refuse le fournisseur d'une autre société (voir
 * PorteLaSocieteDeSonMagasin).
 *
 * Il nomme qui a créé sa fiche et qui l'a modifiée, archivée ou restaurée
 * en dernier (cree_par, modifie_par, avec leur nom figé), et le magasin où
 * chacun l'a fait (cree_dans_magasin_id, modifie_dans_magasin_id), posés
 * par les actions des fiches (voir CreerUneFicheAction,
 * ModifierUneFicheAction et GererLesFournisseursDeLaSocieteAction) et par
 * booted() depuis le magasin actif : la base refuse ces écritures à un
 * compte d'un cabinet lié ou à un expert-comptable de la société dans un
 * magasin que le client ne lui ouvre pas (voir
 * GardesDesCabinets::AUTEURS_DANS_UN_MAGASIN et
 * MAGASIN_DE_L_AUTEUR), et toute écriture de la fiche qui garde un tel
 * compte pour dernier auteur, même sans changer modifie_par (voir
 * GardesDesCabinets::AUTEUR_DE_CHAQUE_ECRITURE) : chaque écriture nomme
 * son auteur (voir noterSonAuteur()). La création, elle, ne change plus
 * jamais : la base refuse de changer, d'effacer ou de poser après coup son
 * auteur, son nom figé, son magasin et sa date (voir la migration
 * create_fournisseurs_table). Une modification qui ne change rien n'écrit
 * rien, ni auteur, ni magasin, ni date (voir ModifierUneFicheAction et
 * GererLesFournisseursDeLaSocieteAction).
 *
 * Une fiche s'écrit dans un magasin de la société ou dans l'espace de la
 * société, où son magasin d'écriture est nul : la base n'accepte alors que
 * le propriétaire et l'administrateur actif coché « Gérer les fournisseurs
 * de la société » (voir GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN).
 * Elle ne s'archive et ne se restaure que là, au nom de l'un d'eux nommé
 * dans la même mise à jour que la date d'archivage : la base refuse tout
 * autre changement de cette date, et un magasin ne l'archive ni ne la
 * restaure jamais (voir
 * GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE et
 * GererLesFournisseursDeLaSocieteAction). Sans société active, elle ne
 * s'écrit pas (refus REFUS_SANS_SOCIETE). delete(), forceDelete() et
 * restore() sont toujours refusés (voir booted()) : la mise à jour de
 * delete() n'écrit que ses dates, sans auteur ni magasin, et passerait
 * sinon la garde de la base au nom du dernier auteur de la fiche. Une fiche naît
 * toujours active, sa société ne change jamais, et elle ne s'efface jamais
 * de la base : la base refuse de la supprimer et de vider la table, même
 * sans les événements de la fiche (forceDeleteQuietly(), requête qui ne
 * passe pas par le modèle), et même quand aucun achat ni aucun produit ne
 * la retient (voir DeclencheursDeProtection::sansSuppression() et la
 * migration create_fournisseurs_table). Une société sans magasin n'a aucun
 * fournisseur, ses fiches naissant avec les achats de son premier magasin.
 * Le magasin de la création et celui de la dernière écriture, leurs
 * auteurs et les dates des écritures de la fiche ne se montrent jamais
 * dans un magasin, seulement dans l'espace de la société : ils ne sortent
 * jamais d'un tableau ni d'un JSON de la fiche ($hidden), si bien que le
 * formulaire d'une fiche, rempli depuis ses attributs, ne les met jamais
 * dans l'état de sa page, que le navigateur lit.
 *
 * @property int $societe_id
 * @property string $nom
 * @property string|null $siret
 * @property int|null $cree_par
 * @property string|null $cree_par_nom
 * @property int|null $cree_dans_magasin_id
 * @property int|null $modifie_par
 * @property string|null $modifie_par_nom
 * @property int|null $modifie_dans_magasin_id
 * @property-read Magasin|null $magasinDeCreation
 * @property-read Magasin|null $magasinDeLaDerniereModification
 */
class Fournisseur extends Model
{
    /** @use HasFactory<FournisseurFactory> */
    use BelongsToSociete, FigeLeNomDeSesAuteurs, HasFactory, Proposable, SoftDeletes;

    /**
     * Refus d'une action qui reçoit le fournisseur déjà chargé d'une autre
     * société (voir BelongsToSociete::relueDansLaSociete()).
     */
    public const REFUS_AUTRE_SOCIETE = 'Ce fournisseur n\'est pas un fournisseur de la société.';

    /**
     * Refus d'une écriture de la fiche faite sans société active (tâche
     * sans contexte).
     */
    public const REFUS_SANS_SOCIETE = 'Une fiche de fournisseur ne s\'écrit que dans une société.';

    /**
     * Refus de delete(), forceDelete() ou restore() hors d'un magasin : la
     * fiche ne s'archive et ne se restaure que par la page « Fournisseurs »
     * de l'espace de la société (voir booted()).
     */
    public const REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE = 'Un fournisseur ne s\'archive et ne se restaure que depuis la page « Fournisseurs » de l\'espace de la société.';

    /**
     * Ce que le journal d'audit retient d'une création ou d'une
     * modification de la fiche (voir ActionAuditee::FournisseurCree et
     * FournisseurModifie) : son identité et ses coordonnées.
     *
     * @var list<string>
     */
    public const CHAMPS_AUDITES = ['nom', 'siret', 'numero_tva', 'adresse', 'complement_adresse', 'code_postal', 'ville', 'pays', 'telephone', 'email'];

    protected $fillable = self::CHAMPS_AUDITES;

    /**
     * Qui a écrit la fiche, dans quel magasin et quand : jamais dans un
     * tableau ni dans un JSON de la fiche (voir le docblock de la classe).
     *
     * @var list<string>
     */
    protected $hidden = ['cree_par', 'cree_par_nom', 'cree_dans_magasin_id', 'modifie_par', 'modifie_par_nom', 'modifie_dans_magasin_id', 'created_at', 'updated_at', 'deleted_at'];

    protected $casts = [
        'numero_tva' => NumeroTvaNormalise::class,
        'cree_dans_magasin_id' => 'integer',
        'modifie_dans_magasin_id' => 'integer',
    ];

    /**
     * Chaque écriture de la fiche (création, modification, archivage et
     * restauration par noterSonAuteur() et un seul save(), voir
     * GererLesFournisseursDeLaSocieteAction) retient le magasin où
     * elle se fait : celui de sa création, une fois, et celui de sa
     * dernière écriture, nul quand elle se fait dans l'espace de la
     * société. La garde des magasins ouverts contrôle son auteur dans ce
     * magasin (voir GardesDesCabinets::MAGASIN_DE_L_AUTEUR), et la base
     * n'accepte un magasin nul que d'un compte qui gère les fournisseurs
     * de la société (voir GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN).
     * Sans société active, elle ne s'écrit pas.
     *
     * Elle ne s'archive ni ne se restaure jamais par delete(),
     * forceDelete() ni restore() : dans un magasin, qui ne le fait jamais
     * (ArchiverUneFicheAction::REFUS_FOURNISSEUR), ni ailleurs
     * (REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE) ; la société le fait, dans son
     * espace, par un seul save() qui nomme son auteur (voir
     * GererLesFournisseursDeLaSocieteAction), et qui ne passe pas par ces
     * événements. La mise à jour de delete() n'écrit que ses dates, sans
     * auteur ni magasin : sans ce refus, elle passerait la garde de la base
     * au nom du dernier auteur de la fiche, quand celui-ci l'a écrite dans
     * l'espace de la société. Les variantes sans événements
     * (deleteQuietly(), restoreQuietly()), que seul du code appelle,
     * échappent à ce refus : la garde de la base refuse encore celle d'une
     * fiche écrite en dernier dans un magasin, et la vérification de
     * l'isolation de chaque nuit signale celle d'une fiche écrite en
     * dernier dans l'espace de la société, dont la nouvelle date n'a
     * aucune entrée au journal d'audit (voir
     * ControlesDeLaBase::fichesEcritesHorsDUnMagasin()). forceDeleteQuietly()
     * y échappe aussi, mais la base refuse toute suppression définitive
     * d'une fiche (voir DeclencheursDeProtection::sansSuppression()).
     */
    protected static function booted(): void
    {
        $refuserLArchivage = static function (): void {
            throw new LogicException(app(TenantContext::class)->has() ? ArchiverUneFicheAction::REFUS_FOURNISSEUR : self::REFUS_ARCHIVAGE_HORS_DE_LA_SOCIETE);
        };

        static::deleting($refuserLArchivage);
        static::restoring($refuserLArchivage);

        static::saving(function (Fournisseur $fournisseur): void {
            $contexte = app(TenantContext::class);

            if (! $contexte->aUneSociete()) {
                throw new LogicException(self::REFUS_SANS_SOCIETE);
            }

            $magasin = $contexte->has() ? CleDuModele::de($contexte->magasin()) : null;

            if (! $fournisseur->exists) {
                $fournisseur->setAttribute('cree_dans_magasin_id', $magasin);
            }

            $fournisseur->setAttribute('modifie_dans_magasin_id', $magasin);
        });
    }

    /**
     * Note ce compte comme l'auteur de la dernière modification de la
     * fiche, et, pour une fiche nouvelle, de sa création.
     */
    public function noterSonAuteur(User $compte): self
    {
        return $this->forceFill([
            ...($this->exists ? [] : ['cree_par' => $compte->getKey()]),
            'modifie_par' => $compte->getKey(),
        ]);
    }

    /**
     * Le magasin où la fiche a été créée, nul quand elle l'a été dans
     * l'espace de la société : pour l'espace de la société seulement
     * (Magasin n'a aucun scope global).
     *
     * @return BelongsTo<Magasin, $this>
     */
    public function magasinDeCreation(): BelongsTo
    {
        return $this->belongsTo(Magasin::class, 'cree_dans_magasin_id');
    }

    /**
     * Le magasin de la dernière écriture de la fiche : pour l'espace de la
     * société seulement.
     *
     * @return BelongsTo<Magasin, $this>
     */
    public function magasinDeLaDerniereModification(): BelongsTo
    {
        return $this->belongsTo(Magasin::class, 'modifie_dans_magasin_id');
    }

    protected static function colonnesAuNomFige(): array
    {
        return ['cree_par' => 'cree_par_nom', 'modifie_par' => 'modifie_par_nom'];
    }
}
