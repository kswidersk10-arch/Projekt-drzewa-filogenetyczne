import argparse
from pathlib import Path
from function.Zmiana_etykiet import Zmiana_etykiet
from function.rysuj_do_pliku import rysuj_drzewo_do_pliku
from function.parsuj_biopython import parsuj_biopython
from function.konwertuj import konwertuj
from function.rysuj_drzewo import rysuj_drzewo


def wczytaj_zrodlo(args: argparse.Namespace):
    """Pobiera i waliduje treść drzewa z -t albo -f."""
    if args.t is not None:
        return args.t.strip()

    try:
        zawartosc = args.f.read_text(encoding="utf-8").strip()
    except OSError as exc:
        raise RuntimeError(
            f"Nie udało się odczytać pliku '{args.f}': {exc}"
        ) from exc

    if not zawartosc:
        raise RuntimeError(f"Plik '{args.f}' jest pusty.")

    """Sprawdza poprawność ścieżki wyjściowej oraz rozszerzenie .html."""
    if args.output is not None:
        sciezka = args.output
        if not str(sciezka).strip():
            raise ValueError("Ścieżka pliku wyjściowego nie może być pusta.")

        if sciezka.exists() and sciezka.is_dir():
            raise IsADirectoryError(
                f"Ścieżka '{sciezka}' wskazuje na katalog, a nie na plik."
            )

        if sciezka.suffix.lower() != ".html":
            raise ValueError(
                f"Plik wyjściowy '{sciezka}' musi mieć rozszerzenie .html."
            )

        if sciezka.parent.exists() and not sciezka.parent.is_dir():
            raise NotADirectoryError(
                f"Ścieżka nadrzędna '{sciezka.parent}' nie jest katalogiem."
            )



    return zawartosc


def wczytywanie():
    """
    Wczytuje opis drzewa z tekstu przekazanego w argumencie lub z pliku.

    Parsuje argumenty wiersza poleceń (`-t` dla ciągu tekstowego albo `-f`
    dla ścieżki do pliku z drzewem), pilnując aby podano dokładnie jedną
    z tych flag.

    Returns:
        Przycięty ciąg znaków zawierający opis drzewa.

    Raises:
        SystemExit: Gdy nie podano żadnej flagi lub podano obie naraz
            (`-t` oraz `-f`).
        RuntimeError: Gdy odczyt pliku nie powiedzie się lub wskazany plik
            jest pusty.
    """
    parser = argparse.ArgumentParser(description="Wczytywanie opisu drzewa.")

    zrodlo = parser.add_mutually_exclusive_group(required=True)
    zrodlo.add_argument(
        "-t",
        help="Opis drzewa podany bezpośrednio jako tekst.",
    )
    zrodlo.add_argument(
        "-f",
        type=Path,
        help="Ścieżka do pliku z opisem drzewa.",
    )

    parser.add_argument(
        "-o",
        help="Stara etykieta (wymagana razem z -n).",
    )
    parser.add_argument(
        "-n",
        help="Nowa etykieta (wymagana razem z -o).",
    )

    parser.add_argument(
        "-output",
        type=Path,
        help="Zapis drzewa do pliku.",
    )

    args = parser.parse_args()

    #  Walidacja flag powiązanych (-o oraz -n razem lub żadna)
    if bool(args.o) != bool(args.n):
        parser.error("Argumenty -o oraz -n muszą występować razem.")

    #  Wczytanie i walidacja źródła (-t lub -f)
    wczytane_dane = wczytaj_zrodlo(args)

    # Opcjonalna zmiana etykiet
    if args.o is not None and args.n is not None:
        wczytane_dane = Zmiana_etykiet(wczytane_dane, args.o, args.n)

    if args.output is None:
        rysuj_drzewo(wczytane_dane)

    if args.output is not None:
        try:
            drzewo = parsuj_biopython(wczytane_dane)
            wynik = konwertuj(drzewo.root)
            rysuj_drzewo_do_pliku(wynik, args.output)
        except OSError as exc:
            raise RuntimeError(
                f"Nie udało się zapisać wizualizacji do pliku '{args.output}': {exc}"
            ) from exc

    print(wczytane_dane)
    return wczytane_dane


