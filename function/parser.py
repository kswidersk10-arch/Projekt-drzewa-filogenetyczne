from models.wezel import Wezel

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