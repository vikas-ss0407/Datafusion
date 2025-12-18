import pdfplumber
from typing import Dict, List
import io

class PDFParser:
    def __init__(self, pdf_bytes: bytes):
        self.pdf_file = io.BytesIO(pdf_bytes)
    
    def extract_text(self) -> str:
        """Extract all text from PDF"""
        text = []
        try:
            with pdfplumber.open(self.pdf_file) as pdf:
                for page in pdf.pages:
                    text.append(page.extract_text() or "")
        except Exception as e:
            print(f"Error extracting PDF text: {e}")
        return ' '.join(text)
    
    def extract_pages(self) -> List[Dict]:
        """Extract text by page"""
        pages = []
        try:
            with pdfplumber.open(self.pdf_file) as pdf:
                for i, page in enumerate(pdf.pages):
                    pages.append({
                        'page_num': i + 1,
                        'text': page.extract_text() or ""
                    })
        except Exception as e:
            print(f"Error extracting PDF pages: {e}")
        return pages
    
    def extract_tables(self) -> List[Dict]:
        """Extract tables from PDF"""
        tables = []
        try:
            with pdfplumber.open(self.pdf_file) as pdf:
                for i, page in enumerate(pdf.pages):
                    page_tables = page.extract_tables()
                    if page_tables:
                        for table in page_tables:
                            tables.append({
                                'page_num': i + 1,
                                'table': table
                            })
        except Exception as e:
            print(f"Error extracting PDF tables: {e}")
        return tables

def parse_pdf(pdf_bytes: bytes) -> Dict:
    """Main PDF parsing function"""
    parser = PDFParser(pdf_bytes)
    return {
        'text': parser.extract_text(),
        'pages': parser.extract_pages(),
        'tables': parser.extract_tables()
    }
