# Short Talk Bulletin Concordance — Durand Lodge No. 179

A full-text search page for the Masonic Service Association's Short Talk Bulletins hosted on [durandlodge.com](https://www.durandlodge.com). Every result links to the bulletin PDF, opened at the page where the match appears.

- `index.html` — the search page (no build step, no libraries).
- `data/docs.json` — the text of every bulletin, page by page, with its link on durandlodge.com.
- `tools/build_index.py` — rebuilds `data/docs.json` from a folder of bulletin PDFs.

## Adding new bulletins

1. Upload the PDF to Squarespace as usual (file name like `2014-01-TITLE.pdf`).
2. Put the same PDF in your local bulletins folder and run
   `python tools/build_index.py "C:\path\to\MSA-STB"` (needs `pdftotext` from Poppler).
3. Commit the updated `data/docs.json`. GitHub Pages refreshes within a minute or two.

Scans with no text layer need OCR first (for example with `ocrmypdf`).
