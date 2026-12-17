from pathlib import Path
import pytest
from drzewa_filogenetyczne import wczytywanie

def test_wczytuwanie_pliku_tekstowego_zwraca_przycieta_tresc(monkeypatch, tmp_path: Path):
    plik = tmp_path / "drzewo.txt"
    plik.write_text("  (Korzeń (Liść1) (Liść2))  \n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(plik)])

    wynik = wczytywanie()

    assert wynik == "(Korzeń (Liść1) (Liść2))"


def test_wczytuwanie_pliku_z_wieloma_liniami(monkeypatch, tmp_path: Path):
    plik = tmp_path / "wieloliniowy.txt"
    plik.write_text("(A\n  (B)\n  (C)\n)\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(plik)])

    wynik = wczytywanie()

    assert wynik == "(A\n  (B)\n  (C)\n)"


def test_wczytuwanie_bez_flagi_f_wywoluje_system_exit(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["prog.py"])

    with pytest.raises(SystemExit) as exc_info:
        wczytywanie()

    assert exc_info.value.code == 2
    stderr = capsys.readouterr().err
    assert "-f" in stderr


def test_wczytuwanie_pustego_pliku_rzuca_runtime_error(monkeypatch, tmp_path: Path):
    plik = tmp_path / "pusty.txt"
    plik.write_text(" \n\t\r\n ", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(plik)])

    with pytest.raises(RuntimeError, match="jest pusty"):
        wczytywanie()


def test_wczytuwanie_nieistniejacego_pliku_rzuca_runtime_error(monkeypatch, tmp_path: Path):
    brakujacy_plik = tmp_path / "brak.txt"
    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(brakujacy_plik)])

    with pytest.raises(RuntimeError, match="Nie udało się odczytać pliku"):
        wczytywanie()


def test_wczytuwanie_gdy_f_jest_katalogiem_rzuca_runtime_error(monkeypatch, tmp_path: Path):
    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(tmp_path)])

    with pytest.raises(RuntimeError, match="Nie udało się odczytać pliku"):
        wczytywanie()

def test_zapis_do_pliku_z_niepoprawnym_rozszerzeniem_rzuca_value_error(monkeypatch, tmp_path: Path):
    wejscie = tmp_path / "drzewo.txt"
    wejscie.write_text("((A,B),C);", encoding="utf-8")
    zle_wyjscie = tmp_path / "wynik.txt"

    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(wejscie), "-output", str(zle_wyjscie)])

    with pytest.raises(ValueError, match=r"\.html"):
        wczytywanie()


def test_zapis_gdy_output_jest_katalogiem_rzuca_is_a_directory_error(monkeypatch, tmp_path: Path):
    wejscie = tmp_path / "drzewo.txt"
    wejscie.write_text("((A,B),C);", encoding="utf-8")
    katalog_wyjsciowy = tmp_path / "katalog.html"
    katalog_wyjsciowy.mkdir()

    monkeypatch.setattr("sys.argv", ["prog.py", "-f", str(wejscie), "-output", str(katalog_wyjsciowy)])

    with pytest.raises(IsADirectoryError):
        wczytywanie()


