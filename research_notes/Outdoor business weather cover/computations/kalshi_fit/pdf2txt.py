"""Extract text per page from PDFs into .txt files with page markers."""
import sys
from pathlib import Path

import pypdf

out_dir = Path(sys.argv[1])
out_dir.mkdir(parents=True, exist_ok=True)
for p in sys.argv[2:]:
    p = Path(p)
    try:
        r = pypdf.PdfReader(str(p))
        parts = []
        for i, page in enumerate(r.pages, 1):
            try:
                t = page.extract_text() or ""
            except Exception as e:  # noqa
                t = f"[extract error {e}]"
            parts.append(f"\n\n===== PAGE {i} of {len(r.pages)} =====\n{t}")
        (out_dir / (p.stem + ".txt")).write_text("".join(parts), encoding="utf-8")
        print(p.name, len(r.pages), "pages", sum(len(x) for x in parts), "chars")
    except Exception as e:  # noqa
        print(p.name, "FAILED", e)
