import os
import subprocess
from pathlib import Path

"""
Usuwanie korzenia z drzew genów wygenerowanych przez SimPhy.

Do przekształcania drzew wykorzystywany jest program URec.
Drzewa nieukorzenione zapisywane są w katalogu unrooted,
z zachowaniem oryginalnej struktury podkatalogów.
"""
"""
Do uruchomienia skryptu trzeba mieć pobrany i skompilowany program URec.
Po pobraniu URec trzeba dodać ścieżkę do jego katalogu do zmiennej PATH:

export PATH="$PATH:$HOME/ścieżka/do/katalogu/urec"

Skrypt można uruchomić z terminala:
python function_part_2/usuwanie_korzenia.py

"""

KATALOG_PROJEKTU = Path(__file__).resolve().parent.parent

KATALOG_SIM = KATALOG_PROJEKTU / "sim"
KATALOG_WYJSCIOWY = KATALOG_SIM / "unrooted"

#Ścieżka do programu URec.
UREC = os.environ.get("UREC", "urec")

#Wyszukanie wszystkich drzew genów wygenerowanych przez SimPhy
for plik in KATALOG_SIM.rglob("g_trees*.trees"):

    #Pominięcie drzew, które zostały już przetworzone
    if KATALOG_WYJSCIOWY in plik.parents:
        continue

    #Przekazanie drzewa do URec i uzyskanie jego nieukorzenionej postaci
    wynik = subprocess.run(
        [UREC, "-p", "-G", "-"],
        input=plik.read_text(),
        capture_output=True,
        text=True,
        check=True
    )

    #Zachowanie struktury katalogów w miejscu zapisu wyników
    sciezka_wynikowa = KATALOG_WYJSCIOWY / plik.relative_to(KATALOG_SIM)
    sciezka_wynikowa.parent.mkdir(parents=True, exist_ok=True)

    #Zapisanie nieukorzenionego drzewa
    sciezka_wynikowa.write_text(wynik.stdout)