#!/usr/bin/env python3
"""Entry for make.fun bounty "One Image: Santa's Reindeer Caught Napping on the Job" by @piratedyan-02. Deterministic, no network."""
import os, shutil
from pathlib import Path
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(Path(__file__).with_name("entry.jpg"), out / "entry.jpg")
if __name__ == "__main__":
    main()
