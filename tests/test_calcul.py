import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from calcul import mediane, moyenne, somme_paire


def test_liste_vide():
    assert somme_paire([]) == 0


def test_que_des_impairs():
    assert somme_paire([1, 3, 5, 7]) == 0


def test_melange():
    assert somme_paire([1, 2, 3, 4, 5, 6]) == 12


def test_liste_avec_zero():
    # 0 est pair et ne change pas la somme
    assert somme_paire([0, 1, 2, 3]) == 2
    assert somme_paire([0]) == 0


def test_nombres_negatifs():
    assert somme_paire([-2, -3, -4, 5, 0]) == -6


def test_moyenne_simple():
    assert moyenne([1, 2, 3, 4]) == 2.5


def test_moyenne_un_element():
    assert moyenne([7.5]) == 7.5


def test_moyenne_negatifs():
    assert moyenne([-2, 2, -4, 4]) == 0


def test_moyenne_liste_vide():
    with pytest.raises(ValueError):
        moyenne([])


def test_mediane_impair():
    assert mediane([3, 1, 2]) == 2


def test_mediane_pair():
    assert mediane([4, 1, 3, 2]) == 2.5


def test_mediane_un_element():
    assert mediane([5]) == 5


def test_mediane_negatifs():
    assert mediane([-5, -1, -3]) == -3


def test_mediane_liste_vide():
    with pytest.raises(ValueError, match="vide"):
        mediane([])


def test_mediane_ne_modifie_pas_la_liste():
    donnees = [3, 1, 2]
    mediane(donnees)
    assert donnees == [3, 1, 2]


def test_mediane_doublons():
    assert mediane([2, 2, 2, 2]) == 2
    assert mediane([1, 1, 2]) == 1
    assert mediane([1, 2, 2, 3]) == 2


def test_mediane_flottants():
    assert mediane([0.1, 0.2]) == pytest.approx(0.15)


def test_mediane_nan_leve_valueerror():
    with pytest.raises(ValueError, match="NaN"):
        mediane([1.0, float("nan"), 3.0])
    with pytest.raises(ValueError, match="NaN"):
        mediane([float("nan")])


def test_mediane_infinis():
    inf = float("inf")
    assert mediane([inf, inf]) == inf
    assert mediane([-inf, -inf]) == -inf
    assert mediane([1, 2, inf]) == 2
    assert math.isnan(mediane([-inf, inf]))


def test_mediane_type_de_retour():
    # impair : l'élément est renvoyé tel quel (int reste int)
    assert type(mediane([1, 2, 3])) is int
    # pair : division, donc toujours float, même si le résultat est entier
    assert type(mediane([1, 3])) is float
    assert type(mediane([2, 2])) is float


def test_mediane_tuple():
    assert mediane((3, 1, 2)) == 2
