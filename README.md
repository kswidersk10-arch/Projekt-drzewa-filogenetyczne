# Projekt-drzewa-filogenetyczne
Program służy do wczytywania, parsowania i wizualizacji drzew filogenetycznych zapisanych w formacie Newick. Umożliwia odczyt danych z pliku lub bezpośrednio z tekstu, zmianę etykiet liści oraz wyświetlanie drzewa w terminalu lub zapisanie jego wizualizacji do pliku HTML.

## Wymagania i instalacja

Do uruchomienia programu wymagane są:

- python 3
- biopython 1.88
- plotly 7.2.0
- pytest 9.2.0 (do uruchamiania testów)

Przed uruchomieniem programu należy zainstalować wymagane biblioteki.

Można to zrobić za pomocą polecenia:

`pip install -r requirements.txt`

## Struktura projektu

- `drzewa_filogenetyczne.py` – główny plik uruchomieniowy programu
- `function/` – katalog zawierający moduły z funkcjami wykorzystywanymi w programie:
    - `parser.py` – rekurencyjne parsowanie fragmentu drzewa zapisanego w formacie Newick
    - `parsuj_biopython.py` – parsowanie drzewa z wykorzystaniem biblioteki Biopython

    - `konwertuj.py` – konwersja drzewa Biopython do własnej struktury.

    - `parsuj_drzewo.py` – parsowanie całego drzewa za pomocą własnego parsera

    - `rysuj_drzewo.py` – wizualizacja drzewa w terminalu

    - `rysuj_do_pliku.py` – obliczanie współrzędnych węzłów oraz linii, zapisywanie wizualizacji drzewa do pliku HTML

    - `wczytywanie.py` – wczytywanie danych i obsługa argumentów programu

    - `Zmiana_etykiet.py` – zmiana etykiet liści drzewa

- `models/` – katalog zawierający klasę `Wezel`

- `tests/` – katalog zawierający testy jednostkowe poszczególnych modułów

- `requirements.txt` – lista bibliotek wymaganych do uruchomienia projektu

- `README.md` – dokumentacja projektu


## 1. Wczytywanie danych:
  funkcja wczytywanie() - wczytuje dane drzewa z konsoli lub z pliku testowego (wczytane jako string, gotowe do obróbki), obsługuje opcjonalną zmianę etykiety liścia oraz wypisanie lub zapis wizualizacji drzewa:
  (w jednym uruchomieniu użyj tylko jednej flagi: albo -t albo -f; flagi -o oraz -n muszą występować razem)
- wczytanie z konsoli: python3 drzewa_filogenetyczne.py -t "((a,c),b);"
- wczytanie z pliku: python3 drzewa_filogenetyczne.py -f text.txt
- zmiana etykiety liścia: python3 drzewa_filogenetyczne.py -f text.txt -o a -n z
- zapis wizualizacji do pliku HTML: python3 drzewa_filogenetyczne.py -f text.txt -output wynik.html
- połączenie zmiany etykiety i zapisu do pliku: python3 drzewa_filogenetyczne.py -t "((a,c),b);" -o a -n z -output wynik.html

### Opis argumentów i zachowania:
- `-t` — opis drzewa podany bezpośrednio jako tekst (wyklucza się z `-f`).
- `-f` — ścieżka do pliku z opisem drzewa (wyklucza się z `-t`).
- `-o` oraz `-n` — stara i nowa etykieta liścia; wywołują `Zmiana_etykiet()` i aktualizują treść drzewa przed dalszym przetwarzaniem.
- `-output` — ścieżka wyjściowa do pliku `.html` (walidowana w `wczytaj_zrodlo()`). Gdy flaga nie jest podana, drzewo jest rysowane w konsoli przez `rysuj_drzewo()` , korzystając z `parsuj_biopython()` . Gdy jest podana, drzewo jest parsowane przez `parsuj_drzewo()` i zapisywane przez `rysuj_drzewo_do_pliku()`.
- Na koniec funkcja wypisuje aktualny ciąg drzewa (`print(wczytane_dane)`) i zwraca go jako `str`.

## 2. Parsowanie drzewa (własny parser):
  funkcja parser(napis, indeks) - rekurencyjnie parsuje fragment drzewa w formacie Newick do struktury obiektów `Wezel` (bez użycia zewnętrznych parserów):
  - wejście: `napis` (`str`) z opisem drzewa oraz `indeks` (`int`) wskazujący znak startowy (zwykle `0`)
  - wyjście: krotka `(wezel, nowy_indeks)` — utworzony obiekt `Wezel` oraz indeks kolejnego znaku po sparsowanym fragmencie
  - przykład wywołania w kodzie: `korzen, _ = parser("((a,c),b);", 0)`

### Zachowanie i ograniczenia:
- Liście dostają etykietę i `dzieci = None`, a węzły wewnętrzne `etykieta = None` oraz listę `dzieci`.
- Waliduje m.in. pusty napis (`ValueError`), niepoprawny indeks (`IndexError`) oraz błędy składni nawiasów/przecinków (`ValueError`).
- Nie obsługuje długości krawędzi (np. `:0.5`), spacji ani etykiet węzłów wewnętrznych w formacie Newick.

## 3. Konwersja struktury drzewa Biopythona do własnej klasy `Wezel`
  funkcja konwertuj(węzeł) - rekurencyjnie zamienia strukturę węzłów Biopythona (`Clade`) na własną reprezentację złożoną z obiektów `Wezel`:
  - wejście: `węzeł` (`Clade`, np. `drzewo.root` zwrócone po sparsowaniu przez Biopython)
  - wyjście: obiekt `Wezel` reprezentujący ten sam węzeł wraz z konwersją poddrzew

### Zachowanie i ograniczenia:
- Jeśli `węzeł.name is not None`, zwraca liść `Wezel(węzeł.name, None)` (nie schodzi dalej do `clades`).
- W przeciwnym razie rekurencyjnie konwertuje elementy z `węzeł.clades` i zwraca węzeł wewnętrzny `Wezel(None, dzieci)`.
- W bieżącej implementacji węzły wewnętrzne posiadające jednocześnie nazwę (`name`) i potomków (`clades`) są traktowane jak liście.
- Obecnie nie jest wykorzystywana w głównym przebiegu programu, ale została pozostawiona na wypadek, gdyby jej użycie okazało się przydatne w przyszłości.

## 4. Wizualizacja i zapis drzewa do HTML:
  moduł `rysuj_do_pliku.py` (funkcja `rysuj_drzewo_do_pliku(drzewo, output)`) - oblicza współrzędne węzłów i połączeń dla struktury `Wezel`, buduje interaktywny wykres w `plotly` i zapisuje go jako plik HTML:
  - wejście: `drzewo` (obiekt `Wezel` będący korzeniem drzewa) oraz `output` (ścieżka do pliku `.html`)
  - wyjście: plik HTML z wizualizacją drzewa (funkcja zwraca `None`)
  - przykład wywołania w kodzie: `rysuj_drzewo_do_pliku(wynik, args.output)`

### Funkcje pomocnicze i zachowanie:
- `wspolrzedneX_lisci(drzewo)` — zbiera kolejność etykiet liści na osi X.
- `wspolrzednaX_wezla(wezel, liscie)` — zwraca indeks liścia na liście lub średnią arytmetyczną współrzędnych X jego dzieci dla węzła wewnętrznego.
- `wspolrzednaY_wezla(wezel)` — przypisuje liściom `0`, a węzłom wewnętrznym `max(dzieci) + 1`.
- `wspolrzedne_wezlow(...)` i `wspolrzedne_linii(...)` — wyznaczają punkty oraz odcinki (`None` rozdziela kolejne linie).
- Wykres ukrywa osie i siatkę, rysuje gałęzie jako linie oraz etykiety i markery liści (w bieżącej wersji węzły wewnętrzne nie mają osobnych markerów, a duplikowane etykiety liści mogą powodować niejednoznaczność w `list.index()`).

W wypadku nie podania -output zostaje wypisane drzewo w terminalu dzięki bibliotece phylo

## 5. Zmiana etykiety liścia:
  funkcja Zmiana_etykiet(dane, stara_etykieta, nowa_etykieta) - parsuje drzewo Newick przez `parsuj_biopython()`, podmienia etykietę pierwszego dopasowanego liścia i zwraca zmodyfikowany opis Newick:
  - wejście: `dane` (`str` w formacie Newick), `stara_etykieta` (`str`), `nowa_etykieta` (`str`)
  - wyjście: przycięty ciąg znaków (`str`) w formacie Newick (`plain=True` w `Phylo.write()`)
  - przykład wywołania w kodzie: `Zmiana_etykiet(wczytane_dane, args.o, args.n)`

### Zachowanie i ograniczenia:
- Przeszukuje wyłącznie liście (`get_terminals()`) i zatrzymuje się na pierwszym dopasowaniu (`break`).
- Jeśli żaden liść nie ma etykiety `stara_etykieta`, rzuca `ValueError`.
- Formatowanie wyjścia zależy od serializacji Biopythona (`Phylo.write(..., "newick", plain=True)`).

## 6. Testy
Projekt zawiera testy sprawdzające poprawność działania poszczególnych funkcji, w tym parsera Newick, konwersji drzewa oraz wizualizacji.

Testy można uruchomić za pomocą polecenia:

`python -m pytest`