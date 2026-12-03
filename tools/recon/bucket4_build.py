#!/usr/bin/env python3
"""Build recon/help-center/features/bucket-4.json from bucket4_spec.txt.

    python3 -I tools/recon/bucket4_build.py

Reuses the spec grammar, parser and checks of bucket3_build.py (see its docstring).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # -I drops the script dir from sys.path; this dir is ours
import bucket3_build as b  # noqa: E402

b.OUT = b.HC / "features" / "bucket-4.json"
b.SECTIONS = """360000016560 5062307835026 202154669 4782959399570 18478970149138 35552730016018
35552724226578 35552791476626 5737088050834 4603827998098 4412305195538 360000464279
4412553420050 4412559563922 4412295888402""".split()
b.SPEC = (HERE / "bucket4_spec.txt").read_text()

if __name__ == "__main__":
    b.main()
