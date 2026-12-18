#!/usr/bin/env python3
"""Re-inject summit-block.html into index.html (the preview with the live site's header and footer).
Edit summit-block.html, then run:  python3 build-preview.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
block = (here / "summit-block.html").read_text(encoding="utf-8")
page = (here / "index.html").read_text(encoding="utf-8")
START, END = "<!-- EOS BLOCK START -->", "<!-- EOS BLOCK END -->"
a, b = page.index(START) + len(START), page.index(END)
(here / "index.html").write_text(page[:a] + "\n" + block + "\n" + page[b:], encoding="utf-8")
print("index.html updated")
