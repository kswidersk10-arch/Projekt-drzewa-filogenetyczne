import os
import subprocess
from pathlib import Path

"""
Optymalne ukorzenianie drzew genów względem odpowiadających im drzew gatunków.

Do ukorzeniania wykorzystywany jest program URec, który wybiera
położenie korzenia minimalizujące liczbę duplikacji genów.
Wynikowe drzewa zapisywane są w katalogu rooted,
z zachowaniem struktury podkatalogów.
"""
"""
Do uruchomienia skryptu trzeba mieć pobrany i skompilowany program URec.
Po pobraniu URec trzeba dodać ścieżkę do jego katalogu do zmiennej PATH:

export PATH="$PATH:$HOME/ścieżka/do/katalogu/urec"

Skrypt można uruchomić z terminala po wcześniejszym uruchomieniu skryptu usuwanie_korzenia.py:
python function_part_2/usuwanie_korzenia.py
python function_part_2/ukorzenianie_drzew.py

"""


KATALOG_PROJEKTU = Path(__file__).resolve().parent.parent

KATALOG_SIM = KATALOG_PROJEKTU / "sim"
KATALOG_UNROOTED = KATALOG_SIM / "unrooted"
KATALOG_WYJSCIOWY = KATALOG_SIM / "rooted"

#Ścieżka do programu URec.
UREC = os.environ.get("UREC", "urec")

#Wyszukanie wszystkich nieukorzenionych drzew genów
for plik in KATALOG_UNROOTED.rglob("g_trees*.trees"):

    #Pobranie nazwy drzewa gatunków z nazwy katalogu
    nazwa_katalogu = next(
        czesc for czesc in plik.parts
            if czesc.startswith("species_tree_"))

    #Usunięcie informacji o serii mutacyjności
    id_drzewa = nazwa_katalogu.removesuffix("_mala").removesuffix("_duza")

    # Znalezienie odpowiedniego pliku drzewa gatunków.
    plik_drzewa_gatunkow = (
        KATALOG_PROJEKTU
        / "function_part_2"
        / "species_trees"
        / f"{id_drzewa}.txt" )

    #Przekazanie drzewa do URec i uzyskanie jego optymalnej ukorzenionej postaci
    wynik = subprocess.run(
        [UREC, "-m", "b_", "-D", "1", "-L", "0", "-S", str(plik_drzewa_gatunkow), "-G", str(plik), "-roes"],
        capture_output=True,
        text=True,
        check=True
    )

    #Dodanie średnika na końcu zapisu drzewa
    ukorzenione = "\n".join(linia + ";" for linia in wynik.stdout.splitlines())

    #Zachowanie struktury katalogów w miejscu zapisu wyników
    sciezka_wynikowa = KATALOG_WYJSCIOWY / plik.relative_to(KATALOG_UNROOTED)
    sciezka_wynikowa.parent.mkdir(parents=True, exist_ok=True)

    #Zapisanie ukorzenionego drzewa
    sciezka_wynikowa.write_text(ukorzenione)

