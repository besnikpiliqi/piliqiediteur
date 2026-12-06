<?php

namespace App\Domain\Tenancy\Concerns;

use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Scopes\SocieteScope;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Domain\Tenancy\Support\ValeursLues;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\SoftDeletes;
use Illuminate\Database\Eloquent\SoftDeletingScope;
use Illuminate\Database\Query\Builder as QueryBuilder;
use Illuminate\Validation\Rule;
use Illuminate\Validation\Rules\Exists;
use LogicException;

/**
 * À appliquer sur tout modèle de données propre à une société, qui
 * n'appartient à aucun magasin en particulier : le journal d'audit, les
 * vérifications de la société...
 *
 * Deux garanties, comme BelongsToMagasin :
 *  1. Lecture : SocieteScope filtre toute requête par la société active.
 *  2. Écriture : societe_id est TOUJOURS celui de la société active à la
 *     création, quelle que soit la valeur reçue : il ne figure jamais dans
 *     $fillable, et un identifiant forcé dans une requête ne rattache
 *     jamais rien à une autre société.
 *
 * Un identifiant choisi dans un formulaire se valide avec
 * regleExisteDansLaSociete(), jamais avec une règle « exists » nue. Une
 * action qui reçoit une fiche déjà chargée la relit avec
 * relueDansLaSociete() avant toute écriture : SocieteScope filtre les
 * requêtes, jamais un objet reçu, que son appelant (tâche, commande, API) a
 * pu charger dans une autre société ou dont il a pu changer le societe_id en
 * mémoire. Un fournisseur est le premier modèle de société proposé dans les
 * magasins : un produit ou une facture d'achat le visent par une clé
 * composée (societe_id, …) → (societe_id, id) (voir
 * PorteLaSocieteDeSonMagasin).
 *
 * Une adresse qui désigne une de ses fiches par une clé que la base ne
 * peut pas lire ne désigne rien (404, voir RefuseUneCleIllisible).
 *
 * Sa société n'est jamais nulle : societe_id ne l'est jamais dans les
 * tables de ces modèles, sa clé étrangère vise une société, qu'aucune
 * société ne s'efface (voir DeclencheursDeProtection::sansSuppression())
 * et que Societe n'a aucun scope global.
 *
 * @property-read Societe $societe
 */
trait BelongsToSociete
{
    use RefuseUneCleIllisible;

    public static function bootBelongsToSociete(): void
    {
        static::addGlobalScope(new SocieteScope);

        static::creating(function (Model $model): void {
            $model->setAttribute('societe_id', CleDuModele::de(app(TenantContext::class)->societe()));
        });
    }

    /**
     * La société d'une donnée se lit toujours en entier, même avant son
     * enregistrement : les droits la comparent strictement à celle du
     * compte (voir EntreeAuditPolicy).
     */
    public function initializeBelongsToSociete(): void
    {
        $this->mergeCasts(['societe_id' => 'integer']);
    }

    /**
     * @return BelongsTo<Societe, $this>
     */
    public function societe(): BelongsTo
    {
        return $this->belongsTo(Societe::class);
    }

    /**
     * La fiche reçue, relue par sa clé dans la société active
     * (SocieteScope), fiches archivées comprises si le modèle s'archive :
     * une facture d'achat déjà rattachée à un fournisseur archivé depuis se
     * modifie encore (voir ModifierFactureAchatAction). Seule la fiche relue
     * sert ensuite : ni le societe_id qu'elle porte en mémoire, ni ses
     * autres attributs ne sont crus.
     *
     * @throws LogicException avec $refus, quand la fiche n'est pas une fiche de la société active
     */
    public static function relueDansLaSociete(self $fiche, string $refus): static
    {
        $requete = static::query();

        if (in_array(SoftDeletes::class, class_uses_recursive(static::class), true)) {
            $requete->withoutGlobalScope(SoftDeletingScope::class);
        }

        return $requete->whereKey($fiche->getKey())->first() ?? throw new LogicException($refus);
    }

    /**
     * La règle « exists » d'un identifiant de ce modèle choisi dans un
     * formulaire : une fiche de la société active, et pas une fiche
     * archivée -- ou, avec $parmi, l'une des fiches de cette requête. La
     * validation interroge la table sans passer par SocieteScope : une
     * règle « exists » nue accepterait l'identifiant d'une fiche d'une
     * autre société, et révélerait lesquels existent.
     *
     * @param  Builder<static>|null  $parmi
     */
    public static function regleExisteDansLaSociete(?Builder $parmi = null): Exists
    {
        $modele = static::query()->getModel();
        $regle = Rule::exists($modele->getTable(), $modele->getKeyName())
            ->where('societe_id', CleDuModele::de(app(TenantContext::class)->societe()));

        if ($parmi !== null) {
            return $regle->where(fn (QueryBuilder $fiches): QueryBuilder => $fiches->whereIn($modele->getKeyName(), $parmi->select($modele->getQualifiedKeyName())));
        }

        return method_exists($modele, 'getDeletedAtColumn')
            ? $regle->whereNull(ValeursLues::texte($modele->getDeletedAtColumn()))
            : $regle;
    }
}
