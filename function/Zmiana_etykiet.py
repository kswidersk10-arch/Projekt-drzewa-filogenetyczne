from io import StringIO
from Bio import Phylo
from function.parsuj_biopython import parsuj_biopython
from function.konwertuj import konwertuj

def Zmiana_etykiet(dane, stara_etykieta, nowa_etykieta):
    """
    Zmienia etykietę wskazanego liścia w drzewie Newick.

    Parsuje drzewo za pomocą Biopythona, podmienia nazwę liścia zgodnego ze
    `stara_etykieta na nowa_etykieta i zwraca drzewo w formacie Newick.

    Args:
        dane: Tekstowy opis drzewa w formacie Newick.
        stara_etykieta: Dotychczasowa etykieta liścia do zmiany.
        nowa_etykieta: Nowa etykieta liścia.

    Returns:
        Opis drzewa w formacie Newick po zmianie etykiety.

    Raises:
        ValueError: Gdy w drzewie nie znaleziono liścia o podanej etykiecie.
    """
    drzewo = parsuj_biopython(dane)
    zmieniono = False

    for lisc in drzewo.get_terminals():
        if lisc.name == stara_etykieta:
            zmieniono = True
            lisc.name = nowa_etykieta
            break

    if not zmieniono:
        raise ValueError(
            f"Nie znaleziono liścia o etykiecie '{stara_etykieta}'."
        )

    wyjscie = StringIO()
    Phylo.write(drzewo, wyjscie, "newick",plain=True)

    return wyjscie.getvalue().strip()

