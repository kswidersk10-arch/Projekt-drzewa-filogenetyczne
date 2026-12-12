import argparse
from pathlib import Path

def wczytywanie():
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
        parser.error("Nie podano flagii do wczytania danych użyj -t lub -f")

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


if __name__ == "__main__":
    wczytane_drzewo = wczytywanie()
    print(wczytane_drzewo)
