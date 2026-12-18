import csv, hashlib, io, json, subprocess, sys, tempfile, unittest
from pathlib import Path
import stage_kbeauty_labels as stage

class StagingTests(unittest.TestCase):
    def test_matching_and_publication_guard(self):
        raw = ("brand,product,olive_young_url,checked,manufacturer_korean_name\n"
               "Brand,상품,https://www.oliveyoung.co.kr/a,2026-12-18,Maker\n"
               "Brand,상품,https://www.oliveyoung.co.kr/a,2026-12-18,Maker\n"
               "Brand,Other,https://evil.example/a,2026-12-18,Maker\n").encode()
        result = stage.run(raw,[{"brand":"Brand","product_name_local":"상품"}])
        self.assertEqual(result["counts"],dict(input=3,duplicate_source=1,master_match=1,invalid=1))
        self.assertFalse(result["publish"])
        self.assertFalse(result["candidates"][0]["publication_allowed"])

    def test_cli_sha_guard(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            master=p/"master.csv"
            raw=("id,brand,product_name_en,product_name_local,source_url_1,source_url_2\n"+
                 "".join(f"JP-{i},Brand,Name{i},,,,\n".replace(",,,,",",,,") for i in range(778))).encode()
            master.write_bytes(raw)
            source=p/"source.csv"
            source.write_text("brand,product,olive_young_url,checked,manufacturer_korean_name\nBrand,New,https://www.oliveyoung.co.kr/a,2026-12-18,Maker\n",encoding="utf-8")
            out=p/"out.json"
            cmd=[sys.executable,str(Path(stage.__file__)),"--input",str(source),"--master",str(master),"--out",str(out),"--expected-master-blob"]
            bad=subprocess.run(cmd+["0"*40],capture_output=True)
            self.assertNotEqual(bad.returncode,0)
            self.assertIn(b"Master blob SHA mismatch",bad.stderr)
            self.assertFalse(out.exists())
            sha=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
            good=subprocess.run(cmd+[sha],capture_output=True)
            self.assertEqual(good.returncode,0,good.stderr.decode())
            result=json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(result["master_blob_sha"],sha)
            self.assertEqual(result["master_count"],778)
            self.assertFalse(result["publish"])

if __name__=="__main__":
    unittest.main()
