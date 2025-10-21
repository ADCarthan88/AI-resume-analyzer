import pytest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.services.file_processor import FileProcessor

def test_file_processor_init():
    processor = FileProcessor()
    assert processor is not None
    assert hasattr(processor, 'pdf_parser')
    assert hasattr(processor, 'docx_parser')

def test_unsupported_file_type():
    processor = FileProcessor()
    with pytest.raises(ValueError, match="Unsupported file type"):
        processor.extract_text("test.txt")

def test_nonexistent_file():
    processor = FileProcessor()
    with pytest.raises(FileNotFoundError):
        processor.extract_text("nonexistent.pdf")