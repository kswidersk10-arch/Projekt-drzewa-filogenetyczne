from models.wezel import Wezel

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