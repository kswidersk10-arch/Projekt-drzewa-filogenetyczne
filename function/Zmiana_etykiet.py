from function.parsuj_biopython import parsuj_biopython
from function.konwertuj import konwertuj

def Zmiana_etykiet(dane,a,b):
    print(dane,a,b)
    print("     ")
    drzewo = parsuj_biopython(dane)
    wynik = konwertuj(drzewo.root)
    for i in wynik.dzieci:
        print(i)