"""Fonctions de calcul simples."""


def somme_paire(nombres: list[int]) -> int:
    """Renvoie la somme des nombres pairs de la liste.

    Args:
        nombres: liste d'entiers (positifs ou négatifs).

    Returns:
        La somme des entiers pairs, ou 0 si la liste est vide
        ou ne contient aucun nombre pair.
    """
    return sum(n for n in nombres if n % 2 == 0)


def moyenne(nombres: list[float]) -> float:
    """Renvoie la moyenne arithmétique de la liste.

    Args:
        nombres: liste de nombres.

    Returns:
        La moyenne des nombres.

    Raises:
        ValueError: si la liste est vide.
    """
    if not nombres:
        raise ValueError("la liste ne doit pas être vide")
    return sum(nombres) / len(nombres)
