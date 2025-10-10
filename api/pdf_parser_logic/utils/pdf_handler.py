import fitz
import re
from typing import List, Optional

class PdfHandler:
    """
    Responsável por abrir, ler e fechar o arquivo PDF, seja a partir de um
    caminho de arquivo ou de bytes em memória.
    """
    def __init__(self, pdf_path: Optional[str] = None, pdf_bytes: Optional[bytes] = None):
        self.doc: fitz.Document = None
        self._raw_text: str = None
        
        if not (pdf_path or pdf_bytes) or (pdf_path and pdf_bytes):
            raise ValueError("Forneça exatamente um dos argumentos: 'pdf_path' ou 'pdf_bytes'.")

        try:
            if pdf_path:
                self.doc = fitz.open(pdf_path)
            else:
                self.doc = fitz.open(stream=pdf_bytes, filetype="pdf")
        except Exception as e:
            raise RuntimeError(f"Não foi possível abrir ou ler o conteúdo do PDF: {e}")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.doc:
            self.doc.close()

    @property
    def pages(self) -> List[fitz.Page]:
        return list(self.doc)
        
    @property
    def raw_text(self) -> str:
        if self._raw_text is None:
            full_text = "".join(page.get_text(sort=True) for page in self.doc)
            self._raw_text = re.sub(r'\s*\n\s*', '\n', full_text)
        return self._raw_text