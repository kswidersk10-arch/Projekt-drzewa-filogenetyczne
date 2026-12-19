#Załadowanie funkcji
from function.wczytywanie import wczytywanie
from function.parsuj_biopython import parsuj_biopython
from function.konwertuj import konwertuj
from function.rysuj_drzewo import rysuj_drzewo

if __name__ == "__main__":
    wczytane_drzewo = wczytywanie()
    rysuj_drzewo(wczytane_drzewo)
