"""
Call with :

`uv run src/pdf-check.py --{path_to_pdf}`

where the path omits data/.
"""

from pathlib import Path
import sys
import json

import pymupdf
import pypdfium2

DATA_DIR = Path(__file__).parents[1].resolve() / "data"

def _render_mupdf(path: Path, max_pages: int | None) -> str:
    doc: pymupdf.Document = pymupdf.open(path)
    text = ""
    for idx, page in enumerate(doc):
        if idx + 1 == max_pages:
            return text

        text += page.get_text(sort=True) + "\n"

    return text

def _render_pdfium() -> str:
    pass

def main():
    argv = sys.argv
    path = DATA_DIR / argv[1]
    max_pages = int(argv[2]) if len(argv) == 3 else None

    print(_render_mupdf(path, max_pages))
    print(f"{"="*100}\n{"*"*100}\n{"="*100}")
    _render_pdfium()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())