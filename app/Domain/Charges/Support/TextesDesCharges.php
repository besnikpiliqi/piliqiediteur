<?php

namespace App\Domain\Charges\Support;

use App\Domain\Calendrier\Calendrier;

/**
 * Les mots communs de la page des charges et de son état téléchargeable
 * (voir PageDesCharges et EtatDesCharges) : le nom des charges qui ne sont
 * d'aucun magasin, et le mois « AAAA-MM » en toutes lettres, abrégé ou
 * après « de », élidé devant une voyelle, que les phrases du crédit de TVA
 * et le téléchargement des documents par période reprennent.
 */
final class TextesDesCharges
{
    public const TOUTE_LA_SOCIETE = 'Toute la société';

    /** Les mois abrégés de l'en-tête du tableau des mois. */
    private const ABREVIATIONS_DES_MOIS = ['Janv.', 'Févr.', 'Mars', 'Avr.', 'Mai', 'Juin', 'Juil.', 'Août', 'Sept.', 'Oct.', 'Nov.', 'Déc.'];

    /**
     * Le mois « AAAA-MM » en toutes lettres (« mars 2026 »), tel quel s'il
     * n'est pas un mois.
     */
    public static function nomDuMois(string $mois): string
    {
        return preg_match('/^(\d{4})-(0[1-9]|1[0-2])$/D', $mois, $parties) === 1
            ? mb_strtolower(Calendrier::nomDuMois((int) $parties[2])).' '.$parties[1]
            : $mois;
    }

    /**
     * Le nom d'un mois en minuscules (« mars 2026 », voir nomDuMois()),
     * après « de », élidé devant une voyelle : « de mars 2026 », « d'avril
     * 2026 », « d'août 2026 », « d'octobre 2025 ». La seule écriture de
     * PILIQI pour un mois après « de ».
     */
    public static function apresDe(string $nomDuMois): string
    {
        return (preg_match('/^[aeiou]/u', $nomDuMois) === 1 ? 'd\'' : 'de ').$nomDuMois;
    }

    /**
     * L'abréviation du mois « AAAA-MM » dans l'en-tête du tableau des mois
     * (« Janv. », « Févr. »…), tel quel s'il n'est pas un mois.
     */
    public static function abregeDuMois(string $mois): string
    {
        return preg_match('/^\d{4}-(0[1-9]|1[0-2])$/D', $mois, $parties) === 1
            ? self::ABREVIATIONS_DES_MOIS[(int) $parties[1] - 1]
            : $mois;
    }

    /**
     * Un texte qui commence par une minuscule (« année 2026 »).
     */
    public static function enMinuscule(string $texte): string
    {
        return mb_strtolower(mb_substr($texte, 0, 1)).mb_substr($texte, 1);
    }
}
