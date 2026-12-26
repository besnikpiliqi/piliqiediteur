<?php

namespace App\Domain\Contacts\Actions;

use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\OperateurCourant;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\JournalAudit;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Domain\Tenancy\Support\FicheLue;
use App\Models\User;
use Closure;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\UniqueConstraintViolationException;
use Illuminate\Support\Facades\DB;
use LogicException;

/**
 * Les quatre gestes de l'espace de la société sur la fiche d'un
 * fournisseur : créer, modifier, archiver et restaurer. Un fournisseur est
 * de la société (voir Fournisseur) ; un magasin le crée et le modifie
 * (voir CreerUneFicheAction et ModifierUneFicheAction) mais ne l'archive ni
 * ne le restaure jamais : seuls le propriétaire et l'administrateur coché
 * « Gérer les fournisseurs de la société » le font, ici, depuis l'espace de
 * la société (voir FournisseurPolicy et
 * AutorisationsSociete::FOURNISSEURS_GERER). Un cabinet, un
 * expert-comptable de la société et tout autre compte sont refusés, par la
 * policy puis par la base (voir GardesDesCabinets::FOURNISSEURS_HORS_D_UN_MAGASIN).
 *
 * Chaque geste se fait dans une transaction, dans l'ordre des verrous de
 * l'application : la ligne de la société, en partage (une société
 * suspendue, résiliée ou close, en lecture seule, ne crée, ne modifie, n'archive
 * ni ne restaure plus rien, et son changement de statut passe tout entier
 * avant ou après le geste ; elle porte aussi le verrou que toute entrée du
 * journal d'audit prend d'abord, voir Societe::verrouillerAvantSonJournalDAudit()),
 * puis l'auteur, sous le verrou de sa ligne (voir LecteurDesDroits), puis
 * la fiche, sous le sien, relue dans la société (SocieteScope) : celle
 * d'une autre société est introuvable, sans rien dire d'elle. Le geste se
 * fait au nom de l'auteur relu (voir OperateurCourant) et, sans magasin
 * actif, la fiche retient un magasin d'écriture nul, « l'espace de la
 * société » (voir Fournisseur::booted()). L'archivage et la restauration
 * écrivent leur date, leur auteur et ce magasin nul dans une seule mise à
 * jour : la base refuse tout changement de cette date qui ne vient pas
 * d'une écriture hors d'un magasin au nom du propriétaire ou d'un
 * administrateur actif coché (voir
 * GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE). Chaque geste
 * s'inscrit au journal d'audit de la société, dans sa chaîne propre (hors
 * magasin).
 *
 * Une société sans magasin n'achète rien : elle n'a aucune fiche, et la
 * création lui est refusée (REFUS_SANS_MAGASIN).
 *
 * Un SIRET qu'une autre personne vient d'enregistrer dans la société est
 * refusé comme par la validation du formulaire, jamais par une erreur de
 * la base (voir DoublonDUneFiche). La modification n'écrit que les
 * corrections de son auteur, et refuse celle qui porte sur un attribut
 * qu'une autre personne a changé depuis que le formulaire a lu la fiche
 * (voir FicheLue). Une fiche archivée se modifie aussi, depuis l'espace de
 * la société seulement, et reste archivée : la modification n'écrit ni sa
 * date d'archivage ni son auteur d'archivage, et la base la laisse passer
 * parce que cette date ne change pas (voir
 * GardesDesCabinets::FOURNISSEURS_ARCHIVES_PAR_LA_SOCIETE). Une
 * modification qui ne change rien de ce que retient le journal d'audit
 * (aucune correction, ou des corrections qu'une autre personne a déjà
 * faites) n'écrit rien, ni son auteur ni l'espace de la société : chaque
 * écriture de la fiche hors d'un magasin a ainsi son entrée au journal
 * d'audit de la société, au nom de son auteur, ce que vérifie la
 * vérification de l'isolation de chaque nuit (voir
 * ControlesDeLaBase::fichesEcritesHorsDUnMagasin()).
 */
class GererLesFournisseursDeLaSocieteAction
{
    public const REFUS_INTROUVABLE = 'Ce fournisseur n\'existe pas dans la société.';

    public const REFUS_SANS_MAGASIN = 'Une société sans magasin n\'a aucun fournisseur : ses fiches naissent avec les achats de son premier magasin.';

    public const REFUS_DEJA_ARCHIVE = 'Ce fournisseur est déjà archivé.';

    public const REFUS_PAS_ARCHIVE = 'Ce fournisseur n\'est pas archivé : il n\'a rien à restaurer.';

    public const REFUS_PERIMEE = 'Ce fournisseur a été modifié par une autre personne depuis que vous l\'avez ouvert : rechargez la page pour repartir de la fiche actuelle, puis refaites votre correction.';

    public function __construct(
        private readonly LecteurDesDroits $lecteur,
        private readonly OperateurCourant $operateur,
        private readonly JournalAudit $journalAudit,
    ) {}

    /**
     * @param  array<string, mixed>  $attributs  ceux du formulaire
     *
     * @throws AuthorizationException
     * @throws LogicException
     */
    public function creer(User $auteur, Societe $societe, array $attributs): Fournisseur
    {
        return $this->sousVerrou($societe, $auteur, 'create', Fournisseur::class, function (User $compte) use ($societe, $attributs): Fournisseur {
            if (! Magasin::query()->where('societe_id', CleDuModele::de($societe))->exists()) {
                throw new LogicException(self::REFUS_SANS_MAGASIN);
            }

            $fiche = (new Fournisseur($attributs))->noterSonAuteur($compte);
            $this->operateur->pendant($compte, fn (): bool => $fiche->save());
            $this->journalAudit->inscrire(ActionAuditee::FournisseurCree, $compte, null, null, $fiche->only(Fournisseur::CHAMPS_AUDITES), $fiche);

            return $fiche;
        });
    }

    /**
     * @param  array<string, mixed>  $ficheLue  la fiche telle que le formulaire l'a lue (voir FicheLue::valeurs())
     * @param  array<string, mixed>  $saisie  les attributs que le formulaire envoie
     *
     * @throws AuthorizationException
     * @throws LogicException
     */
    public function modifier(User $auteur, Societe $societe, Fournisseur $fiche, array $ficheLue, array $saisie): Fournisseur
    {
        $lue = FicheLue::depuis(Fournisseur::class, $ficheLue);
        $corrections = $lue->corrections($saisie);

        return $this->sousVerrou($societe, $auteur, 'updateAny', Fournisseur::class, function (User $compte) use ($societe, $fiche, $lue, $corrections): Fournisseur {
            $relue = $this->relire($fiche);

            $this->lecteur->exigerDansLaSociete($compte, 'update', $societe, $relue);
            $lue->refuserUneCorrectionPerimee($relue, $corrections, self::REFUS_PERIMEE);

            $avant = $relue->only(Fournisseur::CHAMPS_AUDITES);
            $apres = $relue->fill($corrections)->only(Fournisseur::CHAMPS_AUDITES);

            if ($apres === $avant) {
                return $relue;
            }

            $this->operateur->pendant($compte, fn (): bool => $relue->noterSonAuteur($compte)->save());
            $this->journalAudit->inscrireLesChangements(ActionAuditee::FournisseurModifie, $compte, null, $avant, $apres, $relue);

            return $relue;
        });
    }

    /**
     * @throws AuthorizationException
     * @throws LogicException
     */
    public function archiver(User $auteur, Societe $societe, Fournisseur $fiche): void
    {
        $this->changerLArchivage($auteur, $societe, $fiche, 'delete', ActionAuditee::FournisseurArchive);
    }

    /**
     * @throws AuthorizationException
     * @throws LogicException
     */
    public function restaurer(User $auteur, Societe $societe, Fournisseur $fiche): void
    {
        $this->changerLArchivage($auteur, $societe, $fiche, 'restore', ActionAuditee::FournisseurRestaure);
    }

    /**
     * Archive (date d'archivage posée) ou restaure (date effacée) la fiche
     * relue, par un seul save() qui écrit aussi son auteur, son nom figé et
     * le magasin nul de l'espace de la société (voir Fournisseur::booted()),
     * jamais par delete(), dont la mise à jour n'écrit que ses dates : la
     * garde de la base lit ainsi l'auteur de ce geste, pas celui d'une
     * écriture précédente.
     *
     * @param  'delete'|'restore'  $question
     *
     * @throws AuthorizationException
     * @throws LogicException
     */
    private function changerLArchivage(User $auteur, Societe $societe, Fournisseur $fiche, string $question, ActionAuditee $action): void
    {
        $this->sousVerrou($societe, $auteur, 'deleteAny', Fournisseur::class, function (User $compte) use ($societe, $fiche, $question, $action): null {
            $relue = $this->relire($fiche);

            if ($question === 'delete' && $relue->trashed()) {
                throw new LogicException(self::REFUS_DEJA_ARCHIVE);
            }

            if ($question === 'restore' && ! $relue->trashed()) {
                throw new LogicException(self::REFUS_PAS_ARCHIVE);
            }

            $this->lecteur->exigerDansLaSociete($compte, $question, $societe, $relue);

            $archivee = $question === 'delete' ? $relue->freshTimestamp() : null;
            $this->operateur->pendant($compte, fn (): bool => $relue->noterSonAuteur($compte)->forceFill([$relue->getDeletedAtColumn() => $archivee])->save());
            $this->journalAudit->inscrire($action, $compte, null, null, $relue->only(['nom', 'siret']), $relue);

            return null;
        });
    }

    /**
     * La fiche, relue sous verrou dans la société active (SocieteScope),
     * archivée comprise : celle d'une autre société, ou que la société n'a
     * plus, est introuvable.
     *
     * @throws LogicException
     */
    private function relire(Fournisseur $fiche): Fournisseur
    {
        return Fournisseur::withTrashed()->whereKey($fiche->getKey())->lockForUpdate()->first()
            ?? throw new LogicException(self::REFUS_INTROUVABLE);
    }

    /**
     * La société, relue sous un verrou partagé et refusée en lecture seule,
     * puis posée seule dans le contexte (sans magasin actif) ; l'auteur,
     * relu sous verrou, doit pouvoir faire ce geste (voir FournisseurPolicy) ;
     * puis le geste, dans la même transaction.
     *
     * @template TResultat
     *
     * @param  Closure(User): TResultat  $geste
     * @return TResultat
     *
     * @throws AuthorizationException
     * @throws LogicException
     */
    private function sousVerrou(Societe $societe, User $auteur, string $question, string $cible, Closure $geste): mixed
    {
        try {
            return DB::transaction(function () use ($societe, $auteur, $question, $cible, $geste) {
                $verrouillee = Societe::query()->whereKey(CleDuModele::de($societe))->sharedLock()->firstOrFail();

                if ($verrouillee->estEnLectureSeule()) {
                    throw new LogicException($this->refusEnLectureSeule($verrouillee));
                }

                return app(TenantContext::class)->runAsSociete($verrouillee, function () use ($verrouillee, $auteur, $question, $cible, $geste) {
                    $compte = $this->lecteur->exigerDansLaSocieteSousVerrou($auteur, $question, $verrouillee, $cible);

                    return $geste($compte);
                });
            });
        } catch (UniqueConstraintViolationException $doublon) {
            throw DoublonDUneFiche::refus(Fournisseur::class, $doublon);
        }
    }

    private function refusEnLectureSeule(Societe $societe): string
    {
        $motif = $societe->estClose()
            ? 'L\'inscription de votre société est close'
            : 'Votre société est '.mb_strtolower($societe->statut->getLabel());

        return "{$motif} : seules la consultation et les téléchargements restent possibles.";
    }
}
