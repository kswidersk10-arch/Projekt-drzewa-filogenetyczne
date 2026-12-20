import pytest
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
    assert drzewo.root is not None
    assert len(drzewo.root.clades) == liczba_dzieci

def test_liść():
    drzewo = parsuj_biopython("a;")
    assert drzewo.root.name == "a"
    assert len(drzewo.root.clades) == 0

def test_proste_drzewo():
    drzewo = parsuj_biopython("(a,b);")
    assert drzewo.root.name is None
    assert len(drzewo.root.clades) == 2
    for clade in drzewo.root.clades:
        assert clade.name == "a" or clade.name == "b"
        assert len(clade.clades) == 0

def test_drzewo_zagnieżdżone():
    drzewo = parsuj_biopython("((a,b),c);")
    assert drzewo.root.name is None
    assert len(drzewo.root.clades) == 2
    assert drzewo.root.clades[0].name is None
    assert drzewo.root.clades[1].name == "c"
    assert len(drzewo.root.clades[0].clades) == 2
    assert drzewo.root.clades[0].clades[0].name == "a"
    assert drzewo.root.clades[0].clades[1].name == "b"

def test_większe_drzewo():
    drzewo = parsuj_biopython("((a,b),((c,d),e));")
    assert drzewo.root.name is None
    assert len(drzewo.root.clades) == 2
    assert drzewo.root.clades[0].name is None
    assert drzewo.root.clades[1].name is None
    assert len(drzewo.root.clades[0].clades) == 2
    assert len(drzewo.root.clades[1].clades) == 2
    assert drzewo.root.clades[0].clades[0].name == "a"
    assert drzewo.root.clades[0].clades[1].name == "b"
    assert drzewo.root.clades[1].clades[0].name is None
    assert drzewo.root.clades[1].clades[1].name == "e"
    assert len(drzewo.root.clades[1].clades[0].clades) == 2
    assert len(drzewo.root.clades[1].clades[1].clades) == 0
    assert drzewo.root.clades[1].clades[0].clades[0].name == "c"
    assert drzewo.root.clades[1].clades[0].clades[1].name == "d"




