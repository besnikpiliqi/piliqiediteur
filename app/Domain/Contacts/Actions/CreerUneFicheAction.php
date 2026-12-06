<?php

namespace App\Domain\Contacts\Actions;

use App\Domain\Authorization\LecteurDesDroits;
use App\Domain\Authorization\OperateurCourant;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Catalogue\Models\Service;
use App\Domain\Contacts\Models\Client;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Contacts\Support\DoublonDUneFiche;
use App\Domain\Tenancy\Enums\ActionAuditee;
use App\Domain\Tenancy\Models\Magasin;
use App\Domain\Tenancy\Models\Societe;
use App\Domain\Tenancy\Services\JournalAudit;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\ValeurSimple;
use App\Models\User;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Database\UniqueConstraintViolationException;
use Illuminate\Support\Facades\DB;
use LogicException;

/**
 * Crée une fiche du magasin depuis un formulaire : un client (sa page, la
 * création rapide d'une vente, de la caisse ou du tableau des clients), un
 * fournisseur ou un service (la liste des services ; un service tapé à la
 * caisse passe par TrouverOuCreerServiceAction). Un produit ne se crée
 * jamais ainsi : il naît d'un achat ou d'un inventaire d'ouverture (voir
 * OrigineDesProduits).
 *
 * Dans une transaction, la ligne du magasin se relit sous un verrou
 * partagé : un magasin suspendu, fermé ou cédé, ou dont la société est en
 * lecture seule, ne crée plus rien (voir Magasin::verifierQuIlEstOuvert()),
 * et sa fermeture, qui verrouille cette ligne (voir FermerMagasinAction),
 * passe tout entière avant ou après la création. Puis son auteur, sous le
 * verrou de sa ligne (voir LecteurDesDroits) : il doit pouvoir créer cette
 * fiche (voir ClientPolicy, FournisseurPolicy et ServicePolicy), et, pour
 * fixer le prix de référence d'un nouveau service, fixer les prix (R2,
 * voir DerogationsDePrix). La fiche se crée à son nom (voir
 * OperateurCourant), dans le magasin actif (voir BelongsToMagasin) ; celle
 * d'un fournisseur, fiche de la société, nomme son auteur et le magasin où
 * elle naît (voir Fournisseur::noterSonAuteur()) et s'inscrit au journal
 * d'audit, dans la chaîne de ce magasin : la ligne de la société se
 * verrouille alors en tête de transaction, avant celle du magasin, dans
 * l'ordre des verrous de l'application (société, magasin, auteur ; voir
 * Societe::verrouillerAvantSonJournalDAudit()). Un SIRET de fournisseur
 * ou un nom de service qu'une autre personne vient d'enregistrer, dans la
 * société pour un fournisseur, dans le magasin pour un service, est
 * refusé comme par la validation du formulaire, jamais par une erreur de
 * la base (voir DoublonDUneFiche). Un fournisseur se crée aussi depuis
 * l'espace de la société (voir GererLesFournisseursDeLaSocieteAction).
 */
class CreerUneFicheAction
{
    public const REFUS_CLASSE = 'La fiche créée n\'est pas de la classe demandée.';

    public function __construct(
        private readonly LecteurDesDroits $lecteur,
        private readonly OperateurCourant $operateur,
        private readonly JournalAudit $journalAudit,
    ) {}

    /**
     * @template TFiche of Client|Fournisseur|Service
     *
     * @param  class-string<TFiche>  $classe
     * @param  array<string, mixed>  $attributs  ceux du formulaire
     * @return TFiche
     *
     * @throws AuthorizationException
     * @throws LogicException
     */
    public function handle(User $auteur, string $classe, array $attributs): Client|Fournisseur|Service
    {
        try {
            return DB::transaction(function () use ($auteur, $classe, $attributs) {
                $magasin = app(TenantContext::class)->magasin();

                if ($classe === Fournisseur::class) {
                    Societe::verrouillerAvantSonJournalDAudit(ValeurSimple::enEntier($magasin->getAttribute('societe_id')));
                }

                Magasin::query()->whereKey($magasin->getKey())->sharedLock()->firstOrFail()->verifierQuIlEstOuvert();
                $compte = $this->lecteur->exigerSousVerrou($auteur, 'create', $magasin, $classe);

                if ($classe === Service::class && filled($attributs['prix_ttc'] ?? null)) {
                    $this->lecteur->exiger($compte, PermissionRegistry::VENTE_REMISES_ET_PRIX, $magasin);
                }

                $fiche = $this->operateur->pendant($compte, fn () => $classe === Fournisseur::class
                    ? tap((new Fournisseur($attributs))->noterSonAuteur($compte))->save()
                    : $classe::query()->create($attributs));

                if (! $fiche instanceof $classe) {
                    throw new LogicException(self::REFUS_CLASSE);
                }

                if ($fiche instanceof Fournisseur) {
                    $this->journalAudit->inscrire(ActionAuditee::FournisseurCree, $compte, $magasin, null, $fiche->only(Fournisseur::CHAMPS_AUDITES), $fiche);
                }

                return $fiche;
            });
        } catch (UniqueConstraintViolationException $doublon) {
            throw DoublonDUneFiche::refus($classe, $doublon);
        }
    }
}
