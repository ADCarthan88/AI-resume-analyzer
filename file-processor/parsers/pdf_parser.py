import PyPDF2
from typing import Optional

class PDFParser:
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return None
