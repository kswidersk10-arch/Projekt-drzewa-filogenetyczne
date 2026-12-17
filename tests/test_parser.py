import pytest
from function.parsuj_drzewo import parsuj_drzewo


@pytest.mark.parametrize("napis",[
    "(a,,b)","a,b);",
    "((a,b);",
    "(a,b);(c,d);",
    "(a,b,c;",
    "((a,b),b,);",
    "(a,b),c);"
])

def test_błędne_drzewo(napis):
    with pytest.raises(ValueError):
        parsuj_drzewo(napis)

@pytest.mark.parametrize("napis, etykiety", [
    ("(a,b);", ["a", "b"]),
    ("(c,d,e);", ["c", "d", "e"]),
    ("(abc,def);", ["abc", "def"])
])
def test_proste_drzewo(napis, etykiety):
    wynik = parsuj_drzewo(napis)

    assert wynik.etykieta is None
    assert len(wynik.dzieci) == len(etykiety)

    for i in range(len(etykiety)):
        assert wynik.dzieci[i].etykieta == etykiety[i]

@pytest.mark.parametrize("napis, liczba_dzieci", [
    ("(a,b);", 2),
    ("(a,b,c);", 3),
    ("((a,b),c);", 2),
    ("((a,b),(c,d));", 2),
    ("(c,(b,(a)));", 2)
])
def test_liczba_dzieci(napis, liczba_dzieci):
    wynik = parsuj_drzewo(napis)

    assert wynik.etykieta is None
    assert len(wynik.dzieci) == liczba_dzieci

def test_liść():
    napis = "a;"
    wynik = parsuj_drzewo(napis)
    assert wynik.etykieta == "a"
    assert wynik.dzieci is None
