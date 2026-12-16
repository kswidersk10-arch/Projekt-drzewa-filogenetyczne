from Bio import Phylo
from io import StringIO

def rysuj_drzewo( Dane ):
    dane_newick = Dane
    drzewo = Phylo.read(StringIO(dane_newick), "newick")
    Phylo.draw_ascii(drzewo)