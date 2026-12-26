"""Expression des anciens noms de l'abonnement par formules, commune aux outils de la vague B et à leur contrôle.
Hors : « formule d'arrondi », « formule à prix unique », « formule de tableur », « formule de calcul »."""
import re

ANCIENNE_FORMULE = re.compile(
    r"[Ff]ormule de base(?: de la société)? (?:Simple|Essentielle|Étendue|Complète)\b"
    r"|[Ff]ormules? (?:Simple|Essentielle|Étendue|Complète|[Pp]ropres?|de base)\b"
    r"|\b(?:Simple|Essentielle|Étendue|Complète) · (?:chaque mois|à l'année)"
    r"|(?:\b[Ll]a |\b[Ll]' ?|\b[Àà] la |\b[Dd]e la |\b[Dd]e l' ?|\bdans la |\bhors de la )(?:Simple|Essentielle|Étendue|Complète)\b"
    r"|\b(?:Simple|Essentielle|Étendue|Complète) (?:· )?\d+ € HT"
    r"|[Cc]hanger (?:votre|de|la) formule"
    r"|[Vv]otre formule\b|[Ss]a formule\b|[Cc]haque formule\b"
    r"|(?<!désamorce )\b[LlDd]es formules\b(?! d'arrondi| de tableur)|[Qq]uatre formules|\b[Tt]rois formules\b(?! d'arrondi)|formule légère"
    r"|\b(?:[Ll]a|[Uu]ne|[Nn]ouvelle|[Aa]utre|de|[Cc]ette) formule\b(?! d'arrondi| à prix unique| de tableur| de calcul)"
    r"|[Ff]ormule ou options")
