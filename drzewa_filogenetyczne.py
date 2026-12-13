import argparse
from pathlib import Path
from Bio import Phylo
from io import StringIO

def wczytywanie():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-t",
        help=" wymagana flaga -t"
    )
    parser.add_argument(
        "-f",
        type=Path,
        help="Ścieżka do pliku z drzewem",
    )

    args = parser.parse_args()

    if args.t is not None and args.f is not None:
        parser.error("Podaj albo -t, albo -f, nie oba naraz.")

    if args.t is None and args.f is None:
        parser.error("Nie podano flagi do wczytania danych użyj -t lub -f")

    if args.t is not None:
        tree_str = args.t.strip()
        return tree_str
    elif args.f is not None:
        try:
            content = args.f.read_text(encoding="utf-8").strip()
        except OSError as exc:
            raise RuntimeError(
                f"Nie udało się odczytać pliku '{args.f}': {exc}"
            ) from exc

        if not content:
            raise RuntimeError(f"Plik '{args.f}' jest pusty.")
        return content
    else:
        print("Nie podano ani -t, ani -f.")


def parser(napis,indeks):
    """
    Rekurencyjnie parsuje fragment drzewa zapisanego w formacie Newick

    Args:
        napis (str): Tekst zawierający drzewo
        indeks (int): Indeks znaku, od którego zaczyna się parsowanie

    Returns:
        Krotka zawierająca utworzony obiekt klasy Wezel oraz indeks kolejnego znaku.

    """
    if len(napis) == 0:
        raise ValueError("Podano puste drzewo")

    if indeks >= len(napis) or indeks < 0:
        raise IndexError("Podano niepoprawny indeks")

    #Tworzenie obiektu liścia
    if napis[indeks] not in "(),;":
        etykieta = ""

        while indeks<len(napis) and napis[indeks] not in "(),;":
            etykieta+= napis[indeks]
            indeks+=1

        liść = Wezel(etykieta,None)
        return liść, indeks

    #Parsowanie węzła wewnętrznego i jego potomków
    if napis[indeks] == "(":
        dzieci = []
        indeks += 1
        if (indeks >= len(napis)):
            raise ValueError("Drzewo nie może kończyć się znakiem '('")

        if(napis[indeks] in "),;"):
            raise ValueError("Drzewo nie jest poprawnie zapisane")

        while indeks<len(napis) and napis[indeks] != ")":
            if napis[indeks] == ",":
                indeks += 1

                if(indeks>=len(napis)):
                    raise ValueError("Drzewo nie może kończyć się przecinkiem")

                if(napis[indeks] in ",);"):

                    raise ValueError("Drzewo nie jest poprawnie zapisane")
            else:
                węzeł, indeks = parser(napis, indeks)
                dzieci.append(węzeł)

        if indeks >= len(napis):
            raise ValueError("Drzewo nie jest poprawnie zapisane")

        if(napis[indeks] in ",;"):
            raise ValueError("Drzewo nie jest poprawnie zapisane")

        węzeł = Wezel(None,dzieci)
        return węzeł, indeks + 1

    #Sprawdzenie poprawności zapisu drzewa
    if (napis[indeks] in ",;)"):
        raise ValueError("Drzewo nie jest poprawnie zapisane")


class Wezel:
    """
    Węzeł drzewa filogenetycznego

    Atrybuty:
        etykieta (str): Etykieta liścia, dla węzłów wewnętrznych: None
        dzieci (list): Lista potomków węzła, dla liści: None

    """

    def __init__(self,etykieta,dzieci):
        self.etykieta = etykieta
        self.dzieci = dzieci


def parsuj_drzewo(napis):
    """
    Parsuje całe drzewo za pomocą własnego parsera.

    Args:
        napis (str): Tekst zawierający drzewo

    Returns:
        Korzeń drzewa w postaci obiektu klasy Wezel.

    """
    drzewo, indeks = parser(napis, 0)

    if indeks != len(napis)-1:
        raise ValueError("Drzewo nie jest poprawnie zapisane")

    if(napis[indeks] != ";"):
        raise ValueError("Drzewo nie jest poprawnie zapisane")
    return drzewo


def parsuj_biopython(napis):
    """
    Parsowanie drzewa w formacie Newick przy użyciu biblioteki Biopython

    Args:
        napis (str): Tekst zawierający drzewo

    Returns:
        Obiekt reprezentujący sparsowane drzewo.

    """
    #Phylo.read przyjmuje plik z drzewem, więc użyłam StringIO, aby nie tworzyć nowego pliku
    drzewo = Phylo.read(StringIO(napis), "newick")
    return drzewo


def konwertuj(węzeł):
    """
    Konwertuje drzewo z reprezentacji Biopython na własną reprezentację wykorzystującą
    klasę Biopython.

    Args:
        węzeł (Clade): Węzeł drzewa Biopython.

    Returns:
        Węzeł drzewa w postaci obiektu klasy Wezel.


    """
    #Zamiana węzła Biopython na obiekt klasy Wezel
    if węzeł.name is not None:
        liść = Wezel(węzeł.name,None)
        return liść

    else:
        dzieci = []
        for dziecko in węzeł.clades:
            dzieci.append(konwertuj(dziecko))
        Węzeł = Wezel(None,dzieci)
        return Węzeł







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
