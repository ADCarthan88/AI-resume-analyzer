import os
import re
from typing import Optional

class SimplePDFParser:
    """Simple PDF parser without external dependencies"""
    
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            # For now, return a placeholder - in production, use PyPDF2
            return f"PDF content from {os.path.basename(file_path)} - Install PyPDF2 for full functionality"
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return None

class SimpleDocxParser:
    """Simple DOCX parser without external dependencies"""
    
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            # For now, return a placeholder - in production, use python-docx
            return f"DOCX content from {os.path.basename(file_path)} - Install python-docx for full functionality"
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
            return None

class FileProcessor:
    """File processor with fallback functionality"""
    
    def __init__(self):
        # Try to use advanced parsers, fall back to simple ones
        try:
            import PyPDF2
            from docx import Document
            self.pdf_parser = AdvancedPDFParser()
            self.docx_parser = AdvancedDocxParser()
            self.advanced_mode = True
        except ImportError:
            self.pdf_parser = SimplePDFParser()
            self.docx_parser = SimpleDocxParser()
            self.advanced_mode = False
    
    def extract_text(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        file_ext = os.path.splitext(file_path)[1].lower()
        
        try:
            if file_ext == '.pdf':
                result = self.pdf_parser.extract_text(file_path)
                return result or ""
            elif file_ext in ['.docx', '.doc']:
                result = self.docx_parser.extract_text(file_path)
                return result or ""
            elif file_ext == '.txt':
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            else:
                raise ValueError(f"Unsupported file type: {file_ext}")
        except Exception as e:
            raise Exception(f"Text extraction failed: {str(e)}")

class AdvancedPDFParser:
    """Advanced PDF parser using PyPDF2"""
    
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            import PyPDF2
            with open(file_path, 'rb') as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                return text.strip()
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return None

class AdvancedDocxParser:
    """Advanced DOCX parser using python-docx"""
    
    def extract_text(self, file_path: str) -> Optional[str]:
        try:
            from docx import Document
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text.strip()
        except Exception as e:
            print(f"Error parsing DOCX: {e}")
            return None