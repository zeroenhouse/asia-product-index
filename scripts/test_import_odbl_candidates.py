"""Offline regression tests; synthetic fixtures only."""
import csv, tempfile, unittest, json
from pathlib import Path
from import_odbl_candidates import run, gtin

class ImportTests(unittest.TestCase):
    def test_gtin(self):
        self.assertEqual(gtin("4006381333931"), "04006381333931")
        self.assertIsNone(gtin("4006381333932"))
        self.assertEqual(gtin("036000291452"), "00036000291452")
    def test_import(self):
        with tempfile.TemporaryDirectory() as d:
            src=Path(d)/"fixture.csv"; out=Path(d)/"out.json"
            fields=["code","product_name","brands","origins_tags","countries_tags","quantity"]
            a=["4006381333931","Sample A","Test","en:japan","en:united-states","50 ml"]
            b=["036000291452","Sample B","Test","en:south-korea","",""]
            with src.open("w",newline="",encoding="utf-8") as f:
                w=csv.writer(f); w.writerow(fields)
                w.writerows([a,a,b,[b[0],"Conflict",*b[2:]],["4006381333932",*a[1:]],["96385074","Market only","Test","","en:japan",""]])
            c=run(src,out); result=json.loads(out.read_text())
            self.assertEqual(c["input"],6)
            self.assertEqual(c["candidate_records"],1)
            self.assertEqual(c["conflicting_gtins"],1)
            self.assertEqual(c["duplicate_rows"],2)
            self.assertEqual(c["invalid_identity"],1)
            self.assertEqual(c["no_target_origin_tag"],1)
            self.assertFalse(result["publish"])
            self.assertFalse(result["records"][0]["publish"])
            with self.assertRaises(FileExistsError): run(src,out)
if __name__=="__main__": unittest.main()
