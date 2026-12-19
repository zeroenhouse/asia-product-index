import csv
import gzip
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from obf_bulk_stage import stage

class BulkStageTest(unittest.TestCase):
    def test_normalization_dedup_and_manifest(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src = root / "fixture.csv.gz"
            with gzip.open(src, "wt", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter="\t")
                w.writerow(["code", "product_name", "brands", "quantity"])
                w.writerows([
                    ["4901234567890", " Ａ ", "", ""],
                    ["4901234567890", " Ａ ", "Brand", "30 ml"],
                    ["8801234567890", "B", "Brand", ""],
                    ["0123456789012", "C", "Brand", ""],
                    ["880bad", "D", "Brand", ""],
                    ["8801234567891", "", "Brand", ""],
                ])
            stage(src, root / "out")
            rows = json.loads((root / "out/candidates.json").read_text())
            manifest = json.loads((root / "out/manifest.json").read_text())
            self.assertEqual(len(rows), 2)
            self.assertEqual(rows[0]["product_name"], "A")
            self.assertEqual(rows[0]["quantity"], "30 ml")
            self.assertEqual({r["prefix_candidate"] for r in rows}, {"JP", "KR"})
            self.assertTrue(all(r["origin_verified"] is False and r["license"] == "ODbL-1.0" for r in rows))
            self.assertEqual(manifest["total"], 6)
            self.assertEqual(manifest["unique_candidates"], 2)
            self.assertEqual(manifest["sha256"], hashlib.sha256(src.read_bytes()).hexdigest())

    def test_bad_schema(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            src = root / "bad.gz"
            with gzip.open(src, "wt") as f:
                f.write("wrong\n")
            with self.assertRaises(ValueError):
                stage(src, root / "out")

if __name__ == "__main__":
    unittest.main()
