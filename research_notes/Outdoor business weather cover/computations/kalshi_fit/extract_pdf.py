import sys

sys.path.insert(0, sys.argv[1])  # trusted lib dir with pypdf
from pypdf import PdfReader

pdf_path, out_path = sys.argv[2], sys.argv[3]
reader = PdfReader(pdf_path)
with open(out_path, "w", encoding="utf-8") as f:
    for i, page in enumerate(reader.pages, 1):
        try:
            text = page.extract_text() or ""
        except Exception as e:  # noqa: BLE001
            text = f"[extract error: {e}]"
        f.write(f"\n\n===== PAGE {i} =====\n{text}")
print(len(reader.pages), "pages ->", out_path)
