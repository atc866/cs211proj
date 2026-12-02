#!/usr/bin/env python3
"""Extract slide text from projectj.pptx using only the Python standard library."""
from __future__ import annotations
import argparse
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pptx", nargs="?", type=Path,
                    default=Path(__file__).resolve().parents[2] / "deliverables" / "projectj.pptx")
    ap.add_argument("--output", type=Path, help="write extracted text to this path (default: stdout)")
    args = ap.parse_args()
    slides = []
    with zipfile.ZipFile(args.pptx) as archive:
        names = [n for n in archive.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)]
        names.sort(key=lambda n: int(re.search(r"slide(\d+)", n).group(1)))
        for name in names:
            number = int(re.search(r"slide(\d+)", name).group(1))
            root = ET.fromstring(archive.read(name))
            paragraphs = []
            for paragraph in root.findall(".//a:p", NS):
                line = "".join(t.text or "" for t in paragraph.findall(".//a:t", NS)).strip()
                if line:
                    paragraphs.append(line)
            slides.append(f"## Slide {number}\n" + "\n".join(paragraphs))
    result = "\n\n".join(slides) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")

if __name__ == "__main__":
    main()
