#!/usr/bin/env python3
"""Run staging regression tests and export the current remote main master.
No publishing, no paid services. Requires an existing Git checkout and read access.
"""
import argparse, hashlib, subprocess, sys, tempfile
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git", *args])

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input", type=Path, required=True, help="Locally obtained source CSV")
    p.add_argument("--out", type=Path, required=True)
    a=p.parse_args()
    scripts=Path(__file__).resolve().parent
    subprocess.run([sys.executable, "-m", "unittest", "test_stage_kbeauty_labels"], cwd=scripts, check=True)
    # Fetch only main; pin the commit so SHA and bytes cannot race.
    git("fetch", "--no-tags", "origin", "refs/heads/main")
    commit=git("rev-parse", "FETCH_HEAD").decode().strip()
    spec=commit+":data/products.csv"
    sha=git("rev-parse", spec).decode().strip()
    raw=git("cat-file", "blob", sha)
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==sha
    with tempfile.TemporaryDirectory() as d:
        master=Path(d)/"products.csv"
        master.write_bytes(raw)
        subprocess.run([sys.executable,str(scripts/"stage_kbeauty_labels.py"),"--input",str(a.input.resolve()),"--master",str(master),"--expected-master-blob",sha,"--out",str(a.out.resolve())],check=True)
    print("Pinned main commit:",commit,"master blob:",sha)

if __name__=="__main__":
    main()
