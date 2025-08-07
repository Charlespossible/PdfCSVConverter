import fitz  # PyMuPDF

def remove_watermark(input_path: str) -> str:
    doc = fitz.open(input_path)
    output_path = input_path.replace('.pdf', '_clean.pdf')
    for page in doc:
        for wm in page.get_text("dict").get("blocks", []):
            # naive: remove text blocks with low opacity or rotated
            if wm.get("type") == 0 and wm.get("text").strip():
                # implement heuristics to identify watermark (e.g., opacity, font size)
                continue
        # alternatively, apply image mask filters here
    doc.save(output_path)
    doc.close()
    return output_path