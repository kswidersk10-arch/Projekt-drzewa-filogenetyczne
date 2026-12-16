import argparse
from pathlib import Path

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
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-t",
        help=" wymagana flaga -t"
    )
    parser.add_argument(
        "-f",
        type=Path,
        help="Ścieżka do pliku z drzewem",
    )

    args = parser.parse_args()

    if args.t is not None and args.f is not None:
        parser.error("Podaj albo -t, albo -f, nie oba naraz.")

    if args.t is None and args.f is None:
        parser.error("Nie podano flagi do wczytania danych użyj -t lub -f")

    if args.t is not None:
        tree_str = args.t.strip()
        return tree_str
    elif args.f is not None:
        try:
            content = args.f.read_text(encoding="utf-8").strip()
        except OSError as exc:
            raise RuntimeError(
                f"Nie udało się odczytać pliku '{args.f}': {exc}"
            ) from exc

        if not content:
            raise RuntimeError(f"Plik '{args.f}' jest pusty.")
        return content
    else:
        print("Nie podano ani -t, ani -f.")