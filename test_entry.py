"""Tests for the Bitcoin Price Call entry."""

import os
import re
import subprocess
import sys

from main import TEXT


def test_length():
    assert 1 <= len(TEXT) <= 280
    assert TEXT.strip()


def test_price_pattern():
    assert re.search(r"\$\d{2},\d{3}", TEXT), "missing USD price like $54,200"


def test_timing_marker():
    assert "21:00 WIB" in TEXT
    assert "14:00 UTC" in TEXT
    assert "5 Dec 2026" in TEXT


def test_output_file_written():
    subprocess.run([sys.executable, "main.py"], check=True)
    assert os.path.exists("/output/entry.txt")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == TEXT
