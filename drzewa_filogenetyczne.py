#Załadowanie funkcji
from function.wczytywanie import wczytywanie
from function.parsuj_biopython import parsuj_biopython
from function.konwertuj import konwertuj
from function.rysuj_drzewo import rysuj_drzewo

if __name__ == "__main__":
    wczytane_drzewo = wczytywanie()
    print(wczytane_drzewo)
    drzewo = parsuj_biopython(wczytane_drzewo)
    wynik = konwertuj(drzewo.root)
    print(wynik.dzieci)
    print(wynik.dzieci[0].dzieci)
    print(wynik.etykieta)

    for dziecko in wynik.dzieci:
        print(dziecko.etykieta)
    for dziecko in wynik.dzieci[0].dzieci:
        print(dziecko.etykieta)

    rysuj_drzewo(wczytane_drzewo)
