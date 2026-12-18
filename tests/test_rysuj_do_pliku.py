import pytest
from function.rysuj_do_pliku import *
from function.parsuj_drzewo import parsuj_drzewo

@pytest.fixture(scope="module")
def proste_drzewo():
    drzewo = parsuj_drzewo("(c,(a,b));")
    return drzewo

def test_proste_drzewo(proste_drzewo):
    liscie = wspolrzedneX_lisci(proste_drzewo)
    assert  liscie == ["c", "a", "b"]
    assert wspolrzednaX_wezla(proste_drzewo,liscie) == 0.75
    assert wspolrzednaY_wezla(proste_drzewo) == 2
    punkty = []
    assert wspolrzedne_wezlow(proste_drzewo,punkty,liscie) == [(0.75,2,None),(0,0,"c"),(1.5,1,None),(1,0,"a"),(2,0,"b")]
    x = []
    y = []
    x,y = wspolrzedne_linii(proste_drzewo,liscie,x,y)
    assert x == [0.75,0,None,0.75,1.5,None,1.5,1,None,1.5,2,None]
    assert y == [2,0,None,2,1,None,1,0,None,1,0,None]


@pytest.fixture(scope="module")
def lisc():
    drzewo = parsuj_drzewo("a;")
    return drzewo

def test_lisc(lisc):
    liscie = wspolrzedneX_lisci(lisc)
    assert liscie == ["a"]
    assert wspolrzednaX_wezla(lisc, liscie ) == 0
    assert wspolrzednaY_wezla(lisc) == 0
    punkty = []
    assert wspolrzedne_wezlow(lisc, punkty, liscie) == [(0,0,"a")]
    x = []
    y = []
    x, y = wspolrzedne_linii(lisc,liscie ,x,y)
    assert x == []
    assert y == []

@pytest.fixture(scope="module")
def złożone_drzewo():
    drzewo = parsuj_drzewo("(a,(b,(c,d),e));")
    return drzewo

def test_złożone_drzewo(złożone_drzewo):
    liscie = wspolrzedneX_lisci(złożone_drzewo)
    assert liscie == ["a","b","c","d","e"]
    assert wspolrzednaX_wezla(złożone_drzewo,liscie) == 1.25
    assert wspolrzednaY_wezla(złożone_drzewo) == 3
    punkty = []
    assert wspolrzedne_wezlow(złożone_drzewo,punkty,liscie) == [(1.25,3,None),(0,0,"a"),(2.5,2,None),(1,0,"b"),(2.5,1,None),(2,0,"c"),(3,0,"d"),(4,0,"e")]
    x = []
    y = []
    x, y = wspolrzedne_linii(złożone_drzewo,liscie,x,y)
    assert x == [1.25,0,None,1.25,2.5,None,2.5,1,None,2.5,2.5,None,2.5,2,None,2.5,3,None,2.5,4,None]
    assert y == [3,0,None,3,2,None,2,0,None,2,1,None,1,0,None,1,0,None,2,0,None]