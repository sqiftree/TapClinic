#!/usr/bin/env python3
"""Test parsing angka dan pipeline analisis untuk ekspor Google Sheets."""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from analyze_usability import load_rows, parse_number  # noqa: E402

HEADER = [
    "participant_id",
    "order",
    "time_a_sec",
    "time_b_sec",
    "errors_a",
    "errors_b",
    "sus_a",
    "sus_b",
]


def write_csv(rows):
    tmp = tempfile.NamedTemporaryFile(
        "w", suffix=".csv", delete=False, encoding="utf-8", newline=""
    )
    writer = csv.writer(tmp)
    writer.writerow(HEADER)
    writer.writerows(rows)
    tmp.close()
    return Path(tmp.name)


class TestParseNumber(unittest.TestCase):
    def test_koma_desimal(self):
        self.assertEqual(parse_number("351,7", "time_a_sec", "2"), 351.7)

    def test_titik_desimal(self):
        self.assertEqual(parse_number("351.7", "time_a_sec", "2"), 351.7)

    def test_ribuan_gaya_indonesia(self):
        self.assertEqual(parse_number("1.234,5", "time_a_sec", "2"), 1234.5)

    def test_ribuan_gaya_inggris(self):
        self.assertEqual(parse_number("1,234.5", "time_a_sec", "2"), 1234.5)

    def test_spasi_di_sekitar_angka(self):
        self.assertEqual(parse_number(" 52,5 ", "sus_a", "4"), 52.5)

    def test_kosong_ditolak(self):
        with self.assertRaises(ValueError):
            parse_number("", "sus_a", "3")

    def test_teks_ditolak(self):
        with self.assertRaises(ValueError):
            parse_number("tidak ada", "sus_a", "3")


class TestLoadRows(unittest.TestCase):
    def test_koma_desimal_terbaca(self):
        path = write_csv(
            [
                ["P01", "BA", "351,7", "51,6", "13", "2", "100", "100"],
                ["P02", "AB", "34", "21,9", "0", "0", "55", "90"],
            ]
        )
        rows = load_rows(path)
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["time_a_sec"], 351.7)
        self.assertEqual(rows[1]["time_b_sec"], 21.9)
        path.unlink()

    def test_participant_id_dirapikan(self):
        path = write_csv([["P01 ", "BA", "1", "2", "0", "0", "50", "60"]])
        rows = load_rows(path)
        self.assertEqual(rows[0]["participant_id"], "P01")
        path.unlink()

    def test_baris_tanpa_id_dilewati(self):
        path = write_csv(
            [
                ["", "BA", "1", "2", "0", "0", "50", "60"],
                ["P02", "AB", "3", "4", "0", "0", "50", "60"],
            ]
        )
        rows = load_rows(path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["participant_id"], "P02")
        path.unlink()

    def test_kolom_wajib_hilang(self):
        tmp = tempfile.NamedTemporaryFile(
            "w", suffix=".csv", delete=False, encoding="utf-8", newline=""
        )
        tmp.write("participant_id,order\ntime_a_sec\nP01,BA,1\n")
        tmp.close()
        with self.assertRaises(ValueError):
            load_rows(Path(tmp.name))


class TestReportIntegration(unittest.TestCase):
    def test_skrip_jalan_dari_cli(self):
        path = write_csv(
            [
                ["P01", "BA", "100,5", "40,2", "3", "1", "60", "85"],
                ["P02", "AB", "80", "35", "2", "0", "55", "80"],
                ["P03", "BA", "90", "38,4", "1", "1", "65", "82"],
            ]
        )
        result = subprocess.run(
            [sys.executable, str(HERE / "analyze_usability.py"), str(path)],
            capture_output=True,
            text=True,
        )
        path.unlink()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("*N* = 3", result.stdout)


if __name__ == "__main__":
    unittest.main()