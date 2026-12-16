from Bio import Phylo
from function.parsuj_biopython import parsuj_biopython

def rysuj_drzewo( Dane ):
    """
    Parsuje dane wejściowe i rysuje drzewo w formacie ASCII.

    Przetwarza przekazany opis drzewa za pomocą `parsuj_biopython`, a następnie
    wypisuje jego wizualizację ASCII na standardowe wyjście.

    Args:
        Dane: Tekstowy opis drzewa w formacie obsługiwanym przez
            `parsuj_biopython` (np. Newick).

    Returns:
        None. Wizualizacja jest wypisywana bezpośrednio na standardowe
        wyjście.
    """
    parsowanie = parsuj_biopython(Dane)
    Phylo.draw_ascii(parsowanie)