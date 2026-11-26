import hashlib
import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("update_holidays", ROOT / "scripts/update-holidays.py")
UPDATER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(UPDATER)
HEADER = ",".join(UPDATER.HEADER)


class NormalizeTest(unittest.TestCase):
    def test_encodings_sorting_and_names(self):
        text = f"{HEADER}\r\n2026/5/6,休日\r\n2026/1/1,元日\r\n"
        for encoding in ["cp932", "utf-8", "utf-8-sig"]:
            with self.subTest(encoding=encoding):
                self.assertEqual(UPDATER.normalize(text.encode(encoding)), [
                    {"date": "2026-01-01", "name": "元日"},
                    {"date": "2026-05-06", "name": "休日"},
                ])

    def test_duplicate_dates_even_with_different_padding(self):
        text = f"{HEADER}\n2026/1/1,元日\n2026/01/01,別名\n"
        with self.assertRaisesRegex(ValueError, "Duplicate date"):
            UPDATER.normalize(text.encode())

    def test_malformed_input(self):
        for text in [
            "date,name\n2026/1/1,元日",
            f"{HEADER}\n",
            f"{HEADER}\n2026/1/1,",
            f"{HEADER}\n2026/1/1",
            f"{HEADER}\n2026-01-01,元日",
            f"{HEADER}\n2026/2/29,休日",
            f"{HEADER}\n2026/1/1,元日\n2028/1/1,元日",
        ]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                UPDATER.normalize(text.encode())

    def test_snapshot_matches_official_rows_and_hash(self):
        raw = (ROOT / "data/source.csv").read_bytes()
        metadata = json.loads((ROOT / "data/metadata.json").read_text(encoding="utf-8"))
        data = json.loads((ROOT / "data/holidays.json").read_text(encoding="utf-8"))
        self.assertEqual(hashlib.sha256(raw).hexdigest(), metadata["sha256"])
        self.assertEqual(UPDATER.normalize(raw), data["holidays"])
