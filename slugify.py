"""Transformation de texte en slug."""

import re
import unicodedata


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
    decompose = unicodedata.normalize("NFKD", texte.lower())
    sans_accents = "".join(c for c in decompose if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", sans_accents).strip("-")
