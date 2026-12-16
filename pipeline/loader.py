from pathlib import Path
import re
import zipfile

from .config import Settings
settings = Settings()

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

class LoaderError(Exception):
    """The file cannot be read as a resume."""

def load_document(path: str | Path):
    p = Path(path)
    if not p.is_file():
        raise LoaderError(f"file not found: {p.name}")
    ext = p.suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise LoaderError(f"unsupported file type: {ext or 'none'}")
    size = p.stat().st_size
    if size == 0:
        raise LoaderError("file is empty")
    if size > settings.max_file_bytes:
            raise LoaderError(f"file too large: {size} bytes")
    
    with p.open("rb") as fh:
        head = fh.read(8)

    if ext == ".pdf" and not head.startswith(b"%PDF"):
        raise LoaderError("file does not look like a PDF")
    if ext == ".docx" and not head.startswith(b"PK"):
        raise LoaderError("file does not look like a DOCX")

    if ext == ".pdf":
        text, links = _read_pdf(p)
    elif ext == ".docx":
        text, links = _read_docx(p)
    else:
        text, links = _read_txt(p)

    return {
            'text': text, 
            'source_name': p.name, 
            'extension': ext, 
            'links': list(dict.fromkeys(links))
            }

def _read_pdf(path: Path) -> tuple[str, list]:
    import pymupdf

    try:
        doc = pymupdf.open(path)
    except Exception as exc:
        raise LoaderError(
            f"cannot open PDF: {type(exc).__name__}"
        ) from exc
    try:
        if doc.needs_pass:
            raise LoaderError("PDF is password protected")
        if doc.page_count > settings.max_pages:
            raise LoaderError("PDF exceeds maximum page limit")
        text_parts = []
        links = []
        for page in doc:
            page_text = page.get_text().strip()
            if not page_text or len(page_text) < 30:
                page_text = _ocr_pdf_page(page).strip()
            text_parts.append(page_text)
            for link in page.get_links():
                if link.get("uri"):
                    links.append(link["uri"])
            links.extend(_find_links(page_text))
        return "\n".join(text_parts), links
    finally:
        doc.close()

def _read_docx(path: Path) -> tuple[str, list[str]]:
    import docx
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    if not zipfile.is_zipfile(path):
        raise LoaderError("invalid DOCX archive")
    try:
        document = docx.Document(str(path))
    except Exception as exc:
        raise LoaderError(
            f"cannot open DOCX: {type(exc).__name__}"
        ) from exc
    lines = []
    links = []
    for child in document.element.body.iterchildren():
        if child.tag.endswith("}p"):
            paragraph = Paragraph(child, document)
            lines.append(paragraph.text)
        elif child.tag.endswith("}tbl"):
            table = Table(child, document)
            for row in table.rows:
                cells = [
                    cell.text.strip()
                    for cell in row.cells
                ]
                lines.append(" | ".join(cells))
    for relationship in document.part.rels.values():
        if relationship.reltype.endswith("/hyperlink"):
            if relationship.is_external:
                links.append(relationship.target_ref)
    text = "\n".join(lines)
    links.extend(_find_links(text))
    return text, links

def _read_txt(path: Path) -> tuple[str, list[str]]:
    text = path.read_bytes().decode("utf-8", errors="replace")
    links = _find_links(text)
    return text, links
	
def _ocr_pdf_page(page) -> str:
    import pymupdf
    try:
        import pytesseract
        from PIL import Image
        import io
    except ImportError as exc:
        raise LoaderError(
            "OCR dependencies unavailable. "
            "Install pytesseract and pillow."
        ) from exc
    try:
        pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
        image = Image.open(io.BytesIO(pix.tobytes("png")))
        return pytesseract.image_to_string(image, lang="eng", config="--psm 3")
    except Exception as exc:
        raise LoaderError(
            f"OCR failed: {type(exc).__name__}"
        ) from exc

def _find_links(text : str) -> list:
	pattern = r'\b(?:https?://)?(?:www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?'
	return re.findall(pattern, text)