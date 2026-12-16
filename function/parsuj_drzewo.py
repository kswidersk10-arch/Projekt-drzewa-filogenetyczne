from function.parser import parser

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