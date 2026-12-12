import argparse
from pathlib import Path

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
        parser.error("Nie podano flagii do wczytania danych użyj -t lub -f")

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
    if len(napis) == 0:
        raise ValueError("Podano puste drzewo")

    if indeks >= len(napis) or indeks < 0:
        raise IndexError("Podano niepoprawny indeks")

    if napis[indeks] not in "(),;":
        etykieta = ""

        while indeks<len(napis) and napis[indeks] not in "(),;":
            etykieta+= napis[indeks]
            indeks+=1

        liść = Wezel(etykieta,None)
        return liść, indeks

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

        węzeł = Wezel(None,dzieci)
        return węzeł, indeks + 1


class Wezel:

    def __init__(self,etykieta,dzieci):
        self.etykieta = etykieta
        self.dzieci = dzieci



def parsuj_drzewo(napis):
    drzewo, indeks = parser(napis, 0)

    if indeks != len(napis)-1:
        raise ValueError("Drzewo nie jest poprawnie zapisane")

    if(napis[indeks] != ";"):
        raise ValueError("Drzewo nie jest poprawnie zapisane")
    return drzewo




if __name__ == "__main__":
    wczytane_drzewo = wczytywanie()
    print(wczytane_drzewo)
