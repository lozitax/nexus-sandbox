import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from calcul import ecart_type, etendue, mediane, moyenne, somme_paire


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


def test_mediane_impaire():
    assert mediane([1, 2, 3]) == 2


def test_mediane_paire():
    assert mediane([1, 2, 3, 4]) == 2.5


def test_mediane_non_triee():
    assert mediane([9, 1, 5, 3, 7]) == 5
    assert mediane([4, 1, 3, 2]) == 2.5


def test_mediane_un_element():
    assert mediane([7.5]) == 7.5


def test_mediane_negatifs():
    assert mediane([-5, -1, -3]) == -3
    assert mediane([-4, -2, 2, 4]) == 0


def test_mediane_liste_vide():
    with pytest.raises(ValueError):
        mediane([])


def test_mediane_ne_modifie_pas_la_liste():
    donnees = [3, 1, 2]
    mediane(donnees)
    assert donnees == [3, 1, 2]


def test_etendue_simple():
    assert etendue([1, 5, 3]) == 4


def test_etendue_non_triee():
    assert etendue([9, 1, 5, 3, 7]) == 8


def test_etendue_un_element():
    assert etendue([7.5]) == 0


def test_etendue_valeurs_identiques():
    assert etendue([4, 4, 4]) == 0


def test_etendue_negatifs():
    assert etendue([-5, -1]) == 4
    assert etendue([-3, 2]) == 5


def test_etendue_flottants():
    assert etendue([0.1, 0.4, 0.2]) == pytest.approx(0.3)


def test_etendue_liste_vide():
    with pytest.raises(ValueError):
        etendue([])


def test_etendue_ne_modifie_pas_la_liste():
    donnees = [3, 1, 2]
    etendue(donnees)
    assert donnees == [3, 1, 2]


def test_ecart_type_simple():
    assert ecart_type([2, 4, 4, 4, 5, 5, 7, 9]) == 2


def test_ecart_type_valeurs_identiques():
    assert ecart_type([5, 5, 5]) == 0


def test_ecart_type_un_element():
    assert ecart_type([3.5]) == 0


def test_ecart_type_negatifs():
    assert ecart_type([-1, 1]) == 1


def test_ecart_type_non_entier():
    assert ecart_type([1, 2, 3, 4]) == pytest.approx(1.118033988749895)


def test_ecart_type_liste_vide():
    with pytest.raises(ValueError):
        ecart_type([])
