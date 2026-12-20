import pytest
from function.konwertuj import konwertuj
from function.parsuj_biopython import parsuj_biopython

@pytest.mark.parametrize("napis, liczba_dzieci", [
    ("(a,b);", 2),
    ("(a,b,c);", 3),
    ("((a,b),c);", 2),
    ("((a,b),(c,d));", 2),
    ("(c,(b,(a)));", 2)
])

def test_liczba_dzieci(napis, liczba_dzieci):
    drzewo = parsuj_biopython(napis)
    wynik = konwertuj(drzewo.root)
    assert len(wynik.dzieci) == liczba_dzieci

def test_liść():
    drzewo = parsuj_biopython("a;")
    wynik = konwertuj(drzewo.root)
    assert wynik.etykieta == "a"
    assert wynik.dzieci is None

def test_proste_drzewo():
    drzewo = parsuj_biopython("(aa,bb,cc);")
    wynik = konwertuj(drzewo.root)
    assert wynik.etykieta is None
    assert len(wynik.dzieci) == 3
    assert wynik.dzieci[0].etykieta == "aa"
    assert wynik.dzieci[1].etykieta == "bb"
    assert wynik.dzieci[2].etykieta == "cc"

def test_drzewo_zagnieżdżone():
    drzewo = parsuj_biopython("(a,(b,c));")
    wynik = konwertuj(drzewo.root)
    assert wynik.etykieta is None
    assert len(wynik.dzieci) == 2
    assert wynik.dzieci[0].etykieta == "a"
    assert wynik.dzieci[1].etykieta is None
    assert len(wynik.dzieci[1].dzieci) == 2
    assert wynik.dzieci[1].dzieci[0].etykieta == "b"
    assert wynik.dzieci[1].dzieci[1].etykieta == "c"

def test_większe_drzewo():
    drzewo = parsuj_biopython("((a,b),((c,d),e));")
    wynik = konwertuj(drzewo.root)
    assert wynik.etykieta is None
    assert len(wynik.dzieci) == 2
    assert len(wynik.dzieci[0].dzieci) == 2
    assert len(wynik.dzieci[1].dzieci) == 2
    assert wynik.dzieci[0].dzieci[0].etykieta == "a"
    assert wynik.dzieci[0].dzieci[1].etykieta == "b"
    assert len(wynik.dzieci[1].dzieci[0].dzieci) == 2
    assert wynik.dzieci[1].dzieci[1].etykieta == "e"
    assert wynik.dzieci[1].dzieci[0].dzieci[0].etykieta == "c"
    assert wynik.dzieci[1].dzieci[0].dzieci[1].etykieta == "d"
