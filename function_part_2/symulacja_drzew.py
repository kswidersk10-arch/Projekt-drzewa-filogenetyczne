from pathlib import Path

SPECIES_IDS = sorted(p.stem for p in Path("function_part_2/species_trees").glob("*.txt"))

#adres do simpy ( trzeba zmienić dla użytkownika )
SIMPHY = "/home/karola/bin/SimpPhy/SimPhy_1.0.2/bin/simphy_lnx64"

#Przykładowe odpalenie:
#snakemake -s symulacja_drzew.py --cores 2

"""
Potok Snakemake automatyzujący symulację drzew genów w SimPhy (Część II, pkt 1).

Dla każdego pliku wejściowego z drzewem gatunków w formacie Newick
(``species_trees/<nazwa>.txt``) potok uruchamia dwa warianty symulacji
z powtarzalnym ziarnem (-CS 123), po 10 drzew genów (-RL f:10, -SP f:1000):
- mala: niższa mutacyjność i tempo duplikacji (-SU f:1e-8, -LB f:1e-6),
- duza: wyższa mutacyjność i tempo duplikacji (-SU f:1e-6, -LB f:1e-5).

Struktura wejścia i wyjścia:
- Wejście: species_trees/<species>.txt
- Wyjście: sim/<species>_mala/ (z plikiem znacznika .done)
           sim/<species>_duza/ (z plikiem znacznika .done)

Uruchomienie:
- Podgląd planu (dry-run): snakemake -s symulacja_drzew.py -n --cores 2
- Wykonanie potoku:        snakemake -s symulacja_drzew.py --cores 2

Uwaga:
- Plik używa składni Snakemake, więc należy go uruchamiać przez ``snakemake``,
  a nie zwykłym przyciskiem Run interpretera Pythona w PyCharm.
- Dopisanie kolejnego pliku ``species_tree_2.txt`` powoduje przyrostowe
  przeliczenie wyłącznie dla nowego drzewa.
"""


rule all:
    input:
        expand("sim/{species}_mala/.done", species=SPECIES_IDS),
        expand("sim/{species}_duza/.done", species=SPECIES_IDS),


rule simphy_mala:
    input:
        tree="function_part_2/species_trees/{species}.txt",
    output:
        done="sim/{species}_mala/.done",
    params:
        prefix="sim/{species}_mala/mala_1",
    shell:
        r"""
        mkdir -p "$(dirname "{params.prefix}")"
        TREE=$(tr -d '\r\n' < "{input.tree}")
        {SIMPHY} -S "$TREE" -RL f:10 -SP f:1000 \
            -SU f:1e-8 -LB f:1e-6 -CS 123 -O "{params.prefix}"
        touch "{output.done}"
        """


rule simphy_duza:
    input:
        tree="function_part_2/species_trees/{species}.txt",
    output:
        done="sim/{species}_duza/.done",
    params:
        prefix="sim/{species}_duza/duza_1",
    shell:
        r"""
        mkdir -p "$(dirname "{params.prefix}")"
        TREE=$(tr -d '\r\n' < "{input.tree}")
        {SIMPHY} -S "$TREE" -RL f:10 -SP f:1000 \
            -SU f:1e-6 -LB f:1e-5 -CS 123 -O "{params.prefix}"
        touch "{output.done}"
        """