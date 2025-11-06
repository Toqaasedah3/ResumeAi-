import io
import pdfplumber
from PyPDF2 import PdfReader

def extract_text(file_bytes: bytes) -> str:
    text = ""
    # المحاولة الأولى: pdfplumber
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for p in pdf.pages:
                text += p.extract_text() or ""
    except Exception:
        pass
    if text.strip():
        return text

    # بديل: PyPDF2
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        for p in reader.pages:
            text += p.extract_text() or ""
    except Exception:
        pass
    return text
