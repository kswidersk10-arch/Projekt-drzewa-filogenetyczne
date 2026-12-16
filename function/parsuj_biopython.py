from Bio import Phylo
from io import StringIO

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