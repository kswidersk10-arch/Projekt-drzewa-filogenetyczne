from io import StringIO
from Bio import Phylo
import pytest

from function.Zmiana_etykiet import Zmiana_etykiet


def _nazwy_lisci(newick: str) -> list[str]:
    drzewo = Phylo.read(StringIO(newick), "newick")
    return [lisc.name for lisc in drzewo.get_terminals()]


def test_zmiana_etykiet_podmienia_istniejacy_lisc():
    wejscie = "((a,c),b);"

    wynik = Zmiana_etykiet(wejscie, "a", "z")

    assert _nazwy_lisci(wynik) == ["z", "c", "b"]
    assert wynik.endswith(";")


def test_zmiana_etykiet_zatrzymuje_sie_na_pierwszym_dopasowaniu():
    wejscie = "((a,a),b);"

    wynik = Zmiana_etykiet(wejscie, "a", "z")

    assert _nazwy_lisci(wynik) == ["z", "a", "b"]


def test_zmiana_etykiet_nie_zmienia_wezla_wewnetrznego_ani_czesci_nazwy():
    wejscie = "((gatunek_a,b),c);"

    with pytest.raises(ValueError, match="Nie znaleziono liścia o etykiecie 'a'"):
        Zmiana_etykiet(wejscie, "a", "z")


def test_zmiana_etykiet_brak_lisci_rzuca_value_error():
    wejscie = "((a,c),b);"

    with pytest.raises(ValueError, match="Nie znaleziono liścia o etykiecie 'x'"):
        Zmiana_etykiet(wejscie, "x", "z")


def test_zmiana_etykiet_niepoprawny_newick_rzuca_wyjatek():
    with pytest.raises(Exception):
        Zmiana_etykiet("niepoprawne_drzewo", "a", "z")