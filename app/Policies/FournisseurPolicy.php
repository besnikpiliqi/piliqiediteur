<?php

namespace App\Policies;

use App\Domain\Authorization\AutorisationsSociete;
use App\Domain\Authorization\PermissionRegistry;
use App\Domain\Contacts\Models\Fournisseur;
use App\Domain\Tenancy\Services\TenantContext;
use App\Domain\Tenancy\Support\CleDuModele;
use App\Models\User;

/**
 * Un fournisseur ne se supprime pas : il s'archive (delete(), SoftDeletes)
 * et se restaure (restore()). Un fournisseur est de la société et se
 * propose dans chacun de ses magasins ; la policy se pose dans deux
 * contextes :
 * - un magasin actif : la fiche est de sa société (voir
 *   MagasinPolicy::appartientALaSocieteDuMagasinActif()), les droits du
 *   compte se lisent dans ce magasin, il crée et modifie la fiche, et
 *   jamais il ne l'archive ni ne la restaure : seule la société archive
 *   (décision de l'éditeur du 06/12/2026) ; modifier la fiche exige
 *   « Fournisseurs : voir » en plus de « Fournisseurs : modifier »
 *   (décision de l'éditeur du 06/12/2026) ;
 * - l'espace de la société, sans magasin actif : la fiche est de cette
 *   société, que le compte administre (le propriétaire, ou
 *   l'administrateur coché « Gérer les fournisseurs de la société », voir
 *   AutorisationsSociete::FOURNISSEURS_GERER), et il lit, crée, modifie
 *   (une fiche archivée aussi, qui le reste), archive et restaure ; dans
 *   une société en lecture seule (suspendue, résiliée, révoquée,
 *   inscription close), ControleDesDroits ne lui laisse que la lecture,
 *   avant toute policy. Un cabinet, un
 *   expert-comptable de la société et tout autre compte y sont refusés.
 */
class FournisseurPolicy extends MagasinPolicy
{
    public function viewAny(User $user): bool
    {
        return $this->gereLesFournisseursDeLaSociete($user) || $user->can(PermissionRegistry::FOURNISSEUR_VIEW);
    }

    public function view(User $user, Fournisseur $fournisseur): bool
    {
        return ($this->deLaSocieteDeLEspace($fournisseur) && $this->gereLesFournisseursDeLaSociete($user))
            || ($this->appartientALaSocieteDuMagasinActif($fournisseur) && $user->can(PermissionRegistry::FOURNISSEUR_VIEW));
    }

    public function create(User $user): bool
    {
        return $this->gereLesFournisseursDeLaSociete($user) || $user->can(PermissionRegistry::FOURNISSEUR_CREATE);
    }

    /**
     * Modifier : dans un magasin, une fiche de la société qui n'est pas
     * archivée (un magasin ne montre ni ne modifie une fiche archivée) ;
     * dans l'espace de la société, toute fiche de la société, archivée
     * comprise, qui le reste après sa modification.
     */
    public function update(User $user, Fournisseur $fournisseur): bool
    {
        if ($this->deLaSocieteDeLEspace($fournisseur)) {
            return $this->updateAny($user);
        }

        return $this->appartientALaSocieteDuMagasinActif($fournisseur)
            && ! $fournisseur->trashed()
            && $this->updateAny($user);
    }

    /**
     * La première question que pose la modification d'une fiche à son
     * auteur relu sous verrou, avant de relire la fiche ; la fiche, relue,
     * repasse ensuite par update() (voir ModifierUneFicheAction). Dans un
     * magasin, « Fournisseurs : modifier » ne suffit pas : il faut aussi
     * « Fournisseurs : voir » (décision de l'éditeur du 06/12/2026), pour
     * le compte de la société comme pour celui d'un cabinet à qui le client
     * accorde l'une sans l'autre ; l'espace de la société passe par
     * « Gérer les fournisseurs de la société ».
     */
    public function updateAny(User $user): bool
    {
        return $this->gereLesFournisseursDeLaSociete($user)
            || ($user->can(PermissionRegistry::FOURNISSEUR_VIEW) && $user->can(PermissionRegistry::FOURNISSEUR_UPDATE));
    }

    /**
     * Archiver : l'espace de la société seul, jamais un magasin.
     */
    public function delete(User $user, Fournisseur $fournisseur): bool
    {
        return $this->deLaSocieteDeLEspace($fournisseur) && $this->gereLesFournisseursDeLaSociete($user);
    }

    /**
     * La première question que pose l'archivage ou la restauration d'une
     * fiche à son auteur relu sous verrou ; chaque fiche, relue, repasse
     * ensuite par delete() ou restore() (voir
     * GererLesFournisseursDeLaSocieteAction). Jamais dans un magasin :
     * aucun bouton d'archivage en masse n'y existe.
     */
    public function deleteAny(User $user): bool
    {
        return $this->gereLesFournisseursDeLaSociete($user);
    }

    /**
     * Restaurer défait l'archivage : le même geste, du même espace.
     */
    public function restore(User $user, Fournisseur $fournisseur): bool
    {
        return $this->deLaSocieteDeLEspace($fournisseur) && $this->gereLesFournisseursDeLaSociete($user);
    }

    /**
     * Jamais : une fiche ne s'efface pas, ses factures et ses produits la
     * gardent.
     */
    public function forceDelete(User $user, Fournisseur $fournisseur): bool
    {
        return false;
    }

    /**
     * Le contexte est l'espace d'une société, sans magasin actif, et la
     * fiche est de cette société.
     */
    private function deLaSocieteDeLEspace(Fournisseur $fournisseur): bool
    {
        $contexte = app(TenantContext::class);

        return ! $contexte->has() && $contexte->aUneSociete() && $fournisseur->societe_id === CleDuModele::de($contexte->societe());
    }

    /**
     * Le compte gère-t-il les fournisseurs de la société depuis son
     * espace : sans magasin actif, la société de l'espace est la sienne et
     * il a l'autorisation de société « Gérer les fournisseurs de la
     * société » (le propriétaire l'a sans case, jamais celui d'un cabinet ;
     * un expert-comptable de la société, un collaborateur, un membre ne
     * l'ont jamais) ?
     */
    private function gereLesFournisseursDeLaSociete(User $user): bool
    {
        $contexte = app(TenantContext::class);

        return ! $contexte->has()
            && $contexte->aUneSociete()
            && $contexte->societe()->getKey() === $user->societe_id
            && $user->aLAutorisationDeSociete(AutorisationsSociete::FOURNISSEURS_GERER);
    }
}
