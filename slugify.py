"""Transformation de texte en slug."""

import re
import unicodedata

_TRANSLITTERATION = str.maketrans(
    {"œ": "oe", "æ": "ae", "ß": "ss", "ø": "o", "ł": "l", "đ": "d"}
)


def slugify(texte: str) -> str:
    """Transforme un texte en slug : minuscules, sans accents, séparé par des tirets.

    Args:
        texte: le texte à transformer.

    Returns:
        Le slug (chaîne vide si le texte n'a aucun caractère alphanumérique).

    Raises:
        TypeError: si ``texte`` n'est pas une ``str``.
    """
    if not isinstance(texte, str):
        raise TypeError("texte doit être une str")
    minuscules = texte.lower().translate(_TRANSLITTERATION)
    decompose = unicodedata.normalize("NFKD", minuscules)
    sans_accents = "".join(c for c in decompose if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", sans_accents).strip("-")
