<?php

namespace App\Domain\Contacts\Support;

use App\Domain\Catalogue\Models\Service;
use App\Domain\Contacts\Models\Fournisseur;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\UniqueConstraintViolationException;
use LogicException;

/**
 * Une fiche que l'index unique de sa table arrête au moment de l'écrire :
 * le SIRET d'un fournisseur (societe_id, siret) qu'une autre personne vient
 * d'enregistrer dans la société, dans l'un de ses magasins, ou le nom d'un
 * service (magasin_id, nom_normalise) qu'elle vient d'enregistrer dans le
 * magasin, entre la validation du formulaire et l'écriture. Sa création (voir CreerUneFicheAction) comme sa
 * modification (voir ModifierUneFicheAction) le refusent comme la
 * validation du formulaire, avec un message, jamais par l'erreur de la
 * base ; le refus d'un SIRET est typé (SiretDeFournisseurDejaPris), que
 * chaque écran dit avec sa phrase. La référence d'un produit se refuse dans son modèle (voir
 * Produit::refuserUneReferencePriseEntreTemps()), et toute autre
 * violation remonte telle quelle.
 */
final class DoublonDUneFiche
{
    public const SIRET_PRIS = 'Ce SIRET est déjà celui d\'un autre fournisseur de la société, peut-être archivé : demandez à la société de le restaurer.';

    public const NOM_DE_SERVICE_PRIS = 'Un service de ce nom existe déjà dans le magasin : une autre personne vient de l\'enregistrer.';

    /**
     * Le refus à lever à la place de la violation de l'index unique, pour
     * une fiche de ce modèle.
     *
     * @param  class-string<Model>  $modele
     */
    public static function refus(string $modele, UniqueConstraintViolationException $doublon): LogicException|UniqueConstraintViolationException
    {
        return match ($modele) {
            Fournisseur::class => new SiretDeFournisseurDejaPris(self::SIRET_PRIS, $doublon),
            Service::class => new LogicException(self::NOM_DE_SERVICE_PRIS, previous: $doublon),
            default => $doublon,
        };
    }
}
