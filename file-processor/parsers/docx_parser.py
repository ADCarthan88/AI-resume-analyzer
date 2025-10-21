from docx import Document
from typing import Optional

class DocxParser:
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
            return None
