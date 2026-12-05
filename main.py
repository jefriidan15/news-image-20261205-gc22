"""Entry program for the news-image-20261205 race (golden-condor-22).

Writes the pre-built broadsheet image to the harness output directory.
Python standard library only; no network access. The copy is byte-exact,
so two runs produce identical output files.
"""
import os
import shutil
import sys
from pathlib import Path


def run() -> int:
    source = Path(__file__).resolve().with_name("entry.png")
    if not source.is_file():
        print("entry.png is missing beside main.py", file=sys.stderr)
        return 1
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        print("entry.png was not copied completely", file=sys.stderr)
        return 1
    print("wrote", target)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
